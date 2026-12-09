[English](./README.md) | **简体中文** · [SKILL.md](./SKILL.md) · [llms.txt](./llms.txt)

# 源流 Design Lineage

**一套基于设计史一手源流、光学物理、CJK 中西文排印工程与 2× 无头 Chrome 双门禁看图自审的跨模型 UI Skill。** 它不是 CSS 模板库，也不是一刀切的死板禁令表——它把包豪斯、塔夫特、瑞士网格与宋本白口背后的空间与光学规律交给 AI Coding Agent，根治「紫蓝渐变 + 卡片墙 + 胶囊标签」的 AI 模板味，稳定产出器物级界面。

![源流 Design Lineage 2×2 跨模型实测对照海报](./docs/showcase/benchmark-2x2.png)

### 跨模型同题 2×2 实测对照（点击查看 `2880×1800` 无损原图）

向 Gemini（Antigravity）与 GPT（Codex）输入完全相同的金融持仓复盘终端需求（含实时 `EN / 中文` 切换），对比裸跑与加载「源流」后的产出：

| 模型 / Agent | 裸跑基线（Bare Prompt） | 加载源流（+ Design Lineage） |
| :--- | :--- | :--- |
| **Gemini / Antigravity** | **MERIDIAN** — 6 张等大 KPI 卡片 · 霓虹蓝发光 · 40+ 胶囊标签<br>[查看 2880×1800 无损原图 →](./docs/showcase/antigravity-bare-en.png) | **DATUM（衡准）** — 暖炭黑暗房 · 撤框立轴 · 估值分位游标<br>[查看 2880×1800 无损原图 →](./docs/showcase/antigravity-skill-en.png) |
| **GPT / Codex** | **Stratum（层序）** — 典型 AI 紫渐变 · 悬浮白卡片 · 装饰性 3D 网格<br>[查看 2880×1800 无损原图 →](./docs/showcase/codex-bare-en.png) | **Caliper（游标）** — 暖纸白瑞士印刷面 · 矿墨色板 · 超额游标卡尺<br>[查看 2880×1800 无损原图 →](./docs/showcase/codex-skill-en.png) |

> **DATUM（衡准）**的暖炭黑暗房与 **Caliper（游标）**的暖纸白瑞士印刷面，源自**同一套 Skill 与同一条源流**（`03-swiss-editorial`）。源流约束的是光学物理、层级悬崖与排印秩序，而非锁死固定皮肤。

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

1. **入口分诊（[`SKILL.md`](./SKILL.md)）**：先判定 1 个执行模式（`Mode A` 立名造印 / `Mode B` 筑面排印与审片 / `Mode C` 全案立项；仅在涉及插画分镜与故事长图时按需追加 [`visual/narrative-staging.md`](./visual/narrative-staging.md)），并严格单选 **1 个源流**（`01`–`04`）。
2. **仅读模式白名单**：
   - `Mode A`：只读 [`identity/naming-logo.md`](./identity/naming-logo.md) + 命中的 1 个 `lineages/<id>/LINEAGE.md`。
   - `Mode B`：只读 [`core/physics.md`](./core/physics.md)、[`core/typography-cjk.md`](./core/typography-cjk.md)、[`core/primitives.css`](./core/primitives.css) + 命中的 1 个 `lineages/<id>/LINEAGE.md`。
3. **精读 2–3 张正交锚点图**：先读 [`core/refs/README.md`](./core/refs/README.md) 与命中源流的 `refs/README.md`，按当前明暗极性**仅抽取 2–3 张图**（1 张历史原作 + 1 张现代转译 + 必要时 1 张排印/数据锚点）校准色阶、比例与张力。
4. **写码前锁定「5 行导演构图宣言」**：开工前明确唯一主锚点（字号悬崖 `≥ 3:1`）、1–2 项反死板张力技法、免费商用中西文字体配对与大标题去粗化、视觉权重守恒以及 1 处克制的神来之笔（含合法破例声明）。
5. **渲染后强制 `v1 → v2` 2× 双门禁看图自批**：调用本机标准路径 Chrome / Edge 无头模式以 `--force-device-scale-factor=2` 渲染 `v1.png`（严禁安装 Playwright/Puppeteer，严禁全盘扫盘），亲自看图过 **Gate A（工程底盘：APCA `≥ Lc 75`、OKLCH 微色温暗底、汉字防伪粗、图标字高配平、零营销废话与 Emoji）** 与 **Gate B（审美把关：眯眼测试、权重倒挂测试、塔夫特擦除测试）**，列出 `≥ 3` 处量化瑕疵并修正重截 `v2.png` 复核后交付。

---

## 四大源流

