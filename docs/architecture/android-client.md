# 14. Firefox for Android Client

## 14.1 Decision

Android support is delivered through a Firefox for Android WebExtension that shares its core logic with the desktop Chromium extension.

This is an MVP requirement. It is not a native Android app and does not claim support for Chrome on Android.

## 14.2 Why Firefox Android

Firefox for Android supports compatible extensions and provides a WebExtensions development/publishing path. However, its APIs and user interface are not identical to desktop Firefox or Chromium. The project therefore uses shared logic plus a dedicated platform adapter and explicit device validation.

## 14.3 Architecture

```text
Firefox Android
├── action/popup or compact controller
├── content script
│   ├── page discovery
│   ├── viewport scheduling
│   ├── Shadow DOM overlay
│   └── touch-safe controls
├── event-driven background context
│   ├── permissions
│   ├── image acquisition/capture
│   ├── backend calls
│   └── durable state restoration
└── IndexedDB / extension storage
```

Shared with desktop:

- API client and contracts;
- discovery/scoring;
- normalized geometry;
- processing states;
- cache-key rules;
- overlay engine;
- site-adapter interfaces.

Android-specific:

- manifest/browser settings;
- background lifecycle integration;
- touch UX;
- dynamic mobile viewport;
- orientation changes;
- cache/upload constraints;
- device testing and distribution.

## 14.4 Manifest and compatibility

The Firefox build must declare a stable add-on ID for distribution and explicit minimum-version policy. Use `browser_specific_settings.gecko` and `gecko_android` where supported by the selected manifest/build strategy.

CI must run:

- WXT Firefox build;
- generated manifest inspection;
- `web-ext lint`;
- Android compatibility checks;
- package signing/distribution checks for release channels.

Do not set an arbitrary maximum Firefox version unless a confirmed incompatibility requires it.

## 14.5 Background model

Do not assume Chromium MV3 service-worker behavior. Firefox Android uses an event-driven background page/script model for the supported design.

Rules:

- listeners at top level/startup;
- state persisted before returning from important events;
- long processing remains on backend;
- client requests are idempotent;
- polling resumes from page/region revision;
- browser/process termination does not lose the server job;
- no long-running in-memory timers.

## 14.6 Mobile viewport and geometry

Android browsers may change the visual viewport when the toolbar appears/disappears, orientation changes, the user zooms, or the software keyboard opens.

Overlay geometry observes:

- source image bounding rectangle;
- visual viewport dimensions/offset;
- page scroll;
- device pixel ratio;
- CSS transforms;
- orientation;
- image replacement or source change.

The extension recomputes layout rather than storing CSS-pixel coordinates as durable truth. API coordinates stay normalized to image dimensions.

## 14.7 Touch UX

Requirements:

- controls use large touch targets;
- overlay text does not intercept swipe scrolling;
- tap on a region can open a compact review card;
- long-press behavior must not conflict with the host reader without user benefit;
- controls can collapse to a small floating button;
- translated/original toggle is reachable with one hand;
- the extension remains usable in portrait and landscape.

## 14.8 Acquisition and bandwidth

Priority order:

1. direct image bytes when permission and policy allow;
2. visible/manual capture fallback;
3. clear unsupported state.

Mobile upload policy may resize/compress images only when:

- original is much larger than OCR needs;
- aspect ratio and region geometry are preserved;
- the processed dimensions are reported;
- quality regression stays within the measured threshold.

Do not silently degrade quality. Allow a “quality first” setting later.

## 14.9 Scheduling and battery

- current visible page first;
- at most one-page prefetch by default;
- pause when tab/browser is backgrounded;
- pause or reduce prefetch on constrained network setting;
- cap concurrent uploads and jobs;
- adaptive polling with server-provided delay;
- stop polling terminal pages;
- use cached results when offline.

## 14.10 Cache

Android cache has a lower configurable byte/entry limit. Eviction prefers:

1. expired/incompatible profile results;
2. oldest unused pages;
3. largest artifacts;
4. results not marked by user for retention.

Users can clear local cache and delete server session data.

## 14.11 Testing

Minimum device matrix records:

- device/model or emulator profile;
- Android version;
- Firefox version/channel;
- extension version;
- memory/device class;
- orientation;
- network condition;
- fixture and result.

Required flows:

- install/enable;
- activation;
- standard image;
- long strip;
- manual capture;
- rotate during processing;
- zoom and scroll;
- background then foreground;
- terminate/reopen browser where feasible;
- network disconnect/reconnect;
- cache reuse;
- clear data/delete session.

## 14.12 Distribution

Development may use temporary installation or a signed self-distributed package according to Mozilla tooling. Beta/stable distribution should use the appropriate Mozilla add-on signing/publishing flow.

Release artifacts must include:

- extension version;
- minimum Firefox Android version;
- requested permissions;
- privacy disclosure;
- supported source/target languages;
- known reader limitations;
- backend compatibility requirements;
- checksum/signature evidence.

## 14.13 Known limitations

- browser API parity differs from desktop;
- some reader sites may block direct image access;
- canvas/obfuscated readers may require manual capture or remain unsupported;
- mobile memory and network can increase latency;
- overlays on heavily transformed/custom-rendered pages may drift;
- extension availability and permission UX depend on Firefox Android behavior and version.

Limitations must be stated in release notes rather than hidden behind “works everywhere” claims.
