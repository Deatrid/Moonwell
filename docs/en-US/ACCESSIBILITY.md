<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Accessibility baseline

Moonwell concepts should remain usable by people who navigate with a keyboard, use assistive technology, or need reduced motion and clear contrast.

## Required baseline

- Use semantic landmarks: header, navigation, main, sections, and footer where appropriate.
- Use real buttons for actions and links for navigation.
- Associate every form control with a visible label or a meaningful accessible name.
- Preserve a clearly visible keyboard focus indicator.
- Support keyboard operation for navigation, forms, filters, and dialogs.
- Do not communicate selected, error, or success states through colour alone.
- Keep text readable and avoid very small helper text for essential instructions.
- Use a live region for brief status notifications.
- Respect `prefers-reduced-motion` and provide an explicit reduced-motion option when it is relevant.
- Ensure layouts reflow on narrow viewports without horizontal scrolling for ordinary content.

## Dialogs

- Use native `<dialog>` where it provides the required modal behaviour.
- Give the dialog an accessible name.
- Provide an obvious close/cancel action.
- Return focus to the control that opened the dialog when it closes.
- Do not use a modal for non-blocking messages.

## Contrast and colour

Check text and control contrast against the actual surface where each token is used. The token palette is a starting point, not proof of WCAG conformance. Use text, shape, icons, or labels as well as colour to communicate states.

## Testing checklist

- [ ] Complete the primary flow with keyboard only.
- [ ] Confirm focus is visible and follows a sensible order.
- [ ] Confirm controls expose useful names and states to assistive technology.
- [ ] Test at 320 px, 768 px, and a wide desktop viewport.
- [ ] Test browser zoom at 200%.
- [ ] Test with reduced motion enabled.
- [ ] Check colour contrast for body text, muted text, and controls.
- [ ] Ensure empty, error, and success states are understandable without colour.
