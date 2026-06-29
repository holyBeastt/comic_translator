# Security Policy

## Supported versions

Until the first public release, only the current `main` branch and latest beta artifact are supported. After release, document supported extension and API versions here.

## Reporting a vulnerability

Do not open a public issue for a suspected vulnerability involving credentials, cross-user access, remote code execution, content leakage, extension update integrity, or provider quota abuse.

Use the repository's private security-reporting channel when configured. Include:

- affected commit/version;
- component: extension, API, worker, infrastructure, or provider integration;
- reproduction steps using synthetic data;
- expected and actual behavior;
- impact assessment;
- suggested mitigation if known.

Do not include real comic pages, user dialogue, tokens, cookies, provider keys, or other people's data in the report.

## Security design rules

- least-privilege browser permissions;
- no arbitrary server-side URL fetching;
- no access-control, DRM, paywall, or anti-bot bypass;
- no remote executable extension code;
- short-lived credentials and private object access;
- image decode limits;
- untrusted OCR/translation output is escaped and validated;
- no raw content in logs or metrics;
- temporary artifacts expire and deletion is monitored;
- worker tasks are idempotent and broker payloads use safe serialization.

See `docs/operations/security-privacy.md` for the full threat model.


## Supported client scope

Security support covers the documented Chromium desktop and Firefox Android builds. iOS, iPadOS, Safari, Chrome Android extension, and native Android app behavior are outside the current product scope.
