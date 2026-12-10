# Tsuyu-compatible-apps

The official catalog of remote-friendly Android TV apps verified with [Tsuyu](https://github.com/Sygix/Tsuyu).

On the TV, open **Compatible apps** in Tsuyu. You can open an app's official page on the TV or scan its QR code on another device. Tsuyu keeps the last valid list available offline.

## Publishing a list

Keep `apps.json` at the root of the default branch of a public GitHub repository. To add a community list in Tsuyu, enter `owner/repo` or `https://github.com/owner/repo`. Community entries are attributed to that repository.

```json
{
  "schemaVersion": 1,
  "apps": [
    {
      "packageName": "org.example.tvapp",
      "name": "Example TV App",
      "summary": "Uses Tsuyu to configure the TV app's home screen.",
      "url": "https://example.org/tv-app"
    }
  ]
}
```

- Publish UTF-8 JSON up to 256 KiB with at most 200 entries. `apps: []` is a valid, empty list.
- Use a unique Android package name within the list (up to 255 characters).
- `name` (80 characters), `summary` (260) and `url` (1,024) must be nonempty and contain no control characters. Keep the summary plain text; say how the app uses Tsuyu or the Shizuku API.
- Link to the official store listing or project landing page on HTTPS. Pages must have a valid domain, without credentials or a direct APK link.

## Adding an official entry

Submit a PR adding the entry and an evidence file named `verification/<packageName>.md`. Record the app and Tsuyu versions, when you tested, the TV and Android version in general terms, what you could do using the TV remote, and which feature worked through Tsuyu. Omit device identifiers and personal data. Emulator results may supplement the evidence.

The official catalog starts empty until an app has documented verification on a TV.
Official catalog of Android TV apps verified with Tsuyu
