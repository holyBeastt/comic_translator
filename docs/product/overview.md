# 1. Project Overview

## 1.1 Purpose

Comic Translator is a **near-real-time comic reading assistant** for people who want to read newly released manga, manhwa, or manhua before an English or Vietnamese translation is available.

The primary interface is a browser extension. It detects visible comic images, sends the required page or region for OCR and translation, and places translated text over or beside the original content without permanently editing the source page.

Supported MVP clients:

- Chromium-based desktop browsers;
- Firefox for Android.

The project also teaches enterprise engineering through browser extensions, React, TypeScript, FastAPI, PostgreSQL, Redis, asynchronous workers, image processing, AI evaluation, Git, testing, CI/CD, security, privacy, observability, and operations.

## 1.2 Problem statement

New chapters often appear first in Chinese, Japanese, or Korean. A reader who does not understand the source language must wait for a human translation or repeatedly capture images, run OCR, copy text, translate it, and switch back to the comic.

That workflow interrupts reading and loses important context such as reading order, neighboring dialogue, speaker relationships, names, and page layout.

## 1.3 Product vision

> Open a foreign-language chapter on desktop or Android, activate Comic Translator, and begin reading translated regions within seconds while continuing to scroll.

The system should remain private by default and should not host, redistribute, crawl, or bypass protections around comic content.

## 1.4 Why “near-real-time”

Comic pages are static images. The product reacts quickly to a user action or viewport change:

- cached regions may appear almost immediately;
- uncached regions appear progressively;
- current visible content is processed before distant content;
- processing pauses when the user disables the session or the tab becomes inactive.

## 1.5 Target users

### Desktop reader

- uses Chrome, Edge, or another Chromium browser;
- wants the easiest debugging and richest extension UI;
- reads standard pages or long-strip readers;
- values speed and readability over perfect typesetting.

### Android reader

- uses Firefox for Android;
- reads using touch, portrait/landscape rotation, and mobile zoom;
- may have slower or unstable networks;
- needs overlays that do not block scrolling;
- expects lower memory and bandwidth usage.

### Technical power user

- inspects source text and confidence;
- corrects OCR or translation;
- retries individual regions;
- chooses language or provider profiles;
- may later use local models.

### Maintainer

- measures quality by language and orientation;
- diagnoses provider, queue, browser, and platform failures;
- manages cost, retention, quotas, and releases;
- reproduces model and prompt behavior.

## 1.6 Main user journey

```text
Reader opens chapter
→ activates extension
→ extension discovers visible comic image
→ local cache is checked
→ image bytes or manual capture are acquired
→ API creates page job
→ worker detects regions and performs OCR
→ regions are ordered and translated
→ extension receives progressive results
→ overlays are aligned to the source image
→ next likely page is scheduled as the reader scrolls
```

## 1.7 MVP scope

### Must have

- Chromium desktop extension build.
- Firefox Android extension build.
- Shared extension core with platform adapters.
- User-initiated activation.
- Standard `<img>` discovery.
- Lazy-loaded long-strip support on controlled fixtures.
- Manual image or visible-region fallback.
- Chinese, Japanese, and Korean source profiles.
- English and Vietnamese targets.
- Asynchronous OCR and translation.
- Progressive page and region results.
- Overlay display on both platforms.
- Side-panel or equivalent review UI where supported.
- Android-friendly compact controls where side panels are unsuitable.
- Toggle, pause, retry, and cancel actions.
- Local and server cache reuse.
- temporary image retention and deletion.
- clear unsupported, partial, failed, and offline states.

### Should have

- viewport prioritization;
- prefetch of one next likely page;
- touch-friendly correction UI;
- overlay recovery after Android rotation;
- image resize/compression before mobile upload when quality permits;
- OCR/translation correction history;
- website adapter interface;
- hosted authentication and quotas.

### Could have after MVP

- chapter terminology memory;
- local OCR or translation;
- advanced bubble segmentation and inpainting;
- full translated-image export;
- ZIP/PDF workflows;
- native Android reader application;
- community correction workflows.

## 1.8 Explicit non-goals

The project does not target:

- iPhone, iPad, iOS, iPadOS, or Safari;
- Firefox for iOS;
- Chrome for Android as an extension platform;
- a native Android app during MVP;
- universal compatibility with every comic site;
- continuous screen recording;
- automatic site or chapter crawling;
- paywall, DRM, authentication, anti-bot, or access-control bypass;
- perfect text removal and font recreation;
- guaranteed human-translator quality;
- permanent storage of all pages;
- Kubernetes or premature microservices.

## 1.9 Product principles

### Reading first

Scrolling, touch, zoom, navigation, and host-page interaction must remain reliable.

### Progressive value

Return the first useful translated region as soon as possible.

### Current viewport first

Process the visible or user-selected page before prefetching one nearby page.

### Shared core, isolated platforms

Discovery, scheduling, geometry, cache keys, API contracts, and state machines are shared. Browser-specific permissions, background behavior, UI limitations, and testing live in platform adapters.

### Non-destructive display

The source image is unchanged. Overlays can be hidden or removed instantly.

### Privacy by default

Images and dialogue are private. Retain them only long enough to complete the requested operation.

### Human-visible uncertainty

Display source text, confidence, status, corrections, and retry options.

### Safe failure

A failed extension action must not break the website.

## 1.10 Success metrics

Initial engineering targets require validation.

| Metric | Target |
|---|---:|
| Extension UI after activation | p95 under 400 ms |
| Cached overlay visibility | p95 under 1 s |
| First uncached translated region | median under 4 s on representative network |
| Normal visible page complete | p95 under 12 s |
| Android scroll-blocking incidents | 0 in supported fixture matrix |
| Overlay restored after rotation | at least 95% of tested pages |
| Temporary artifact deletion | 99.9% within TTL allowance |
| Content or secrets in logs | 0 known incidents |

Quality is measured separately for source language, horizontal/vertical text, desktop/mobile acquisition, and model/profile version.

## 1.11 Constraints

- One developer or a small team.
- Desktop development may precede Android device validation for debugging efficiency.
- Firefox Android does not have complete feature parity with desktop browsers.
- Mobile background contexts may be stopped and recreated.
- Mobile bandwidth, battery, and memory are constrained.
- OCR and translation quality vary by language, typography, image quality, and provider.
- Only synthetic, licensed, or public-domain assets may be committed as fixtures.
