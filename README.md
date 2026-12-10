**English** | [简体中文](./README.zh-CN.md) · [SKILL.md](./SKILL.md) · [llms.txt](./llms.txt)

# Design Lineage (源流)

**A cross-model UI & frontend agent skill grounded in design history, optical physics, CJK/Latin typography engineering, and 2× headless Chrome visual self-audit.** It is neither a CSS template kit nor a rigid ban list — it teaches coding agents *why* masters structured space, ink, and contrast, so models stop outputting purple AI slop and converge on production-grade interfaces.

![Design Lineage 2×2 Cross-Model Benchmark — Identical Portfolio Terminal Prompt](./docs/showcase/benchmark-2x2.png)

### Cross-Model 2×2 Benchmark (Identical Prompt, Lossless `2880×1800` Captures)

Both Gemini (Antigravity) and GPT (Codex) received the exact same zero-hint business prompt to build an offline multi-asset portfolio terminal with live `EN / 中文` switching. Open any **Live Demo** to test real interaction (`?lang=zh` for Chinese), inspect the untouched **Raw HTML**, or click the lossless **`2880×1800` PNG**:

| Model / Agent | Bare Prompt (Baseline) | + Design Lineage |
| :--- | :--- | :--- |
| **Gemini / Antigravity** | **MERIDIAN** — 6 KPI cards · neon blue glow · 40+ pill tags<br>[Live Demo](https://jaqennn.github.io/design-lineage/docs/showcase/demos/antigravity-bare.html) · [Raw HTML](./docs/showcase/demos/antigravity-bare.html) · [2880×1800 PNG](./docs/showcase/antigravity-bare-en.png) | **DATUM (衡准)** — Warm charcoal darkroom · frameless axes · percentile gauge<br>[Live Demo](https://jaqennn.github.io/design-lineage/docs/showcase/demos/antigravity-skill.html) · [Raw HTML](./docs/showcase/demos/antigravity-skill.html) · [2880×1800 PNG](./docs/showcase/antigravity-skill-en.png) |
| **GPT / Codex** | **Stratum (层序)** — AI purple · white cards · decorative 3D mesh<br>[Live Demo](https://jaqennn.github.io/design-lineage/docs/showcase/demos/codex-bare.html) · [Raw HTML](./docs/showcase/demos/codex-bare.html) · [2880×1800 PNG](./docs/showcase/codex-bare-en.png) | **Caliper (游标)** — Warm paper Swiss print · ink palette · excess caliper mark<br>[Live Demo](https://jaqennn.github.io/design-lineage/docs/showcase/demos/codex-skill.html) · [Raw HTML](./docs/showcase/demos/codex-skill.html) · [2880×1800 PNG](./docs/showcase/codex-skill-en.png) |

*Note: Live demos are preserved verbatim from the 1440×900 benchmark capture (zero manual CSS edits, SHA-256 verified) and may show outer margins on 2K/4K displays.*

> Notice that **DATUM** (warm charcoal darkroom) and **Caliper** (warm paper Swiss print) came from the **same skill and the same lineage** (`03-swiss-editorial`) without locking down a theme or CSS skin. Design Lineage constrains physics, hierarchy, and craft — not visual identity.

<details>
<summary><strong>Reproduce this benchmark: exact zero-hint prompt &amp; raw interactive HTML demos</strong></summary>

- **Control variables**: 100% identical pure business prompt (zero aesthetic hints — no mention of colors, dark/light theme, Swiss grid, card removal, or banning purple); single independent variable = loading `design-lineage` vs. isolated blank session; zero human post-editing on any archived HTML file (`0` external CDNs, `0` console errors); captured directly via local headless Chrome at `1440×900 @ 2x`.
- **Full protocol &amp; verbatim Chinese original**: See [`docs/showcase/BENCHMARK.md`](./docs/showcase/BENCHMARK.md) (also lists `?lang=zh` direct links for all 4 interactive demos).

**Exact Zero-Hint Prompt (English Translation — verbatim Chinese original in [`BENCHMARK.md`](./docs/showcase/BENCHMARK.md)):**

````markdown
Please design and build a desktop web frontend prototype of a "Cross-Market Multi-Asset Portfolio & Valuation Review Terminal" for sophisticated individual investors.

### 1. Naming & Bilingual Switching
1. **Default English UI & Product Name**: Invent a concise, professional English product name and render the interface in full English by default.
2. **Full Real-Time `EN / 中文` Switching**: Provide a language switcher in the header and support URL parameters (`?lang=en` / `?lang=zh`) to open directly in either language. Upon switching, all navigation items, metric labels, chart legends and hover readouts, table column headers, asset names/classes, risk alerts, and macro calendar entries must translate 100% synchronously with zero mixed language, and without column squeezing, text truncation, or button misalignment.

### 2. Core Information Modules (Realistic Mock Data, Baseline Viewport `1440×900`)
Populate internally consistent mock data (8–10 positions spanning US tech equities, Hong Kong equities, BTC, and USD cash / short-term T-Bills) covering all 4 modules below:

1. **Core NAV & Key Metrics**:
   - Display Total Net Asset Value (with USD / CNY display toggle or dual display), Daily P&L, YTD Cumulative Return (with excess return vs. S&P 500), Cash & Short-Term T-Bills allocation, 1Y Max Drawdown, and Sharpe Ratio.
2. **Linked NAV & Drawdown Analysis Chart**:
   - Render a genuine 1-year "Portfolio NAV vs. Benchmark" curve paired with an underwater drawdown chart underneath using hand-coded native SVG or Canvas, supporting timeframe switching (`1M / 3M / YTD / 1Y / ALL`) and hover inspection of exact date NAV, excess return, and drawdown values.
3. **Holdings & Valuation Matrix Table**:
   - Required columns: Ticker & Name, Asset Class, Weight (with proportion bar), Current Price & Cost Basis, Daily Change, Cumulative Unrealized P&L (amount + %), Valuation / Cycle Level (e.g., historical PE percentile or cycle stage), and 30D Sparkline.
   - Support filtering by asset class (`All / US Equities / HK Equities / Digital Assets / Cash & T-Bills`, with matching Chinese translations) and sorting via column headers (by weight and P&L); keep all numerical columns strictly tabular and right-aligned.
4. **Exposure & Macro Calendar**:
   - Asset-class and currency (`USD / HKD / BTC / CNY`) exposure breakdown.
   - Portfolio concentration risk alerts (top-3 holdings share, single-asset volatility warning) and key earnings & macro interest-rate events over the next two weeks.

### 3. Engineering & Dual-Screenshot Delivery
- Output a single self-contained offline `index.html` that opens directly with zero broken CDNs and zero console errors (native hand-coded SVG/Canvas charts; working filter, sort, timeframe, currency, and EN/ZH switching logic).
- Render and export both English and Chinese high-resolution screenshots using local headless Chrome at `1440×900 @ 2x` (`2880×1800` actual output).
````

</details>

<details>
<summary><strong>View Chinese UI Captures (4× 2880×1800 Lossless PNGs — Live EN/ZH Switch &amp; CJK Typography Verification)</strong></summary>

Toggling the exact same builds into Chinese verifies CJK/Latin optical sizing, `tabular-nums` alignment, zero faux-bold artifacts, and zero layout shift across all four outputs:

| Model / Agent | Bare Prompt (`中文`) | + Design Lineage (`中文`) |
| :--- | :---: | :---: |
| **Gemini / Antigravity** | [<img src="./docs/showcase/antigravity-bare-zh.png" alt="Antigravity Bare Prompt MERIDIAN Chinese" width="420">](./docs/showcase/antigravity-bare-zh.png)<br>[MERIDIAN (`2880×1800`)](./docs/showcase/antigravity-bare-zh.png) | [<img src="./docs/showcase/antigravity-skill-zh.png" alt="Antigravity + Design Lineage 衡准 Chinese" width="420">](./docs/showcase/antigravity-skill-zh.png)<br>[衡准 / DATUM (`2880×1800`)](./docs/showcase/antigravity-skill-zh.png) |
| **GPT / Codex** | [<img src="./docs/showcase/codex-bare-zh.png" alt="Codex Bare Prompt 层序 Chinese" width="420">](./docs/showcase/codex-bare-zh.png)<br>[层序 / Stratum (`2880×1800`)](./docs/showcase/codex-bare-zh.png) | [<img src="./docs/showcase/codex-skill-zh.png" alt="Codex + Design Lineage 游标 Chinese" width="420">](./docs/showcase/codex-skill-zh.png)<br>[游标 / Caliper (`2880×1800`)](./docs/showcase/codex-skill-zh.png) |

</details>

---

## Quick Install

### One-Line Universal Install (`skills` CLI)

```bash
npx skills add Jaqennn/design-lineage
```

### Manual Clone & Symlink (Claude Code / Codex / Antigravity / Cursor)

Clone once into a local directory, then symlink into the agent skill roots you use:

```bash
git clone https://github.com/Jaqennn/design-lineage.git ~/.local/share/design-lineage
```

```bash
# Claude Code
mkdir -p ~/.claude/skills && ln -s ~/.local/share/design-lineage ~/.claude/skills/design-lineage

# Codex
mkdir -p ~/.codex/skills && ln -s ~/.local/share/design-lineage ~/.codex/skills/design-lineage

# Antigravity
mkdir -p ~/.gemini/config/skills && ln -s ~/.local/share/design-lineage ~/.gemini/config/skills/design-lineage

# Cursor (project-level or user-level skills)
mkdir -p ~/.cursor/skills && ln -s ~/.local/share/design-lineage ~/.cursor/skills/design-lineage
```

<details>
<summary>Windows PowerShell junction commands</summary>

```powershell
git clone https://github.com/Jaqennn/design-lineage.git "$HOME\.local\share\design-lineage"

# Replace the destination root with .claude, .codex, .gemini\config, or .cursor as needed
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
New-Item -ItemType Junction -Path "$HOME\.claude\skills\design-lineage" -Target "$HOME\.local\share\design-lineage"
```

</details>

---

## For AI Agents

If a user gives you this repository URL (`https://github.com/Jaqennn/design-lineage`) or invokes `design-lineage`, follow this strict progressive-disclosure protocol — **never bulk-read every lineage or every reference image**:

1. **Triage via [`SKILL.md`](./SKILL.md)**: Select **1 execution mode** (`Mode A`: Naming & SVG Logo, `Mode B`: UI Design / Redesign / Audit, `Mode C`: Full Identity → UI, `Mode D`: Existing Project Audit & Facelift without touching business logic; conditionally load [`core/mobile-touch.md`](./core/mobile-touch.md) only for iOS / Android / mobile web tasks, and [`visual/narrative-staging.md`](./visual/narrative-staging.md) only for narrative illustrations/storyboards — zero extra tokens on desktop/TV tasks) and **1 lineage** (`01`–`07`). For multi-page/iterative repos, persist the chosen lineage, tokens, fonts, and exemption in `.design-lineage/lock.md` (`≤ 40` lines) to prevent cross-session drift.
2. **Load only the mode whitelist**:
   - `Mode A`: [`identity/naming-logo.md`](./identity/naming-logo.md) + 1 `lineages/<id>/LINEAGE.md`.
   - `Mode B`: [`core/physics.md`](./core/physics.md) + [`core/typography-cjk.md`](./core/typography-cjk.md) + [`core/primitives.css`](./core/primitives.css) + 1 `lineages/<id>/LINEAGE.md`.
3. **Sample 2–3 orthogonal anchor images max**: Read [`core/refs/README.md`](./core/refs/README.md) and the matched `lineages/<id>/refs/README.md`, then inspect only **2–3 images** matching your polarity (1 historical masterwork + 1 modern digital translation + optional typography/data anchor).
4. **Lock a 5-line Art Direction Brief before coding**: Pick 1 of 5 **Spatial Theaters** (`Monumental Stage` / `Eccentric Torque` / `Specimen Matrix` / `Precision Workbench` / `Breathing Scroll`) with a `≥ 3:1` visual anchor, select 1 **homologous palette variation**, declare CJK/Latin font pairing + display de-bolding, enforce visual weight budget, and commit 1 bold **Signature Move** (plus any Layer-2 exemption).
5. **Run Deterministic Gate Audit + `v1 → v2` 2× Visual Self-Audit**: First run `python scripts/gate-audit.py <target> --lineage <id>` (zero external deps; non-zero exit blocks delivery on bad transitions, dead `#000`, YaHei faux-bold, fake Google Fonts CDNs, UI emojis, >5-primitive logo SVGs, or lineage redlines). Then render `v1.png` using local Chrome/Edge headless at `--force-device-scale-factor=2` (never install Playwright/Puppeteer, never scan full disks), inspect against **Gate A** and **Gate B** (Squint Test, Hierarchy Inversion Test, Tufte Erase Test, **Poster Worthiness**), fix `≥ 3` quantified defects into `v2.png`, and re-verify.

---

## The Seven Lineages

Choose **exactly one** lineage per product. Each lineage defines historical visual grammar, optical ratios, per-image CSS anatomy fallback, and hard redlines — **not a fixed color skin**: the same lineage naturally branches into a warm charcoal darkroom or a warm paper print surface depending on context and model judgment.

| Lineage ID | Historical Roots | Best Fit & Polarity | Spec |
| :--- | :--- | :--- | :--- |
| `01-bauhaus-spatial` | **Bauhaus / HfG Ulm / Braun** — Albers luminance depth, asymmetric torque, 92/3 functional signal ratio | Productivity apps, native desktop/mobile tools, media players, control panels (Light & Dark, neutral restraint) | [LINEAGE.md](./lineages/01-bauhaus-spatial/LINEAGE.md) |
| `02-wayfinding-clarity` | **Otl Aicher / Massimo Vignelli / Edward Tufte** — 0.5s glanceability, `0°/45°/90°` pictograms, data-ink ratio | 10-foot TV UI, cast standby screens, lightweight macro status boards, automotive, setup/pairing flows (Dark / High-Contrast first) | [LINEAGE.md](./lineages/02-wayfinding-clarity/LINEAGE.md) |
| `03-swiss-editorial` | **Müller-Brockmann / Armin Hofmann / Emil Ruder** — Mathematical grid, `≥ 3.5:1` scale cliffs, frameless horizontal axes | Knowledge bases, API docs, long-form readers, B2B consoles, high-trust product sites (Warm paper & Darkroom) | [LINEAGE.md](./lineages/03-swiss-editorial/LINEAGE.md) |
| `04-organic-ma` | **Song Dynasty Woodblock Margins & Eastern "Ma" (间)** — 48–56% open margins, warm cotton paper, restrained earth ink | Eastern literary notes & journals, slow reading/writing, wellness & tea/culture craft tools (Warm Light first) | [LINEAGE.md](./lineages/04-organic-ma/LINEAGE.md) |
| `05-dark-telemetry` | **Tektronix CRT / Apollo DSKY / NASA MEDS Glass Cockpit** — Night-flight zero-glare darkroom, phosphor trace contrast, tabular density | Real-time observability dashboards, quant/trading terminals, audio DAWs, DevOps & hardware telemetry consoles (Dark-Only) | [LINEAGE.md](./lineages/05-dark-telemetry/LINEAGE.md) |
| `06-nordic-tactile` | **Alvar Aalto Bentwood / Kaj Franck Teema / Things 3 & Ulysses** — Diffused light gray trough, organic radii, millimeter paper elevation | Consumer task/calendar/habit apps, focused writing tools, smart home & tactile everyday software (Light-first) | [LINEAGE.md](./lineages/06-nordic-tactile/LINEAGE.md) |
| `07-structural-brutalism` | **El Lissitzky / Le Corbusier & Barbican Concrete / European Type Foundries** — Exposed `1px` rules, `≥ 5:1` scale cliffs, raw concrete poise | Avant-garde studio sites, type foundries/exhibitions, minimalist industrial hardware launches, flagship geek landing pages (Cold gray / Monochrome) | [LINEAGE.md](./lineages/07-structural-brutalism/LINEAGE.md) |

---

## Repository Structure

```text
design-lineage/
├── SKILL.md                          # Triage router, 5-line brief & 2x dual-gate protocol
├── core/
│   ├── physics.md                    # 3-layer optical physics, exemptions & tension laws
│   ├── typography-cjk.md             # 6 Latin archetypes, free commercial CJK pairings, W3C CLREQ & icon optics
│   ├── mobile-touch.md               # On-demand iOS (SwiftUI) / Android (Compose) / mobile web touch ergonomics
│   ├── primitives.css                # <= 100-line deterministic OKLCH, CJK & concentric-radius primitives
│   └── refs/                         # 4 typography & margin anchor plates
├── identity/
│   └── naming-logo.md                # First-principles naming (EN/ZH) & 16x16px SVG logo gates
├── scripts/
│   └── gate-audit.py                 # Zero-dependency Python 3 deterministic static Gate-A blocker
├── lineages/
│   ├── 01-bauhaus-spatial/           # LINEAGE.md + 3 pure-blood refs
│   ├── 02-wayfinding-clarity/        # LINEAGE.md + 3 orthogonal refs
│   ├── 03-swiss-editorial/           # LINEAGE.md + 5 orthogonal refs
│   ├── 04-organic-ma/                # LINEAGE.md + 3 orthogonal refs
│   ├── 05-dark-telemetry/            # LINEAGE.md + 4 orthogonal refs
│   ├── 06-nordic-tactile/            # LINEAGE.md + 4 orthogonal refs
│   └── 07-structural-brutalism/      # LINEAGE.md + 4 orthogonal refs
├── visual/
│   └── narrative-staging.md          # On-demand staging laws for narrative illustrations/storyboards
├── docs/showcase/                    # 2x2 poster, 8 lossless PNGs, BENCHMARK.md & 4 untouched HTML demos
├── llms.txt                          # Compact machine-readable index for LLM search & coding agents
└── LICENSE                           # MIT License
```

### Boundaries (What Design Lineage Does & Does Not Do)

- **Does**: Works across Claude Code, Codex, Antigravity, Cursor, and any agent that reads `SKILL.md`; supports web, desktop, mobile, and 10-foot TV UIs; handles bilingual CJK + Latin typography physics natively; ships zero runtime dependencies.
- **Does not**: Ship a React/Tailwind component library, lock projects into a single theme, bundle font binaries inside the skill repo, or install Playwright/Puppeteer.

---

## License & Reference Attribution

- **Skill Documents, Prompts, CSS Primitives & Benchmark Assets**: Released under the **[MIT License](./LICENSE)** (`Copyright (c) 2026 Jaqennn`).
- **Visual Reference Plates (`core/refs/` & `lineages/*/refs/`)**: Historical design works, typography specimens, and third-party software UI screenshots included under `refs/` are provided **strictly for non-commercial educational study and visual calibration**. All copyrights and trademarks remain the sole property of their respective authors, estates, foundries, and companies. If you are a rights holder and would like any reference image removed, please open a GitHub Issue and it will be taken down promptly.
