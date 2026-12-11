[English](./README.md) | **简体中文** · [SKILL.md](./SKILL.md) · [llms.txt](./llms.txt)

# 源流 Design Lineage

**一套基于设计史一手源流、光学物理、CJK 中西文排印工程与 2× 无头 Chrome 双门禁看图自审的跨模型 UI Skill。** 它不是 CSS 模板库，也不是一刀切的死板禁令表——它把包豪斯、公共导视、瑞士网格、宋本白口、暗黑遥测、北欧器物与粗野结构七大源流背后的空间与光学规律交给 AI Coding Agent，根治「紫蓝渐变 + 卡片墙 + 胶囊标签」的 AI 模板味，稳定产出器物级界面。

![源流 Design Lineage 2×2 跨模型实测对照海报](./docs/showcase/benchmark-2x2.png)

### 跨模型同题 2×2 实测对照（支持在线交互与 `2880×1800` 原图核验）

向 Gemini（Antigravity）与 GPT（Codex）输入完全相同的**零审美暗示**纯业务提示词（含实时 `EN / 中文` 切换），对比裸跑与加载「源流」后的产出。点击 **Live Demo** 可直接在线体验真实交互（URL 追加 `?lang=zh` 直达中文），亦可查阅零改动的 **Raw HTML** 原件或 `2880×1800` 无损原图：

