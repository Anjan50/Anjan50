# Instructions for coding agents

This repository renders a GitHub profile. `README.md` is the page and `assets/` holds its artwork.

## Rules

- Never invent or round up a metric. Every number needs a source the owner can explain.
- Label mockups as mockups, and say when a project's code is private.
- Every image needs an `alt` attribute. Every SVG needs a `<title>` and must respect `prefers-reduced-motion`.
- Load no images from third-party services. GitHub's own workflow badges are the only exception.
- Pin every action to a full commit SHA, and give each job only the permissions it uses.

## Before opening a pull request

Run `python scripts/check_profile.py --links`. It must report 0 problems.
