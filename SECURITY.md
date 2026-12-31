# Security Policy

Samson Musyoka (SKMusyoka) — Cloud Engineering, Automation Engineering and ICT Automation.

## This repository

This repository contains profile documentation and generated SVG assets only. It ships no
executable application code, no secrets and no infrastructure configuration.

Generated assets come from `profile.config.json` via `scripts/build_assets.py`, which uses the
Python standard library only and makes no network requests.

## Reporting a vulnerability

Please report a suspected vulnerability privately rather than opening a public issue:

- Open a **private security advisory** on the affected repository (Issues → Security advisories,
  or the repository *Security* tab → *Report a vulnerability*), or
- Contact me through the channels listed at [skmusyoka.in](https://skmusyoka.in/).

Include the repository, the affected file or version, and steps to reproduce. Please do not
publish exploit details before a fix is available.

I aim to acknowledge reports within 7 days.

## Hardening applied to automation

- Workflows run with `contents: read` by default and request write access only for the job that
  commits regenerated assets.
- Third-party actions are referenced by immutable commit SHA rather than a mutable tag.
- No secrets, tokens or credentials are required to regenerate the profile assets.
- No self-review or auto-merge of unreviewed generated output; asset changes arrive as commits
  with explanatory messages so they can be reverted individually.

## If you find a secret in one of my repositories

If you discover a committed credential in any public repository on this account, please report it
privately using the process above. I will rotate the affected credential and rewrite history where
necessary. I will not claim a credential has been revoked unless the rotation has actually happened.
