# Voyager

- Package: `com.voyagerfiles`
- App version: 1.17.0 (official GitHub release `v1.17.0`, universal APK, SHA-256 matched the published checksum)
- Tsuyu: 0.7.0, standalone build from `main` at commit 5a33b96
- Tested: 2026-12-21
- Device: Android TV emulator, Android 14 (API 34) system image
- Result: verified

## With the remote

Settings › Storage access › « Open Shizuku session » and the « Connect » button of its dialog were reached with the D-pad, as was the file list of the session.

## Through Tsuyu

« Connect » opened the Tsuyu access request, which was granted permanently. Voyager opened a Shizuku session on internal storage, and `Android/data` listed the data folders of other apps.

## Notes

The dialog also offers « Open Shizuku », which targets the Shizuku manager app; it was not needed with Tsuyu.
