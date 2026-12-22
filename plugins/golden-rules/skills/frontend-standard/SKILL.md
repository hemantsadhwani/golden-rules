---
name: frontend-standard
description: House rules for web screens so every page looks and behaves like one product: use the project's tokens and components, typed data, every state handled, accessibility checked. Use when building, changing or reviewing any user interface, page, component or style.
paths:
  - "**/*.tsx"
  - "**/*.jsx"
  - "**/*.css"
  - "**/*.html"
---

# Frontend

A standard look comes from using the same parts every time, not from designing each screen afresh.

## Step 1. Find what the project already has

- Find the stack, the token file and the component folder. Read them; never assume.
- If the project has them, use them. This skill does not replace a project's own design.
- For a new project, start from the house default below.

## House default for new work

| Part | Choice |
|---|---|
| Build | Vite, React, TypeScript |
| Style | Tailwind, with tokens as CSS variables in one file |
| Components | shadcn/ui, kept in `components/ui/` |
| Icons, charts | lucide, Recharts |
| Tests | Vitest for components, Playwright for the main path, axe for accessibility |

The starting tokens are in [tokens.css](tokens.css): one accent colour, system fonts, light and dark.

## Rules

1. **Colours, spacing and radius come from tokens.** No raw hex value and no one-off pixel size in a component.
2. **Use an existing component first.** A new shared component goes in `components/ui/`, once.
3. **Types for service data are generated from the service.** Do not hand-type a response shape.
4. **Every screen handles four states:** loading, empty, error and filled.
5. **One accent colour.** Green and red mean good and bad, and nothing else.
6. **Charts use the series colours in their fixed order,** and each chart has a legend and a table.
7. **Text is plain.** A button says what it does: "Publish report", not "Submit".
8. **No font or script from another site** unless the project already allows it.

## Check before delivery

Run through this on the real page, not from the code.

- **Contrast.** Text 4.5 to 1 against its background; icons and chart marks 3 to 1.
- **Keyboard.** Every control can be reached and used with the keyboard. Focus is visible.
- **Labels.** Every input and icon button has a name a screen reader can say.
- **Colour is not the only signal.** A status also has a word or an icon.
- **Small screen.** The page works at 375 pixels wide. Touch targets are at least 44 pixels.
- **Dark mode.** Checked on its own, not assumed from light mode.
- **Motion.** Nothing essential depends on animation; reduced-motion is respected.
- **States.** Loading, empty and error were each seen once.

## The browser tool

This plugin brings one browser tool, Chrome DevTools (`chrome-devtools`). Use it for the check above:

- **Screens.** Open the page at desktop width and at 375 pixels; take the screenshots.
- **Console.** A first visit shows no error.
- **Network.** No request fails, and nothing loads from another site.
- **Speed.** Record one performance trace of a first visit. Report its summary, never the raw trace: it is large.
- **Slow network.** Load once on a slow network, to see the loading state.

It opens its own Chrome with no sign-in. For a page behind sign-in, sign in once in that window.

## Proof

Show a screenshot at desktop width and at 375 pixels, in light and in dark,
plus the output of the component tests and the accessibility check.
