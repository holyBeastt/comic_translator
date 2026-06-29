# 13. Primary Technical References

Prefer official documentation and validate behavior against the versions used by the repository.

## Cross-browser extensions and Firefox Android

- Mozilla Extension Workshop — developing for Firefox Android: https://extensionworkshop.com/documentation/develop/developing-extensions-for-firefox-for-android/
- Mozilla Extension Workshop — desktop/Android differences: https://extensionworkshop.com/documentation/develop/differences-between-desktop-and-android-extensions/
- Mozilla Support — install Firefox Android extensions: https://support.mozilla.org/en-US/kb/find-and-install-add-ons-firefox-android
- MDN — WebExtensions: https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions
- MDN — `browser_specific_settings`: https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/browser_specific_settings
- MDN — background manifest key: https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/background
- Mozilla `web-ext`: https://extensionworkshop.com/documentation/develop/getting-started-with-web-ext/
- WXT: https://wxt.dev/
- WXT targeting browsers: https://wxt.dev/guide/essentials/target-different-browsers

## Chromium extensions

- Chrome Extensions overview: https://developer.chrome.com/docs/extensions/
- Manifest V3: https://developer.chrome.com/docs/extensions/develop/migrate/what-is-mv3
- Content scripts: https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts
- Extension service workers: https://developer.chrome.com/docs/extensions/develop/concepts/service-workers
- `activeTab`: https://developer.chrome.com/docs/extensions/develop/concepts/activeTab
- Scripting API: https://developer.chrome.com/docs/extensions/reference/api/scripting
- Tabs/capture API: https://developer.chrome.com/docs/extensions/reference/api/tabs
- Storage API: https://developer.chrome.com/docs/extensions/reference/api/storage

## Web platform

- Intersection Observer: https://developer.mozilla.org/docs/Web/API/Intersection_Observer_API
- Resize Observer: https://developer.mozilla.org/docs/Web/API/ResizeObserver
- Mutation Observer: https://developer.mozilla.org/docs/Web/API/MutationObserver
- Visual Viewport: https://developer.mozilla.org/docs/Web/API/Visual_Viewport_API
- IndexedDB: https://developer.mozilla.org/docs/Web/API/IndexedDB_API
- Shadow DOM: https://developer.mozilla.org/docs/Web/API/Web_components/Using_shadow_DOM

## Backend and tasks

- FastAPI: https://fastapi.tiangolo.com/
- FastAPI background-task caveat: https://fastapi.tiangolo.com/tutorial/background-tasks/
- SQLAlchemy: https://docs.sqlalchemy.org/
- Alembic: https://alembic.sqlalchemy.org/
- Celery tasks/retries: https://docs.celeryq.dev/en/stable/userguide/tasks.html
- PostgreSQL: https://www.postgresql.org/docs/
- Redis: https://redis.io/docs/

## Image and AI

- OpenCV: https://docs.opencv.org/
- Pillow: https://pillow.readthedocs.io/
- EasyOCR: https://github.com/JaidedAI/EasyOCR
- Unicode normalization: https://unicode.org/reports/tr15/

## API, security, and operations

- RFC 9457 Problem Details: https://www.rfc-editor.org/rfc/rfc9457
- OpenAPI: https://spec.openapis.org/oas/latest.html
- OWASP API Security: https://owasp.org/API-Security/
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- OWASP File Upload Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html
- OpenTelemetry: https://opentelemetry.io/docs/
- Prometheus practices: https://prometheus.io/docs/practices/
- GitHub Actions: https://docs.github.com/actions
- Docker multi-stage builds: https://docs.docker.com/build/building/multi-stage/

## Project policy

A reference is not automatically a decision. Accepted ADRs, requirements, and API contracts are the project source of truth.
