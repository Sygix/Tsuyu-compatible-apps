# Applingo

- Package: `io.github.ernisn.applingo`
- App version: 2.3.0 (official GitHub release `v2.3.0`, SHA-256 matched the published checksum)
- Tsuyu: 0.7.0, standalone build from `main` at commit 5a33b96
- Tested: 2026-12-21
- Device: Android TV emulator, Android 14 (API 34) system image
- Result: verified

## With the remote

The Shizuku card's « Grant » button, the app list, the app details pane, the language picker and « Apply » were all reached with the D-pad. The search field accepted text from the emulator keyboard.

## Through Tsuyu

« Grant » opened the Tsuyu access request, which was granted permanently. Applingo then set French as Tsuyu's app language, and `cmd locale get-app-locales` read back `[fr]`. The language was reset afterwards.

## Notes

In the language picker, Applingo's navigation rail briefly overlaps the app details pane. This does not block use.
