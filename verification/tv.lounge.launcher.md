# Lounge

- Package: `tv.lounge.launcher`
- App version: 1.0.6 (official GitHub release `v1.0.6`, SHA-256 matched the published checksum)
- Tsuyu: 0.7.0, standalone build from `main` at commit 5a33b96
- Tested: 2026-12-21
- Device: Android TV emulator, Android 14 (API 34) system image
- Result: verified

## With the remote

Onboarding, Settings › Access › Power Setup › « Use Shizuku instead », and the Power Setup actions were reached with the D-pad.

## Through Tsuyu

« Use Shizuku instead » opened the Tsuyu access request, which was granted permanently. Power Setup then showed « Connected through Shizuku », and its « Allow TV listings » action granted `READ_TV_LISTINGS` to Lounge through Tsuyu; the grant was read back.

## Notes

Lounge's onboarding offers only its own USB debugging connection. « Use Shizuku instead » appears in Settings › Access › Power Setup.
