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
      "summary": "A customizable home screen for Android TV.",
      "url": "https://example.org/tv-app",
      "category": "personalization"
    }
  ]
}
```

- Publish UTF-8 JSON up to 256 KiB with at most 200 entries. `apps: []` is a valid, empty list.
- Use a unique Android package name within the list (up to 255 characters).
- `name` (80 characters), `summary` (260) and `url` (1,024) must be nonempty and contain no control characters. Keep the summary plain text and describe what the app does.
- Link to the official store listing or project landing page on HTTPS. Pages must have a valid domain, without credentials or a direct APK link.
- `category` is required and identifies one primary category: `tools` or `personalization`. These identifiers are stable; display labels and filtering are future Tsuyu functionality.

## Adding an official entry

Submit a PR adding the entry and an evidence file named `verification/<packageName>.md`. Record the app and Tsuyu versions, when you tested, the Android version, what you could do using the TV remote or D-pad, and which feature worked through Tsuyu. Omit device identifiers and personal data.

Every official entry requires documented verification on an Android TV device or emulator before publication.
