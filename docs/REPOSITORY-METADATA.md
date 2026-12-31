# Repository Metadata Change Set

GitHub integration available to this session can create repositories and write files, but exposes no
operation for repository **description** or **topics**. Everything below is therefore prepared and
ready to apply — either through the web UI (Settings → General on each repo) or with a token that
has `repo` scope:

```bash
# Requires GITHUB_TOKEN with repo scope. Run locally; review before executing.
gh api -X PATCH repos/samsonmusyoka/<repo> \
  -f description="<description below>" \
  -f homepage="https://skmusyoka.in/"

gh api -X PUT repos/samsonmusyoka/<repo>/topics \
  -H "Accept: application/vnd.github.mercy-preview+json" \
  -f "names[]=<topic>" -f "names[]=<topic>"
```

Rules applied: max ~180 characters per description; max 20 topics per repo; lowercase hyphenated
topics; **no topic is assigned unless the capability exists in that repository's code**.

## Priority 1 — Tier A repos missing topics

### `ScreenAgent` · already has 20 topics, keep as is, add description keyword "Nairobi"

### `verdant-farm-os`
- **Description:** keep current, then append authorship: ` — built by Samson Musyoka (SKMusyoka), Nairobi, Kenya`
- **Topics:** `php` `php8` `mysql` `mysql8` `farm-management` `kpi-dashboard` `rest-api` `json-api` `vanilla-javascript` `full-stack` `web-application` `samson-musyoka` `skmusyoka` `kenya`

### `zara`
- **Description:** keep current (already strong, states the privacy invariants)
- **Topics:** `csharp` `dotnet` `dotnet8` `wpf` `windows` `privacy` `consent-first` `open-source` `interview-assistant` `transparency` `no-telemetry` `samson-musyoka` `skmusyoka`

### `PhantomMotion`
- **Description:** keep current
- **Topics:** `powershell` `windows` `mouse-jiggler` `keep-awake` `automation` `utility` `rdp` `zero-dependencies` `scripting` `it-operations` `samson-musyoka` `skmusyoka`

## Priority 2 — the ICT / network automation cluster (largest SEO gap)

These repositories are the direct evidence for **Network Automation**, **ICT Automation** and
**IT Operations** keywords, yet all are currently invisible to search.

> ⚠️ Confirm the intended purpose of each before applying — descriptions must match what the code
> actually does. Where a repository is a superseded draft, prefer archiving over documenting.

### `noc` — Network Operations Centre
- **Description:** `Network Operations Centre toolkit by Samson Musyoka (SKMusyoka): NOC dashboards, device monitoring and ICT operations automation.`
- **Topics:** `noc` `network-monitoring` `network-operations` `ict` `it-operations` `infrastructure-monitoring` `automation` `network-engineering` `samson-musyoka` `skmusyoka` `kenya`

### `netopsfixed` / `netops-nologin` / `-netops2026` / `admin-netops2026`
- **Description (per repo, adjust to actual scope):** `NetOps — network operations and automation dashboard by Samson Musyoka (SKMusyoka).` plus the differentiating subset (`administrative console`, `no-auth demo build`, `2026 revision`).
- **Topics:** `netops` `network-automation` `network-engineering` `noc` `it-operations` `dashboard` `automation` `samson-musyoka` `skmusyoka`
- **Note:** `-netops2026` has a leading hyphen, which is awkward in URLs and shell paths. Consider
  renaming to `netops-2026` — a rename keeps stars and issues and GitHub redirects old URLs.

### `bash`
- **Description:** `Bash automation utilities by Samson Musyoka (SKMusyoka) for Linux system administration and IT operations.`
- **Topics:** `bash` `shell-scripting` `linux` `automation` `system-administration` `devops` `it-operations` `samson-musyoka` `skmusyoka`

## Priority 3 — other real projects

### `introduction-to-computer-vision`
- **Description:** `Introduction to Computer Vision — practical Python exercises and worked examples by Samson Musyoka (SKMusyoka).`
- **Topics:** `python` `computer-vision` `opencv` `machine-learning` `tutorial` `learning` `samson-musyoka`

### `sk-tool`
- **Description:** `sk-tool — command-line automation utility by Samson Musyoka (SKMusyoka) for recurring engineering and IT operations tasks.`
- **Topics:** `python` `cli` `automation` `productivity` `developer-tools` `samson-musyoka` `skmusyoka`

### `quantum-architects-pro` / `myportfolio` / `vio` / `fullcms` / `kzo` / `sshop` / `swiftcart1` / `sblogupdated` / `blg1` / `yamue`
- **Description template:** `<Project> — <one factual sentence about what it does> by Samson Musyoka (SKMusyoka), Nairobi, Kenya.`
- **Topics:** derive strictly from observable stack: `php` `mysql` `typescript` `astro` `website` `blog` `ecommerce` `cms` + `samson-musyoka`

### `loggy3` / `loggy32.1` / `loggy2.2.1` (version-snapshot duplicates)
- Keep only the newest as the canonical repo; add `powershell` `logging` `automation` `it-operations` `samson-musyoka`.
- For the older two, set the description to `Superseded by loggy3 — archived snapshot.` and mark
  **archived**. Archiving is non-destructive and reversible, and it stops the account looking duplicated.

## Priority 4 — empty working snapshots

`project-ranch` `testingcloud` `newsk` `last` `tr` `m1` `m12` `sbr` `fully` `kza` `sb` `automa-canvas-port-main`

These are 0-byte or near-empty reservoirs. **Do not delete** (per the security rules). Instead either
(a) leave them unlisted and simply never pin them, or (b) if they are abandoned, set
`Description: Experimental scratch repository — not maintained.` and archive.

## README professionalisation order

Once metadata is applied, upgrade READMEs in this order — each gets the §9.1 structure, adapted to
real complexity, with no empty sections:

1. `ScreenAgent` (flagship; add architecture diagram + LLM provider setup + security note)
2. `skmusyoka-portfolio` (add Lighthouse results, structured-data explanation)
3. `verdant-farm-os` (add schema diagram, install, configuration, API reference)
4. `the-big-picture` (add CMS role matrix, PWA notes, SEO implementation)
5. `ScreenAgent-Offline-Copilot` (add offline/RAG data-flow diagram)
6. `zara` (add the transparency invariants table — this is the differentiator)
7. `PhantomMotion` (usage + parameters; already minimal and appropriate)

Each README closes with: **Developed by Samson Musyoka (SKMusyoka)** · Cloud, Automation and ICT
Engineering · Nairobi, Kenya · [skmusyoka.in](https://skmusyoka.in/)

## Explicitly not recommended

- Adding a LICENSE to repositories where ownership is a deliberate choice — a portfolio project can
  stay unlicensed; do not slap MIT on code that may be client work.
- Technology badges for anything not present in the code.
- Screenshots before they exist. Project banners should be added only when a real UI capture exists;
  until then the honest ASCII architecture block is better than a mock.
