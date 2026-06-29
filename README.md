# Comic Translator — Desktop and Android Reading Assistant

Comic Translator is a browser-extension-first system that translates Chinese, Japanese, and Korean comic text into English or Vietnamese while the user is reading.

The supported product targets are:

- **Desktop:** Chrome, Edge, and other Chromium-based browsers.
- **Android:** Firefox for Android using a compatible WebExtension build.

The project does not target iPhone, iPad, iOS, iPadOS, or Safari. A native Android application is also outside the MVP; Android support is delivered through Firefox for Android first.

## Product statement

> Open a foreign-language comic chapter on desktop Chromium or Firefox for Android, activate Comic Translator, and read translated text within seconds while continuing to scroll.

The product is described as **near-real-time**, not strict real-time. Comic pages are static images. Processing begins when the user activates translation or when a new page becomes visible, and translated regions appear progressively.

## Why this architecture

The system separates browser interaction from expensive AI processing:

```text
Desktop Chromium extension ─┐
                            ├─ HTTPS ─> FastAPI ─> Redis queue ─> OCR/translation workers
Firefox Android extension ──┘                │                         │
                                             ├─ PostgreSQL             └─ AI providers
                                             └─ temporary object storage
```

The extension handles page discovery, image acquisition, viewport priority, local cache, and overlays. The backend handles validation, durable jobs, provider calls, retention, and observability.

## Documentation index

| Document | Purpose |
|---|---|
| [01-overview.md](docs/product/overview.md) | Product problem, users, scope, non-goals, and success metrics |
| [02-tech-stack.md](docs/architecture/tech-stack.md) | Technology decisions for desktop, Android, backend, AI, and DevOps |
| [03-architecture.md](docs/architecture/architecture.md) | Client, backend, worker, cache, state, scaling, and failure architecture |
| [04-validation.md](docs/quality/validation.md) | Desktop/Android compatibility, AI quality, performance, and release validation |
| [05-project-structure.md](docs/architecture/project-structure.md) | Monorepo layout, platform boundaries, naming, and dependency rules |
| [06-requirements.md](docs/product/requirements.md) | Functional and non-functional requirements with acceptance criteria |
| [07-api-spec.md](docs/contracts/api-spec.md) | HTTP contract, client metadata, jobs, regions, errors, and compatibility |
| [08-roadmap.md](docs/planning/roadmap.md) | Delivery phases from repository foundation to Android beta |
| [09-data-model.md](docs/architecture/data-model.md) | Durable entities, relationships, revisions, cache keys, and retention |
| [10-security-privacy.md](docs/operations/security-privacy.md) | Threat model, permissions, image safety, provider safety, and privacy |
| [11-observability-operations.md](docs/operations/observability-operations.md) | Logs, metrics, traces, SLOs, alerts, releases, and runbooks |
| [12-glossary.md](docs/reference/glossary.md) | Shared browser, AI, backend, Android, and DevOps vocabulary |
| [13-references.md](docs/reference/references.md) | Official technical references |
| [14-android-client.md](docs/architecture/android-client.md) | Firefox Android architecture, UX, compatibility, testing, and distribution |

Repository guidance:

- [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md): compact product context for people and AI assistants.
- [AGENTS.md](AGENTS.md): coding rules for AI coding agents.
- [CONTRIBUTING.md](CONTRIBUTING.md): Git, review, testing, migration, and release workflow.
- [SECURITY.md](SECURITY.md): vulnerability reporting and mandatory security rules.
- [Architecture Decision Records](docs/adr/README.md): accepted decisions and their consequences.

## Supported platform policy

### MVP platforms

| Platform | Support level | Delivery |
|---|---|---|
| Chrome/Chromium desktop | Primary | Chromium Manifest V3 package |
| Microsoft Edge desktop | Supported compatibility target | Same Chromium package with validation |
| Firefox for Android | Required mobile target | Firefox-specific WebExtension package |
| Firefox desktop | Development and compatibility target | Firefox package; useful before Android testing |

### Explicitly out of scope

- iPhone and iPad;
- iOS and iPadOS;
- Safari extensions;
- Firefox for iOS;
- Chrome for Android as an extension target;
- a native Android application during the MVP;
- automatic scraping of entire websites or chapters;
- bypassing DRM, paywalls, authentication, anti-bot systems, or access controls.

## Key architecture decisions

1. **Browser extension first.** Manual upload is a fallback and development harness.
2. **Shared extension core with platform adapters.** Business logic is shared; browser-specific permissions, background execution, UI, and testing are isolated.
3. **Chromium MV3 and Firefox Android builds are different artifacts.** Do not assume one manifest works unchanged everywhere.
4. **Firefox Android uses a compatible event-driven background design.** Important state must survive background suspension and process recreation.
5. **Current viewport first.** The visible page has higher priority than off-screen pages.
6. **Overlay before image reconstruction.** Readable translations provide value before perfect text removal or inpainting.
7. **Modular monolith plus independent workers.** Keep one understandable backend while scaling heavy work separately.
8. **Ephemeral images by default.** Temporary source bytes expire unless the user explicitly saves an artifact.
9. **Provider-independent AI.** Detection, OCR, and translation are ports with fake providers for deterministic tests.
10. **Observability without content leakage.** Logs contain identifiers, versions, timings, and error categories—not dialogue or image bytes.

## Main user journey

```text
1. Reader opens a supported comic page.
2. Reader activates Comic Translator.
3. Extension discovers visible comic images.
4. Extension checks its local cache.
5. Extension acquires direct image bytes or requests a manual capture fallback.
6. API creates an asynchronous page job.
7. Workers detect regions, run OCR, order text, and translate it.
8. Completed regions are returned progressively.
9. Extension positions translated overlays using normalized coordinates.
10. The next likely page is processed as the reader scrolls.
```

## Recommended first vertical slice

Build desktop first because debugging is faster, but design the shared core for Android from day one:

1. controlled local reader page;
2. Chromium extension activation;
3. Shadow DOM overlay with fake regions;
4. FastAPI capability endpoint;
5. manual image submission;
6. durable asynchronous fake pipeline;
7. real OCR and translation;
8. automatic discovery and scroll scheduling;
9. Firefox desktop compatibility build;
10. Firefox Android device validation and mobile UX.

Android is not a distant optional feature. It is an MVP platform milestone after the shared desktop flow is stable enough to debug efficiently.

## Source-of-truth order

When documents conflict, use this order:

1. accepted ADRs;
2. `docs/product/requirements.md`;
3. `docs/contracts/api-spec.md`;
4. `docs/architecture/architecture.md`;
5. `AGENTS.md`;
6. other explanatory documents.

Any implementation change that intentionally conflicts with the documentation must update the affected documents in the same pull request.
