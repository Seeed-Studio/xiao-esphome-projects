"""Apply the temporary eight-line Zigbee fix in an isolated build environment."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import esphome

UPSTREAM_REF = "dd7fec4ef88fd72ae33ef7a9733720cce3023a18"
ORIGINAL_SHA256 = "f2d40c98bfd9a6b74099426ac2ba223c53bcd7dfab3096c5434ca6f77e3d9e85"
PATCHED_SHA256 = "2f4c6910e89c714b49b12a7a53589abc7495baafe01f485104605d72a1374ce0"


def main():
    if sys.prefix == sys.base_prefix:
        raise SystemExit("Use a dedicated virtual environment; refusing to patch system ESPHome")
    package = Path(esphome.__file__).resolve().parent
    # Find wheel metadata without depending on how the version is normalized.
    from importlib.metadata import distribution
    dist = distribution("esphome")
    direct_url = json.loads(dist.read_text("direct_url.json") or "{}")
    if direct_url.get("vcs_info", {}).get("commit_id") != UPSTREAM_REF:
        raise SystemExit("ESPHome revision differs from compat/requirements-build.txt; refusing patch")
    helper = package / "components/zigbee/zigbee_helpers_esp32.c"
    digest = hashlib.sha256(helper.read_bytes()).hexdigest()
    if digest == PATCHED_SHA256:
        print("Zigbee Level/Color dispatch patch already verified")
        return
    if digest != ORIGINAL_SHA256:
        raise SystemExit("Unexpected Zigbee helper contents; refusing patch")
    patch = Path(__file__).with_name("level-color-dispatch.patch").resolve()
    # Do not discover the surrounding checkout when CI puts its venv there.
    # Git otherwise skips paths outside the checkout-relative working prefix.
    env = os.environ.copy()
    env["GIT_CEILING_DIRECTORIES"] = str(package.parent.parent)
    command = ["git", "apply"]
    subprocess.run([*command, "--check", str(patch)], check=True, cwd=package.parent, env=env)
    subprocess.run([*command, str(patch)], check=True, cwd=package.parent, env=env)
    if hashlib.sha256(helper.read_bytes()).hexdigest() != PATCHED_SHA256:
        raise SystemExit("Patched helper checksum mismatch; discard this virtual environment")
    print("Verified ESPHome " + UPSTREAM_REF + " plus eight-line Level/Color dispatch patch")


if __name__ == "__main__":
    main()
