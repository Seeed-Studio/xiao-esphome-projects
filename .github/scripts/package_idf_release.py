#!/usr/bin/env python3
"""Package a finished ESP-IDF build for the one-click web installer.

Runs inside an espressif/idf container after `idf.py build` and produces, in
OUTPUT_DIR:

  <device>-factory.bin    bootloader + partition table + application, merged
                          with `esptool merge-bin`. The offsets and flash
                          settings come from build/flasher_args.json (same
                          structure since ESP-IDF v5.5), so one script covers
                          every IDF version used by the release workflow.
  <device>-ota.bin        the application image on its own
  <device>.manifest.json  esp-web-tools v10 manifest referencing both files;
                          paths are relative to the manifest (all release
                          assets are served from the same firmware/ directory)

Usage: package_idf_release.py BUILD_DIR DEVICE OUTPUT_DIR

Environment:
  RELEASE_VERSION      required; stamped into the manifest (release tag)
  MERGE_PAD_TO_SIZE    optional; e.g. "4MB" pads the factory image with 0xFF
                       up to that flash size so the installer overwrites the
                       whole flash. Omit to end the image after the last
                       partition (smaller artifact; the installer's erase
                       prompt cleans the rest of the flash).
"""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def chip_family(chip):
    """Map an IDF target to an esp-web-tools chipFamily (esp32c5 -> ESP32-C5)."""
    name = chip.upper()
    if name.startswith("ESP32") and len(name) > 5:
        return name[:5] + "-" + name[5:]
    return name


def digests(path):
    data = path.read_bytes()
    return {
        "md5": hashlib.md5(data).hexdigest(),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def main():
    if len(sys.argv) != 4:
        raise SystemExit(
            f"usage: {sys.argv[0]} BUILD_DIR DEVICE OUTPUT_DIR"
        )
    build = Path(sys.argv[1])
    device = sys.argv[2]
    out_dir = Path(sys.argv[3])
    version = os.environ["RELEASE_VERSION"]

    args = json.loads((build / "flasher_args.json").read_text())
    chip = args["extra_esptool_args"]["chip"]
    settings = args["flash_settings"]
    files = args["flash_files"]
    # ESP32-C5 places its bootloader at 0x2000 (not 0x0 like the C3/C6), so
    # take the offsets as they come and make no assumptions about the layout.
    offsets = sorted(files, key=lambda offset: int(offset, 16))
    if not offsets:
        raise SystemExit("flasher_args.json lists no flash files")

    out_dir.mkdir(parents=True, exist_ok=True)
    factory = out_dir / f"{device}-factory.bin"
    # esptool merges into one image based at offset 0x0: the regions below
    # the first file (0x0-0x2000 on ESP32-C5, where the bootloader sits at
    # 0x2000) are filled with 0xFF, i.e. the erased state. It reports the
    # output as "ready to flash to offset 0x0", which is the offset the
    # manifest gives the factory part.
    cmd = [
        sys.executable, "-m", "esptool", "--chip", chip, "merge-bin",
        "--flash-mode", settings["flash_mode"],
        "--flash-freq", settings["flash_freq"],
        "--flash-size", settings["flash_size"],
        "--output", str(factory),
    ]
    pad = os.environ.get("MERGE_PAD_TO_SIZE", "")
    if pad:
        cmd += ["--pad-to-size", pad]
    for offset in offsets:
        cmd += [offset, str(build / files[offset])]
    print(f"+ {' '.join(cmd)}", flush=True)
    subprocess.run(cmd, check=True)

    app_bin = json.loads(
        (build / "project_description.json").read_text()
    )["app_bin"]
    ota = out_dir / f"{device}-ota.bin"
    shutil.copyfile(build / app_bin, ota)

    manifest = {
        "name": device,
        "version": version,
        "new_install_prompt_erase": True,
        "builds": [
            {
                "chipFamily": chip_family(chip),
                "parts": [
                    {"path": factory.name, "offset": 0, **digests(factory)}
                ],
                "ota": {"path": ota.name, **digests(ota)},
            }
        ],
    }
    (out_dir / f"{device}.manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )
    print(
        f"packaged {device} {version}: {factory.name}, {ota.name}, "
        f"{device}.manifest.json"
    )


if __name__ == "__main__":
    main()
