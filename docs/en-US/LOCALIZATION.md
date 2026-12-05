<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Localization

## Supported locales

- **Russian (ru)** is the primary language for the project, interface, and documentation.
- **English (US) (en-US)** is the secondary locale.

## Interface behavior

- The demo opens in Russian on first visit.
- The language selector is placed in the top bar.
- The selected locale is stored in localStorage under the moonwell.locale key.
- If browser storage is unavailable, the demo remains usable and falls back to Russian.
- The root HTML lang attribute changes with the selected locale.

## Documentation

- Root files README.md and docs/*.md are the Russian versions.
- The English project landing page is README.en-US.md.
- English documentation lives in docs/en-US/.
- GitHub displays the Russian README by default.

## Rules for new strings

1. Write new interface copy in Russian first.
2. Add an accurate US English translation.
3. Preserve meaning rather than translating word for word.
4. Do not localize proper names, file names, identifiers, attribute values, or internal keys.
5. Use clear, concise wording and consistent terminology throughout the interface.
6. Use browser internationalization APIs such as Intl.DateTimeFormat and Intl.NumberFormat for dates, numbers, and formats as the project grows.

## Verification

- Check both locales across all five concepts.
- Check control labels, placeholders, aria labels, and notifications.
- Test search and entry creation after changing the locale.
- Reload the page and confirm the selected language is restored.
- Make sure Russian text is not clipped in narrow navigation and controls.