| 模型 / Agent | 裸跑基线（Bare Prompt） | 加载源流（+ Design Lineage） |
| :--- | :--- | :--- |
| **Gemini / Antigravity** | **MERIDIAN** — 6 张等大 KPI 卡片 · 霓虹蓝发光 · 40+ 胶囊标签<br>[Live Demo](https://jaqennn.github.io/design-lineage/docs/showcase/demos/antigravity-bare.html) · [Raw HTML](./docs/showcase/demos/antigravity-bare.html) · [2880×1800 原图](./docs/showcase/antigravity-bare-en.png) | **DATUM（衡准）** — 暖炭黑暗房 · 撤框立轴 · 估值分位游标<br>[Live Demo](https://jaqennn.github.io/design-lineage/docs/showcase/demos/antigravity-skill.html) · [Raw HTML](./docs/showcase/demos/antigravity-skill.html) · [2880×1800 原图](./docs/showcase/antigravity-skill-en.png) |
| **GPT / Codex** | **Stratum（层序）** — 典型 AI 紫渐变 · 悬浮白卡片 · 装饰性 3D 网格<br>[Live Demo](https://jaqennn.github.io/design-lineage/docs/showcase/demos/codex-bare.html) · [Raw HTML](./docs/showcase/demos/codex-bare.html) · [2880×1800 原图](./docs/showcase/codex-bare-en.png) | **Caliper（游标）** — 暖纸白瑞士印刷面 · 矿墨色板 · 超额游标卡尺<br>[Live Demo](https://jaqennn.github.io/design-lineage/docs/showcase/demos/codex-skill.html) · [Raw HTML](./docs/showcase/demos/codex-skill.html) · [2880×1800 原图](./docs/showcase/codex-skill-en.png) |

*注：在线 Demo 为 1440×900 盲测原件逐字节归档（未人工修改一行 CSS，SHA-256 一致），在 2K/4K 大屏下可能保留原定视口外边距。*

> **DATUM（衡准）**的暖炭黑暗房与 **Caliper（游标）**的暖纸白瑞士印刷面，源自**同一套 Skill 与同一条源流**（`03-swiss-editorial`）。源流约束的是光学物理、层级悬崖与排印秩序，而非锁死固定皮肤。

<details>
<summary><strong>复现本次盲测：零审美暗示原版提示词与 4 份可交互 HTML 原件</strong></summary>

- **控制变量**：4 组运行使用 100% 同一纯业务提示词（未提及任何配色、深浅底色、瑞士网格、去卡片或禁紫等审美引导）；唯一自变量为是否挂载 `design-lineage`（裸跑组在空白会话中显式隔离）；归档的 4 份单页 HTML 均未修改一行代码（0 外部 CDN、0 控制台报错），由无头 Chrome `1440×900 @ 2x` 直接截出原图。
- **完整盲测协议、中文直达链接（`?lang=zh`）与英文复现译文**：详见 [`docs/showcase/BENCHMARK.md`](./docs/showcase/BENCHMARK.md)。

**原版纯业务提示词原文（一字未改）：**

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

</details>

<details>
<summary><strong>展开查看 4 张中文版 2880×1800 无损原图（验证 CJK/西文等宽混排与实时切换零错位）</strong></summary>

同一套前端产物直接点击右上角切换中文，核验汉字与西文数字光学等大、`tabular-nums` 对齐、无微软雅黑伪粗体发糊及实时切换零破版：

| 模型 / Agent | 裸跑基线（中文界面） | 加载源流（中文界面） |
| :--- | :---: | :---: |
| **Gemini / Antigravity** | [<img src="./docs/showcase/antigravity-bare-zh.png" alt="Antigravity 裸跑 MERIDIAN 中文界面" width="420">](./docs/showcase/antigravity-bare-zh.png)<br>[MERIDIAN（`2880×1800`）](./docs/showcase/antigravity-bare-zh.png) | [<img src="./docs/showcase/antigravity-skill-zh.png" alt="Antigravity 加载源流 衡准 中文界面" width="420">](./docs/showcase/antigravity-skill-zh.png)<br>[衡准 / DATUM（`2880×1800`）](./docs/showcase/antigravity-skill-zh.png) |
| **GPT / Codex** | [<img src="./docs/showcase/codex-bare-zh.png" alt="Codex 裸跑 层序 中文界面" width="420">](./docs/showcase/codex-bare-zh.png)<br>[层序 / Stratum（`2880×1800`）](./docs/showcase/codex-bare-zh.png) | [<img src="./docs/showcase/codex-skill-zh.png" alt="Codex 加载源流 游标 中文界面" width="420">](./docs/showcase/codex-skill-zh.png)<br>[游标 / Caliper（`2880×1800`）](./docs/showcase/codex-skill-zh.png) |

</details>

---

## 快速安装

### 一行直装（`skills` CLI）

```bash
npx skills add Jaqennn/design-lineage
```

### 克隆并软链（Claude Code / Codex / Antigravity / Cursor）

克隆到本地单一目录，再软链到对应 Agent 的技能目录即可保持同步更新：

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

# Cursor
mkdir -p ~/.cursor/skills && ln -s ~/.local/share/design-lineage ~/.cursor/skills/design-lineage
```

<details>
<summary>Windows PowerShell 目录联接（Junction）命令</summary>

```powershell
git clone https://github.com/Jaqennn/design-lineage.git "$HOME\.local\share\design-lineage"

# 按需将目标根目录替换为 .claude、.codex、.gemini\config 或 .cursor
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
New-Item -ItemType Junction -Path "$HOME\.claude\skills\design-lineage" -Target "$HOME\.local\share\design-lineage"
```

</details>

---

## 给 AI Agent 的直读协议

当你直接把本仓库链接（`https://github.com/Jaqennn/design-lineage`）发给 Claude Code、Codex、Antigravity 或 Cursor 时，Agent 应严格按以下按需加载流程执行（**严禁一次性全量盲读全部源流和参考图**）：

1. **入口分诊与项目锁（[`SKILL.md`](./SKILL.md)）**：先判定 1 个执行模式（`Mode A` 立名造印 / `Mode B` 筑面排印与审片 / `Mode C` 全案立项 / `Mode D` 存量项目体检与不改业务逻辑的原地整容；仅在涉及 iOS / Android / 移动端竖屏原型时按需加载 [`core/mobile-touch.md`](./core/mobile-touch.md)，仅在涉及插画分镜时加载 [`visual/narrative-staging.md`](./visual/narrative-staging.md)，纯桌面/TV 零额外 Token），并严格单选 **1 个源流**（`01`–`07`）。多页/多轮项目首轮定案后自动写入 `.design-lineage/lock.md`（`≤ 40` 行），跨会话接手先读锁文件防漂移。
2. **仅读模式白名单**：
   - `Mode A`：只读 [`identity/naming-logo.md`](./identity/naming-logo.md) + 命中的 1 个 `lineages/<id>/LINEAGE.md`。
   - `Mode B`：只读 [`core/physics.md`](./core/physics.md)、[`core/typography-cjk.md`](./core/typography-cjk.md)、[`core/primitives.css`](./core/primitives.css) + 命中的 1 个 `lineages/<id>/LINEAGE.md`。
3. **精读 2–3 张正交锚点图**：先读 [`core/refs/README.md`](./core/refs/README.md) 与命中源流的 `refs/README.md`，按当前明暗极性**仅抽取 2–3 张图**（1 张历史原作 + 1 张现代转译 + 必要时 1 张排印/数据锚点）校准色阶、比例与张力。
4. **写码前锁定「5 行导演构图宣言」**：从 5 种非模板**空间剧场**（纪念碑巨幕 / 偏心力矩 / 标本陈列阵 / 精密工作台 / 呼吸画卷）择一破局，声明同源历史变奏色盘、免费商用中西文双栈与大标题去粗化、视觉权重守恒以及 1 处高记忆点**全屏唯一戏眼（Signature Move）**。
5. **确定性脚本门禁 + `v1 → v2` 2× 看图自批**：有 Python 3 环境时，先执行 `python scripts/gate-audit.py <目标路径> --lineage <源流ID>`（零依赖静态扫描动效、纯黑死底、雅黑伪粗、假 CDN、UI Emoji、超 5 原语 Logo 与流派红线，非 0 退出码硬阻断交付）；随后调用本机标准路径 Chrome / Edge 无头模式以 `--force-device-scale-factor=2` 渲染 `v1.png`（严禁安装 Playwright/Puppeteer，严禁全盘扫盘），亲自看图过 **Gate A** 与 **Gate B**（眯眼测试、权重倒挂测试、塔夫特擦除测试、**心动测试 Poster Worthiness**），列出 `≥ 3` 处量化瑕疵并修正重截 `v2.png` 复核后交付。

---

## 七大正交源流

每次仅单选 1 条源流。同一源流会根据目标模型、业务语境与明暗极性自然生长出截然不同但同样克制高级的视觉面貌，并内置逐图 CSS/布局无图保底解剖，绝不锁死单一皮肤：

| 源流 ID | 历史血脉与核心法则 | 适配品类与极性倾向 | 规范文档 |
| :--- | :--- | :--- | :--- |
| `01-bauhaus-spatial` | **包豪斯 / 乌尔姆 / 博朗** — 阿尔伯斯纯平明度纵深、非对称力矩、92/3 精密功能色点 | 通用效率工具、桌面/移动原生应用、影音播放器、简洁控制面板（明暗双全，中性理性优先） | [LINEAGE.md](./lineages/01-bauhaus-spatial/LINEAGE.md) |
| `02-wayfinding-clarity` | **奥托·艾舍 / 维涅里 / 塔夫特** — 0.5 秒远距秒懂、`0°/45°/90°` 象形拓扑、极致数据墨水比 | 电视 10-foot UI、投屏待机页、轻量化宏观状态看板、车载中控、配对引导页（暗/高对比优先） | [LINEAGE.md](./lineages/02-wayfinding-clarity/LINEAGE.md) |
| `03-swiss-editorial` | **穆勒-布罗克曼 / 霍夫曼 / 鲁德** — 数学网格、极端字号悬崖（`≥ 3.5:1`）、撤框立轴 | 知识库、API 文档、长文阅读器、常规 B2B 后台、高信任度官网（暖纸白 & 暖炭黑暗房双全） | [LINEAGE.md](./lineages/03-swiss-editorial/LINEAGE.md) |
| `04-organic-ma` | **宋本白口 · 温暖自然「间（Ma）」** — 48–56% 高留白、天头宽于地脚、收中宫人文汉字与大地低饱和色 | 东方人文笔记日记、慢阅读写作、冥想健康、茶器艺文与宋本轻器物应用（暖浅优先） | [LINEAGE.md](./lineages/04-organic-ma/LINEAGE.md) |
| `05-dark-telemetry` | **Tektronix CRT / 阿波罗 DSKY / Linear Insights** — 夜航零眩光暗房、荧光标尺与监控—读数—指令隔离 | 实时可观测监控大盘、金融量化/行情终端、专业音频 DAW、DevOps 与硬件遥测台（深色强制） | [LINEAGE.md](./lineages/05-dark-telemetry/LINEAGE.md) |
| `06-nordic-tactile` | **阿尔瓦·阿尔托曲木 / Kaj Franck 瓷釉 / Things 3 & Ulysses** — 漫射浅灰底槽、柔和曲率与毫米级纸面浮起 | 精致消费级任务/日历/习惯应用、专注写作桌面工具、智能家居与温润日常软件（清透浅色优先） | [LINEAGE.md](./lineages/06-nordic-tactile/LINEAGE.md) |
| `07-structural-brutalism` | **利西茨基构成主义 / 粗野清水混凝土 / 欧洲先锋字体工坊** — `1px` 裸露骨架、`≥ 5:1` 悬崖与冷峻水泥灰 | 先锋品牌与设计工作室官网、独立字体工坊/展览站、极简工业硬件发布页、极客旗舰站（冷灰/黑白优先） | [LINEAGE.md](./lineages/07-structural-brutalism/LINEAGE.md) |

---

## 目录结构与能力边界

```text
design-lineage/
├── SKILL.md                          # 导演分诊台、5 行构图宣言与 2× 双门禁闭环协议
├── core/
│   ├── physics.md                    # 三层弹性光学物理、意图豁免与 5 条反死板张力法则
│   ├── typography-cjk.md             # 六大西文祖师爷字体、免费商用中文配对、W3C CLREQ 与图标光学律
│   ├── mobile-touch.md               # 条件按需模块：iOS (SwiftUI) / Android (Compose) / 移动端 Web 触控物理底盘
│   ├── primitives.css                # <= 100 行确定性 OKLCH、CJK 微排印与同心圆角基元
│   └── refs/                         # 4 张排印与古典版心锚点图
├── identity/
│   └── naming-logo.md                # 第一性原理中英起名法与 16×16px 黑白剪影 SVG 造印门禁
├── scripts/
│   └── gate-audit.py                 # 零依赖 Python 3 静态确定性 Gate A 门禁阻断脚本
├── lineages/
│   ├── 01-bauhaus-spatial/           # LINEAGE.md + 3 张纯血锚点图
│   ├── 02-wayfinding-clarity/        # LINEAGE.md + 3 张正交锚点图
│   ├── 03-swiss-editorial/           # LINEAGE.md + 5 张正交锚点图
│   ├── 04-organic-ma/                # LINEAGE.md + 3 张正交锚点图
│   ├── 05-dark-telemetry/            # LINEAGE.md + 4 张正交锚点图
│   ├── 06-nordic-tactile/            # LINEAGE.md + 4 张正交锚点图
│   └── 07-structural-brutalism/      # LINEAGE.md + 4 张正交锚点图
├── visual/
│   └── narrative-staging.md          # 条件按需模块：叙事插画与分镜调度律（纯 UI 禁读）
├── docs/showcase/                    # 2×2 对照海报、8 张无损原图、BENCHMARK.md 与 4 份可交互 HTML 原件
├── llms.txt                          # 面向 AI 搜索引擎与 Coding Agent 的紧凑结构化索引
└── LICENSE                           # MIT License
```

- **能做什么**：兼容 Claude Code、Codex、Antigravity、Cursor 及任意支持 `SKILL.md` 的 Agent；覆盖 Web、桌面、移动与 10-foot 电视端 UI 设计/重构/审片/起名造印；原生解决中西文混排与 Windows 汉字渲染防糊问题；零运行时依赖。
- **不做什么**：不提供 React/Tailwind 组件库；不强制锁死某套主题皮肤；不在仓库内打包字体二进制文件；不安装 Playwright 或 Puppeteer。

---

## 开源许可与参考图版权声明

- **提示词、模块规范文档与 CSS 基元**：采用 **[MIT License](./LICENSE)** 开源（`Copyright (c) 2026 Jaqennn`）。
- **`refs/` 参考图版权说明**：`core/refs/` 与 `lineages/*/refs/` 目录中收录的历史设计原作、字体样本及第三方软件界面截图**仅作非商业学习研究与视觉比例/色阶校准参考**，其版权与商标权均归原作者、字体机构及对应公司所有。如版权方有任何异议，请提交 GitHub Issue，我们将在核实后立即移除。
