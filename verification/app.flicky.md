# Flicky

- Package: `app.flicky`
- App version: 4.6.6 (official GitHub release `4.6.6`, universal APK)
- Tsuyu: 0.7.0, standalone build from `main` at commit 5a33b96
- Tested: 2026-12-21
- Device: Android TV emulator, Android 14 (API 34) system image
- Result: verified

## With the remote

Browse, Settings › Installer › « Shizuku (pm) », and an app page's « Install » button were reached with the D-pad.

## Through Tsuyu

With the Shizuku installer selected, the first install opened the Tsuyu access request. After it was granted permanently, installing 0x56erify from the F-Droid repository completed with no system confirmation. Android recorded the install as initiated by `com.android.shell`, the identity of the Tsuyu service.

## Notes

Flicky does not wait for the access decision: its first attempt fell back to its session installer while the request was still open, and the install had to be started again after the grant.
