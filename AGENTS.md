# Contributing to the official Tsuyu catalog

Keep `apps.json` at the repository root and follow the format in `README.md`. Add evidence from an Android TV device or emulator under `verification/` before publishing an entry. Use official landing pages and keep personal information and device identifiers out of the evidence.

Run `python3 scripts/check_catalog.py` and `python3 -B scripts/test_catalog.py` before proposing a change. The URL check uses Java's URI parser so the catalog is validated the same way as in Tsuyu. Keep commits signed and submit changes through a pull request.
