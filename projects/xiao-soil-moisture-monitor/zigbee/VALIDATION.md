# Validation

Updated 2026-12-18. Build/static checks, CI, radio behavior and HA observations
are separate evidence classes. This experimental Zigbee configuration does not
establish production battery life.

## Status 2026-12-18: stable build, patch layer removed

- ESPHome 2026.12.0 shipped both native Power Configuration support
  (esphome#21725) and the gated cluster/device dispatch (esphome#23565).
  The exit condition recorded in the README is met: `compat/` (pinned dev
  revision + eight-line dispatch patch + checksum guards) and the dedicated
  patched-build CI job are removed; the project builds with a normal stable
  ESPHome 2026.12.0 install and rides the regular CI matrix.
- Migration per esphome#23565: `soil_status_light` now emits
  `USE_ZB_DEVICE_COLOR_DIMMABLE_LIGHT`, `USE_ZB_CLUSTER_ON_OFF/LEVEL/
  COLOR_CONTROL/POWER_CONFIG` so endpoint 3's clusters and the raw
  power_config attribute adds use the SDK-native dispatch.
- The original upstream patch PR esphome#23556 is superseded by esphome#23565.
- The mocked host tests (tests/) were removed per review: CI's stable compile
  is the build gate; the mock-based tests did not exercise real hardware.
- **Still not verified on hardware**: the stable-build image has not been
  flashed; ZHA join, automation-driven color refresh and battery discovery
  on a new installation remain open, as do the items under "Not verified"
  below. The sections below record the patch-era evidence and are kept as
  history.

## Review revision

- ESPHome development revision `5210ad79d95c66155637f5b858088b41f3a2ade4`
  (`2026.12.0-dev`) supplies native Power Configuration support (#21725).
- Removed the frozen Zigbee core snapshot, both hand-assembled APS report
  paths, the global raw observer and the unpublished volts-to-mV migration.
- The generic Level/Color fallback failed on the second board. SDK-native
  descriptor and attribute dispatch is required; see the bench findings below.
- Native attributes use report ENABLE and the common `zigbee.report` action.
  Source tracing: attribute publication schedules a value update; the entity
  loop uses bounded SDK lock acquisition; reporting calls the official
  `ezb_zcl_report_attr_cmd_req`. This is not a delivery acknowledgement.
- Fixed six-second receive window; saved polling intervals are restored before
  sleep. The requested parent timeout is set in the application component with
  a bounded lock, not in YAML.
- The new build procedure uses exact official upstream revision
  `dd7fec4ef88fd72ae33ef7a9733720cce3023a18` plus the eight-line dispatch patch.
  CI and local builds share a Git-ref and before/after checksum guard.
  No complete core snapshot or external Zigbee component overlay is carried.
- Host tests: soil calibration/clamping/invalid references and exact 20%/40%
  thresholds; battery invalid inputs, voltage-estimated percentages and all 71
  full-voltage settings. Native ZCL scaling belongs to upstream tests.
- Mocked application runtime tests pass: lock contention retries, original
  polling-interval restoration (including a restarted window), and all three
  XY color mappings. SDK mocks are not a radio or descriptor integration test.
- Final public YAML compiled with ESP-IDF 6.1.1 / esp-zigbee-lib 2.0.5,
  `seeed_xiao_esp32c6`, 4 MB; config hash `0xecbf2901`. Binary size is
  572816 bytes; flash usage 572455 / 1769472 bytes, RAM 95899 / 452112 bytes.
- The old ESPHome 2026.11.0 CLI rejected the minimum-version requirement as
  expected. The updated native wake-cause helper avoids deprecated app APIs.
- Development-core config validation emits a generic 0 ms schedule warning
  (coerced to 1 ms); the YAML has no zero update intervals. Partition alignment
  reports 124 KB slack. Neither diagnostic prevented a successful build.
- This earlier unpatched build was subsequently flashed on a second C6 board:
  writes to endpoint 3 CurrentLevel/CurrentX/CurrentY failed with ZCL status 1.
  Its successful compilation did not establish descriptor correctness.

## Second-board bench findings (2026-11-27)

- Control: official upstream `5210ad79`, the public YAML and generic fallback.
  Sampling and steering started, but the three color/level writes failed.
- Fix: the same upstream source plus eight native descriptor/attribute-dispatch
  lines in `zigbee_helpers_esp32.c`; no custom APS transport was restored.
- Corrected app: 589488 bytes; SHA-256
  `f73127cd694aa3d53727bec7345e00eee1e92d2aade920ea9b5f3c42159c0771`.
  App-only flash was hash-verified. After physical reset, the startup capture
  contained valid sampling (2.873 V / 0%) and steering, with no previous
  attribute-write errors. Capture was stopped after the bounded startup test.
- This board had **not joined ZHA**. Neither current-image color refresh nor
  battery discovery on the new installation has been verified.
- The new reproducible build uses a newer official base (recorded above).
  The Zigbee helper is unchanged between these two upstream bases, but the
  final build still requires its own flash, ZHA join, automation color-refresh,
  and battery discovery tests. Earlier startup evidence is not that test.

## Current revision checks (2026-11-30)

- Clean installation from the exact Git reference, before/after helper checksum
  verification, and full C6 4 MB build passed with ESP-IDF 6.1.1.
- Generated helper SHA-256 matches the patched installed helper:
  `2f4c6910e89c714b49b12a7a53589abc7495baafe01f485104605d72a1374ce0`.
- App: 589152 bytes; SHA-256
  `5f806ae64b662e07fb3488648500620f75d340f135e2ade7ae3c341a4976ae08`; config `0x8c2a7ac5`.
- C++ soil and battery tests and mocked runtime tests passed again.
- Compatibility tests passed for real patch application/idempotence, rejection
  of an unexpected helper, wrong upstream revision, and a system environment.
  A fifth regression case applies the patch inside a Git checkout, matching CI.
  These are build-safety tests, not SDK or radio integration tests.
- The dedicated patched-build CI job passed on Seeed head `dff70f2`.
  The final image has not been flashed. This PR remains draft pending final ZHA tests.
- Upstream dispatch fix: https://github.com/esphome/esphome/pull/23556 (draft).

## Historical hardware and HA observations (pre-review firmware)

- Device: XIAO ESP32-C6 Soil Moisture Monitor with external antenna.
- Initial tests: Raspberry Pi 4 / HA OS, Core 2026.11.3, ZHA 2.4.3,
  SONOFF Dongle-LMG21 coordinator. No custom HA quirk or helper was used.
- A later tester screenshot shows the final firmware paired on a new HA
  installation using Connect ZBT-2. Its HA/ZHA versions were not captured.
- App-only updates retained Zigbee pairing on the original installation.
- Measured soil samples included 2.275 V / 71.6% / Normal and
  2.783 V / 0.6% / Dry with the bench references above.
- With the HA refresh automation enabled, the tester confirmed green for wet
  readings and a single-measurement change to red for dry readings. Runtime
  logs observed XY read requests in the same wake cycle. A request is not
  proof of HA receiving its response or rendering the new color.
- Recorded receive windows ended at approximately 4.6-7.9 seconds total
  uptime; a no-read fallback ended at about 9.3 seconds, including sampling
  and startup. Initial commissioning and failed joins take longer.
- Physical indicator LEDs worked after reconnecting USB serial monitoring
  stopped. Reopening the USB monitor caused USB resets and lost the GPIO-wake
  cause used to decide whether to illuminate the indicator.
- HA battery discovery was observed; the tester reported a voltage-estimated
  percentage. A new-installation screenshot shows Battery at 88%.
- The final screenshot confirms Basic identity **XIAO Soil Sensor / Seeed
  Studio** and **Battery Full Voltage = 1,600 mV** without decimal tails.
  It establishes discovery/display, not remote-write persistence.
- On the new HA installation the status-light refresh automation was absent
  and color was stale. Correct entity-specific YAML was provided; successful
  color refresh on that new installation has not yet been confirmed.

## Not verified

- ADC accuracy against a multimeter, battery current, lifetime, or a measured
  discharge curve. Battery percentage is a linear voltage estimate.
- Power-cycle persistence of the full-voltage setting. The public revision no
  longer migrates unpublished volts-based bench settings.
- A controlled yellow hardware transition, 8-hour sleep/rejoin and parent
  retention, stress/loss testing, or Zigbee2MQTT compatibility.
- The 5-second pairing-reset gesture on hardware. Source inspection confirms
  the reset leave signal is handled by the upstream Zigbee component,
  but this gesture was not part of the bench validation.
- Triple-press calibration: not implemented in this variant.
- The public configuration's factory calibration defaults were build-tested;
  the physical probe was tested with its individually measured references.
