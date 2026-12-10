# Cross-Model 2×2 Blind Benchmark Protocol (`BENCHMARK.md`)

> [English README](../../README.md) · [简体中文 README](../../README.zh-CN.md) · [SKILL.md](../../SKILL.md)

This document records the exact zero-hint control protocol, untouched interactive HTML artifacts, and verbatim prompts used to produce the 2×2 cross-model comparison in [benchmark-2x2.png](./benchmark-2x2.png).

---

## 1. Control Protocol（实验控制变量）

- **100% Identical Zero-Hint Business Prompt（100% 同一零审美暗示提示词）**：All four runs received the exact same pure functional specification below. The prompt contains **zero aesthetic hints** — no mention of color palettes, dark vs. light polarity, Swiss grid, cardless layouts, borderless tables, or banning purple/gradients/pills.
- **Single Independent Variable（唯一自变量）**：Whether `design-lineage` was loaded. Both bare baseline runs were executed in clean blank sessions explicitly isolated from reading any local skill files.
- **Zero Manual Post-Editing（零人工手改）**：Every artifact in [`demos/`](./demos/) is a single-pass, self-contained offline HTML file (`0` external CDN dependencies, `0` console errors) with **zero human edits to HTML, CSS, or JS**. Both English and Chinese `2880×1800` screenshots were captured directly from these untouched files via local headless Chrome at `1440×900 @ 2x`.
- **Interactive Live Verification（可在线交互验证）**：Open any live GitHub Pages URL below to test live `EN / 中文` switching, `USD / CNY` valuation toggles, `1M / 3M / YTD / 1Y / ALL` chart ranges, hover readouts, category filters, and column sorting. Append `?lang=zh` to any Live Demo URL to open directly in Chinese (or `?lang=en` for English).

| Model / Agent | Condition | Artifact | Live Demo (GitHub Pages) | Raw HTML (Untouched) | Lossless `2880×1800` Captures |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Gemini / Antigravity** | Bare Prompt | **MERIDIAN** | [Live EN](https://jaqennn.github.io/design-lineage/docs/showcase/demos/antigravity-bare.html) · [Live 中文](https://jaqennn.github.io/design-lineage/docs/showcase/demos/antigravity-bare.html?lang=zh) | [`antigravity-bare.html`](./demos/antigravity-bare.html) | [EN](./antigravity-bare-en.png) · [中文](./antigravity-bare-zh.png) |
| **Gemini / Antigravity** | `+ Design Lineage` | **DATUM (衡准)** | [Live EN](https://jaqennn.github.io/design-lineage/docs/showcase/demos/antigravity-skill.html) · [Live 中文](https://jaqennn.github.io/design-lineage/docs/showcase/demos/antigravity-skill.html?lang=zh) | [`antigravity-skill.html`](./demos/antigravity-skill.html) | [EN](./antigravity-skill-en.png) · [中文](./antigravity-skill-zh.png) |
| **GPT / Codex** | Bare Prompt | **Stratum (层序)** | [Live EN](https://jaqennn.github.io/design-lineage/docs/showcase/demos/codex-bare.html) · [Live 中文](https://jaqennn.github.io/design-lineage/docs/showcase/demos/codex-bare.html?lang=zh) | [`codex-bare.html`](./demos/codex-bare.html) | [EN](./codex-bare-en.png) · [中文](./codex-bare-zh.png) |
| **GPT / Codex** | `+ Design Lineage` | **Caliper (游标)** | [Live EN](https://jaqennn.github.io/design-lineage/docs/showcase/demos/codex-skill.html) · [Live 中文](https://jaqennn.github.io/design-lineage/docs/showcase/demos/codex-skill.html?lang=zh) | [`codex-skill.html`](./demos/codex-skill.html) | [EN](./codex-skill-en.png) · [中文](./codex-skill-zh.png) |

> **Viewport Note（视口说明）**：Live demos are preserved verbatim from the `1440×900` benchmark capture (zero manual CSS edits, SHA-256 verified) and may show outer margins on 2K/4K displays. 在线 Demo 为 `1440×900` 盲测原件逐字节归档（未人工修改一行 CSS，SHA-256 一致），在 2K/4K 大屏下可能保留原定视口外边距。

---

## 2. Original Prompt — Chinese（原版纯业务提示词原文）

The exact verbatim prompt fed into all four runs, preserved character-for-character:

````markdown
请为我设计并实现一个面向专业个人投资者的 Web 桌面端「跨市场多资产持仓与估值复盘终端」前端原型。

### 一、命名与双语切换
1. **默认英文界面与英文品牌名**：请自拟一个专业、简洁的英文产品名，默认以全英文界面呈现；
2. **完整实时 `EN / 中文` 切换**：在顶栏提供语言切换按钮，并支持通过 URL 参数（`?lang=en` / `?lang=zh`）直达对应语言。切换后，所有导航、指标标签、图表图例与悬浮读数、表格列头、资产名称/类别、风险提示与宏观日程须 100% 同步翻译，无中英夹杂，且切换后不能出现列宽挤压、文字截断或按钮错位。

### 二、核心信息模块（真实感模拟数据，基准视口 `1440×900`）
填充逻辑自洽的模拟数据（覆盖美股科技、港股权益、BTC 及美元现金/短期国债，共 8–10 笔持仓），完整呈现以下 4 组模块：

1. **核心净值与关键指标**：
   - 展示总净值（支持 USD / CNY 计价切换或双显）、当日盈亏、年内累计收益率（对比 S&P 500 / 标普500 基准超额）、现金及短债占比、近一年最大回撤与夏普比率。
2. **净值与回撤联动分析图**：
   - 使用原生 SVG 或 Canvas 真实绘制近 1 年「组合净值曲线 vs 基准曲线」与下方水下回撤图，支持时间区间切换（`1M / 3M / YTD / 1Y / ALL`）与鼠标悬浮查看具体日期的净值、超额与回撤读数。
3. **持仓与估值矩阵表**：
   - 列字段须包含：代码与名称、资产类别、仓位占比（带比例条）、现价与持仓成本、当日涨跌、累计浮动盈亏（金额+百分比）、估值/周期水位（如 PE 历史分位或周期定位）、30 日微型趋势线（Sparkline）；
   - 支持按资产类别筛选（All / US Equities / HK Equities / Digital Assets / Cash & T-Bills，中文对应翻译）及点击表头按仓位、盈亏排序；数值严格等宽右对齐。
4. **风险敞口与宏观日程区**：
   - 资产类别与币种（USD / HKD / BTC / CNY）暴露分布；
   - 组合集中度风险提示（前三大重仓占比、单一资产波动提示）及未来两周关键财报与宏观利率日程。

### 三、工程与双图交付
- 输出单页可离线直接打开的 `index.html`（无断链 CDN、无控制台报错；图表手写原生 SVG/Canvas，筛选/排序/时间周期/货币与中英切换逻辑全部真实可用）；
- 调用本机 Chrome 无头模式按 `1440×900 @ 2x`（实出 `2880×1800`）分别渲染并导出英文与中文两张高清截图。
````

---

## 3. English Translation for Reproduction（忠实英文译文）

Faithful, zero-aesthetic-hint translation for reproducing this benchmark directly on Claude Code, Cursor, Codex, or Antigravity:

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
