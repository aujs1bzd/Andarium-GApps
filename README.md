# Andarium-GApps

[日本語](README.ja.md)
[Open the Web Builder](https://aujs1bzd.github.io/Andarium-GApps/) · Local processing in your browser. Tested in Chromium. iPhone Safari testing is pending.


Experimental offline Magisk module builder for [Andarium](https://github.com/imxieyi/Kernarium) on Android 17 (API 37), ARM64. Unofficial and unaffiliated with Google, Andarium or MindTheGapps.

The builder extracts GMS Core from an EROFS APEX and stages it as a privileged app alongside Play Store, Google Services Framework and Partner Setup. This changes the deployment model. Boot, sign-in, downloads and updates may fail. No certification or integrity bypass is provided.

## Device report · v0.1 · 2026-12-22

On one iPhone running the GitHub IPA with Root enabled, the Play Store opened and loaded recommendations. The tester also reported that YouTube worked. Video playback, purchases and sign-in persistence after reboot have not been verified separately.

<p align="center"><img src="docs/andarium-play-store.jpg" width="320" alt="Google Play Store open in Andarium in the iOS app switcher"></p>

## Build locally

Use Linux with Python 3.11+ and erofs-utils (tested with 1.8.6). Run as a regular user. Supply your own authorized copy of [MindTheGapps 17 ARM64](https://github.com/MindTheGapps/17.0.0-arm64/releases/tag/MindTheGapps-17.0.0-arm64-20261127_104311). Only this exact ZIP is supported.

```sh
python3 build.py /path/to/MindTheGapps-17.0.0-arm64-20261127_104311.zip
```

The builder checks the input SHA-256, verifies 14 payload hashes, parses XML, tests APK and ZIP integrity and replaces dist/Andarium-GApps-v0.1.zip on success. The build runs offline. Keep the output private. Never attach binaries or account data to issues.

## Test and recover

1. Back up your data. Use a disposable, clean Android profile with Root enabled. Confirm Andarium offers safe mode before installing.
2. Transfer the generated ZIP to Android. In Magisk open Modules, install from storage and restart. Do not flash the upstream ZIP.
3. Check boot and Play Store launch before considering a test account. Record Andarium and Magisk versions and report each result separately.
4. If boot fails, use Andarium safe mode to disable modules, remove Andarium GApps Lab in Magisk and restart. Discard the test profile if necessary.

MIT covers original project code only. No third-party binaries are included or licensed here.
