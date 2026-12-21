# SygixOs

- Package: `fr.sygix.sygixos`
- App version: 0.6.0 (official GitHub release `v0.6.0`)
- Tsuyu: 0.7.0, standalone build from `main` at commit 5a33b96
- Tested: 2026-12-21
- Device: Android TV emulator, Android 14 (API 34) system image
- Result: verified

## With the remote

Every step below was done with D-pad key events: accept the TV listings prompt, choose « Automatic with Tsuyu (recommended) » in the home screen setup, continue to Tsuyu, then later open Settings › Home screen › Set SygixOs as the main launcher › Run setup again.

## Through Tsuyu

The Tsuyu access request opened from SygixOs and was granted permanently. Through Tsuyu, SygixOs enabled its Home button accessibility service in the secure settings (it does not hold `WRITE_SECURE_SETTINGS` itself) and allowed its « display over other apps » app-op. Both values were read back afterwards. After an emulator restart cleared the accessibility setting, « Run setup again » reapplied it through Tsuyu.

## Notes

On the emulator, a Home key injected from the debugging shell still opened the stock home screen, so the Home button redirection itself was not observed. It is outside the access provided by Tsuyu.