每次仅单选 1 条源流。同一源流会根据目标模型、业务语境与明暗极性自然生长出**暖炭黑暗房**或**暖纸白印刷面**等截然不同但同样克制高级的视觉面貌，绝不锁死单一皮肤：

| 源流 ID | 历史血脉与核心法则 | 适配品类与极性倾向 | 规范文档 |
| :--- | :--- | :--- | :--- |
| `01-bauhaus-spatial` | **包豪斯 / 乌尔姆 / 博朗** — 阿尔伯斯纯平明度纵深、非对称力矩、92/3 精密功能色点 | 通用效率工具、桌面/移动原生应用、影音播放器、控制面板（明暗双全） | [LINEAGE.md](./lineages/01-bauhaus-spatial/LINEAGE.md) |
| `02-wayfinding-clarity` | **奥托·艾舍 / 维涅里 / 塔夫特** — 0.5 秒远距秒懂、`0°/45°/90°` 象形拓扑、极致数据墨水比 | 电视 10-foot UI、投屏待机页、监控仪表盘、状态看板、配对引导页（暗/高对比优先） | [LINEAGE.md](./lineages/02-wayfinding-clarity/LINEAGE.md) |
| `03-swiss-editorial` | **穆勒-布罗克曼 / 霍夫曼 / 鲁德** — 数学网格、极端字号悬崖（`≥ 3.5:1`）、撤框立轴 | 金融/B2B 终端控制台、知识库、API 文档、长文阅读器、高信任度官网（暖纸白 & 暖炭黑暗房双全） | [LINEAGE.md](./lineages/03-swiss-editorial/LINEAGE.md) |
| `04-organic-ma` | **宋本白口 · 温暖自然「间（Ma）」** — 48–56% 高留白、天头宽于地脚、收中宫人文汉字与大地低饱和色 | 个人笔记日记、慢阅读写作、冥想健康、生活方式与轻器物应用（暖浅优先） | [LINEAGE.md](./lineages/04-organic-ma/LINEAGE.md) |

---

## 目录结构与能力边界

```text
design-lineage/
├── SKILL.md                          # 导演分诊台、5 行构图宣言与 2× 双门禁闭环协议
├── core/
│   ├── physics.md                    # 三层弹性光学物理、意图豁免与 5 条反死板张力法则
│   ├── typography-cjk.md             # 六大西文祖师爷字体、免费商用中文配对、W3C CLREQ 与图标光学律
│   ├── primitives.css                # <= 80 行确定性 OKLCH、CJK 微排印与同心圆角基元
│   └── refs/                         # 4 张排印与古典版心锚点图
├── identity/
│   └── naming-logo.md                # 第一性原理中英起名法与 16×16px 黑白剪影 SVG 造印门禁
├── lineages/
│   ├── 01-bauhaus-spatial/           # LINEAGE.md + 4 张正交锚点图
│   ├── 02-wayfinding-clarity/        # LINEAGE.md + 3 张正交锚点图
│   ├── 03-swiss-editorial/           # LINEAGE.md + 5 张正交锚点图
│   └── 04-organic-ma/                # LINEAGE.md + 3 张正交锚点图
├── visual/
│   └── narrative-staging.md          # 条件按需模块：叙事插画与分镜调度律（纯 UI 禁读）
├── docs/showcase/                    # 2×2 实测对照海报 + 8 张 2880×1800 中英无损原图
├── llms.txt                          # 面向 AI 搜索引擎与 Coding Agent 的紧凑结构化索引
└── LICENSE                           # MIT License
```

- **能做什么**：兼容 Claude Code、Codex、Antigravity、Cursor 及任意支持 `SKILL.md` 的 Agent；覆盖 Web、桌面、移动与 10-foot 电视端 UI 设计/重构/审片/起名造印；原生解决中西文混排与 Windows 汉字渲染防糊问题；零运行时依赖。
- **不做什么**：不提供 React/Tailwind 组件库；不强制锁死某套主题皮肤；不在仓库内打包字体二进制文件；不安装 Playwright 或 Puppeteer。

---

## 开源许可与参考图版权声明

- **提示词、模块规范文档与 CSS 基元**：采用 **[MIT License](./LICENSE)** 开源（`Copyright (c) 2026 Jaqennn`）。
- **`refs/` 参考图版权说明**：`core/refs/` 与 `lineages/*/refs/` 目录中收录的历史设计原作、字体样本及第三方软件界面截图**仅作非商业学习研究与视觉比例/色阶校准参考**，其版权与商标权均归原作者、字体机构及对应公司所有。如版权方有任何异议，请提交 GitHub Issue，我们将在核实后立即移除。
