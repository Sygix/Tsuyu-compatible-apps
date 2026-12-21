# Prune

- Package: `io.github.cyb3rl00m.prune`
- App version: 2.1.0 (official GitHub release `v2.1.0`, SHA-256 matched the published checksum)
- Tsuyu: 0.7.0, standalone build from `main` at commit 5a33b96
- Tested: 2026-12-21
- Device: Android TV emulator, Android 14 (API 34) system image
- Result: verified

## With the remote

Home › « Set up » › « Authorize Prune in Shizuku », the bottom navigation, Optimize › Animation speed and « Apply 3 changes via Shizuku » were reached with the D-pad.

## Through Tsuyu

« Authorize Prune in Shizuku » opened the Tsuyu access request, which was granted permanently; Prune then reported Shizuku as ready. Applying the 0.5× animation speed changed the window, transition and animator scales to 0.5 through Tsuyu (Prune does not hold `WRITE_SECURE_SETTINGS`). The values were read back, then reset.

## Notes

Prune's setup text describes the Shizuku manager and wireless pairing; with Tsuyu running, only the « Authorize » step was needed.
