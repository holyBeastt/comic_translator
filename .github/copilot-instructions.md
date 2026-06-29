# Copilot Instructions

- Product: near-real-time comic translation while reading.
- Clients: Chromium desktop and Firefox for Android.
- Out of scope: iOS/iPadOS/Safari, Chrome Android extension, native Android MVP.
- Use shared extension core plus typed platform adapters.
- Never assume Chromium service-worker behavior on Firefox Android.
- Keep background work resumable and idempotent.
- Use normalized coordinates.
- Never put provider secrets in the extension.
- Never log image/text/translation content.
- Do not implement access-control, paywall, DRM, or anti-bot bypasses.
- Update requirements/API/ADR/docs with behavior changes.
