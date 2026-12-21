# Universal Installer

- Package: `app.pwhs.universalinstaller`
- App version: 2.2.5 (official GitHub release `v2.2.5`, `app-release.apk`)
- Tsuyu: 0.7.0, standalone build from `main` at commit 5a33b96
- Tested: 2026-12-21
- Device: Android TV emulator, Android 14 (API 34) system image
- Result: verified

## With the remote

Universal Installer declares no Android TV launcher entry, so it does not appear in the stock home screen's app list. It was opened from Settings › Apps › Universal Installer › « Open », which is reachable with the D-pad. In the app, onboarding, the « Connect » button of the Shizuku card and the install list were reached with the D-pad.

## Through Tsuyu

« Connect » opened the Tsuyu access request, which was granted until Tsuyu stops. The app then showed « Using Shizuku » and installed a local APK with no system confirmation. Android recorded the install as performed by `com.android.shell`, the identity of the Tsuyu service.

## Notes

All-files access, which the app needs to scan for packages, was granted from the shell for this test. Other TV home screens may show the app; the stock one does not.
