# Fluffy

- Package: `app.fluffy`
- App version: 4.7.4 (official GitHub release `4.7.4`, universal APK)
- Tsuyu: 0.7.0, standalone build from `main` at commit 5a33b96
- Tested: 2026-12-21
- Device: Android TV emulator, Android 14 (API 34) system image
- Result: verified

## With the remote

The all-files access screen, Settings › System › « Enable Shizuku », and the « Shizuku / » Quick Access tile were reached with the D-pad.

## Through Tsuyu

Opening the « Shizuku / » tile opened the Tsuyu access request, which was granted until the app disconnects. Fluffy then browsed the device through Tsuyu: `Android/data` listed the data folders of other apps, while the same folder opened without Shizuku was reported as empty or inaccessible.

## Notes

The Shizuku Quick Access tiles did not appear after a cold start until « Enable Shizuku » was switched off and on again while Quick Access was open.
