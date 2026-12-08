# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Single-page website for **Huertas Films** (a filmmaker): name/tagline header, three service cards, and a contact section (email, WhatsApp link, Instagram). The user communicates in Spanish; page content is in Spanish.

## Structure

- Everything lives in `index.html`: HTML plus all CSS in an inline `<style>` block. No JavaScript, no frameworks, no external fonts, no build step, no tests.
- Visual style: dark background (`#0f0f10`), cards `#1a1a1c` with `#2a2a2d` borders, gold accent `#d4a24c`. Reuse these values when adding sections so the page stays consistent.
- Layout is responsive via CSS grid/flex (`auto-fit` cards stack on mobile).

## Running

Open the file directly in a browser — no server needed:

```
start index.html
```

## Deployment

- Remote: `https://github.com/niteedo/huertas-films` (branch `main`, public).
- Published with GitHub Pages from `main` / root at https://niteedo.github.io/huertas-films/. Any push to `main` redeploys automatically within a couple of minutes.
- Git pushes over HTTPS use the Windows Git Credential Manager; credentials are already stored.

## Notes

- Contact details in the page (email, WhatsApp number in the `wa.me` link, Instagram handle) are real and intentionally public. The phone number was deliberately replaced by a WhatsApp link instead of being displayed — don't reintroduce a visible phone number.
