# ADR-0004: Deliver Android Support Through Firefox WebExtension

- Status: Accepted
- Date: 2026-06-28

## Context

Android support is required, while iPhone and iPad support are not required. The project already uses browser-extension technology for desktop. Building a native Android reader first would add navigation, authentication, cookies, embedded-browser security, store release, and duplicated UI concerns before the translation workflow is validated.

Chrome on Android is not treated as the extension target. Firefox for Android provides a supported add-on path but has browser and UI differences from desktop Chromium.

## Decision

Deliver Android support through a Firefox for Android WebExtension.

Maintain one shared extension core for discovery, scheduling, geometry, state, API contracts, cache keys, and overlays. Isolate Firefox Android behavior in a platform adapter covering manifest, event-driven background execution, permissions, capture, touch UX, viewport/orientation, cache limits, testing, and distribution.

Use desktop Chromium as the first debugging platform, Firefox desktop as the compatibility bridge, and Firefox Android as a required MVP milestone.

## Consequences

### Positive

- reuses most TypeScript/browser-extension code;
- validates Android without building a native application;
- keeps backend/API identical across clients;
- teaches cross-browser WebExtensions and mobile lifecycle concerns;
- limits product scope to realistic platforms.

### Negative

- users must use Firefox for Android;
- Firefox Android lacks full parity with desktop APIs/UI;
- physical-device testing is required;
- platform-specific manifest/background code remains necessary;
- some sites may still require capture fallback.

## Rejected alternatives

### Native Android app first

Rejected for MVP due to duplicated browser/reader responsibilities and larger security/release scope.

### Chrome Android extension

Rejected because it is not the selected supported extension path.

### Android as a post-MVP idea

Rejected because Android is a stated product requirement.

### Add iOS/iPadOS/Safari simultaneously

Rejected because these platforms are explicitly outside current scope.

## Review trigger

Revisit when:

- Firefox Android cannot provide an acceptable reading experience;
- a native Android app has clear product value and resources;
- platform distribution policy materially changes;
- local/offline processing requires native capabilities.
