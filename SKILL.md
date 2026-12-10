---
name: design-lineage
description: >-
  Design-history UI & frontend skill (源流) to kill AI purple slop and generic
  card dashboards. Translates 7 orthogonal design-history lineages (Bauhaus /
  Wayfinding / Swiss Grid / Eastern Ma / Dark Telemetry / Nordic Tactile /
  Structural Brutalism) into OKLCH optical physics, CJK typography physics,
  software naming & minimalist SVG logos, and 2x headless Chrome visual
  self-audit (v1→v2).
  适用于桌面/Web/移动/TV 界面设计重构、视觉审片、软件起名与 SVG 印记设计。
---

# Design Lineage · 源流 v3.1（导演分诊台与双门禁闭环协议）

> 本 Skill 直溯设计史一手源头，采用「**1 导演内核 + 2 确定性基元 + 独立立名造印 + 7 正交源流**」架构，杜绝全量盲读与极简死板。

## 一、七源流正交路由表（严格单选 1 个源流，禁止混读）

| 源流 ID | 历史血脉与核心气质 | 适配品类与极性边界（严格互斥） | 源流规范 |
| :--- | :--- | :--- | :--- |
| `01-bauhaus-spatial` | **包豪斯/乌尔姆 · 空间克制**（默认主力） | 通用效率工具、跨端实用桌面/移动原生应用、影音播放器、简洁控制面板（明暗双全，理性中性优先） | [LINEAGE.md](./lineages/01-bauhaus-spatial/LINEAGE.md) |
| `02-wayfinding-clarity` | **公共导视 · 信息零噪**（0.5s 秒懂） | 电视 10-foot UI、投屏待机页、轻量化宏观状态看板、车载中控、配对引导与系统设置（远距/高对比优先；非高密度实时监控台） | [LINEAGE.md](./lineages/02-wayfinding-clarity/LINEAGE.md) |
| `03-swiss-editorial` | **瑞士网格 · 出版物秩序**（明暗双全） | 知识库/文档协作、长文阅读器、API 文档、常规 B2B 后台、高信任度企业官网（强秩序文本与专业表格） | [LINEAGE.md](./lineages/03-swiss-editorial/LINEAGE.md) |
| `04-organic-ma` | **宋本白口 · 温暖自然「间」**（暖浅优先） | 东方人文笔记日记、慢阅读/文学写作、冥想健康、茶器艺文与宋本留白轻工具（文楷/仿宋暖米纸面） | [LINEAGE.md](./lineages/04-organic-ma/LINEAGE.md) |
| `05-dark-telemetry` | **暗黑精密仪表 · 驾驶舱光学**（深色强制） | 实时可观测监控大盘、金融量化/行情终端、专业音频 DAW/硬件上位机、DevOps 与航天遥测控制台（高密度暗底实时数据流） | [LINEAGE.md](./lineages/05-dark-telemetry/LINEAGE.md) |
| `06-nordic-tactile` | **北欧人文 · 温润日常器物**（清透浅色优先） | 精致消费级任务/日历/习惯应用、专注写作桌面工具、智能家居与温润日常器物软件（北欧人文无衬线 + 柔和曲率轻浮纸卡） | [LINEAGE.md](./lineages/06-nordic-tactile/LINEAGE.md) |
| `07-structural-brutalism` | **构成主义与粗野 · 先锋结构张力**（冷灰/黑白优先） | 先锋品牌与设计工作室官网、独立字体工坊/展览站、极简工业硬件发布页、极客旗舰实验落地页（1px 裸露结构线 + 极端字号悬崖，严拒网红粗黑边卡通风） | [LINEAGE.md](./lineages/07-structural-brutalism/LINEAGE.md) |

**边界裁判红线（Tie-Breakers）**：
- **`01 vs 06`**：工业理性/冷峻克制/通用跨端效率与影音 → `01`；日常消费亲和/大圆角轻浮纸卡/生活专注器物 → `06`（虽均涉精工效率软件，但 `01` 取中性结构克制，`06` 取温润柔和触感）。
- **`02 vs 05`**：远距 0.5s 扫读/10-foot TV/宏观状态看板 → `02`；近距桌面长时间暗房盯盘/高密度实时遥测流 → `05`。
- **`03 vs 07`**：权威长文/知识库/严肃文档与可信官网 → `03`；极端 `≥ 5:1` 字号悬崖/零圆角 `1px` 裸露骨架/先锋实验发布页 → `07`。

## 二、四模式按需加载分诊台与项目锁协议（严禁跨模式污染上下文）

动手前先判定任务模式，**仅读取对应白名单文件**：

- **Mode A · 立名造印（仅软件命名 / SVG Logo / 品牌印记）**
  - **必读**：[identity/naming-logo.md](./identity/naming-logo.md) + 命中的 1 个 `lineages/<id>/LINEAGE.md`。
  - **禁读**：不读 `core/primitives.css`、不读排版与布局长文、不读界面截图。
- **Mode B · 筑面排印（UI 设计 / 重构 / 审片 / 界面文案 / UI 功能图标）**
  - **必读**：[core/physics.md](./core/physics.md)、[core/typography-cjk.md](./core/typography-cjk.md)、[core/primitives.css](./core/primitives.css)、命中的 1 个 `lineages/<id>/LINEAGE.md`。
  - **按需精读锚点图（2–3 张上限，严禁全量盲读）**：先读 [core/refs/README.md](./core/refs/README.md) 与命中源流的 `refs/README.md`，**按当前明暗极性与场景仅精选 2–3 张图**（通常 1 张历史原作 + 1 张现代转译 + 必要时 1 张排印锚点）提取色阶、比例与张力。
- **Mode C · 全案立项（从命名造印到首屏 UI 一体化）**
  - 先锁定唯一源流执行 **Mode A** 定名造印，再保持同一源流切入 **Mode B**，确保名、印、字、面血脉一致。
- **Mode D · 存量项目体检与整容（已有丑陋 / AI 味前端代码原地翻新）**
  - **先体检**：优先执行 `python scripts/gate-audit.py <目标路径>` 扫出动效、纯黑、伪粗体、假 CDN、Emoji 与 SVG 硬伤；
  - **锁源流**：按路由表锁定 1 条目标源流并读取 Mode B 白名单（若项目已有 `.design-lineage/lock.md` 则优先遵从）；
  - **仅换骨相**：仅重构设计骨相（OKLCH Token、字阶与双栈字体、容器高程、图标减法与动效阻尼），**严禁破坏原有状态流与业务逻辑**。
- **条件按需 · 移动端双平台触控物理底盘（仅当任务涉及 iOS / Android / 跨端手机 App 或移动端竖屏原型设计、开发、审片时加载）**：追加必读 [core/mobile-touch.md](./core/mobile-touch.md)；**纯桌面软件、宽屏 Web 与 TV 端任务严禁加载**（零额外 Token 开销）。
- **条件按需 · 视觉叙事与插画调度（仅当任务涉及生成/导演插画、连环典故、绘本、海报主视觉或故事长图时加载）**：追加必读 [visual/narrative-staging.md](./visual/narrative-staging.md)；**纯软件 / Web UI 任务严禁加载**（零额外 Token 开销）。

### 跨会话项目锁文件协议（`.design-lineage/lock.md`，≤ 40 行）
- **首轮定案落锁**：在真实多页或多轮项目仓库开工时，首轮定案后自动在项目根目录写入 `.design-lineage/lock.md`（严控 `≤ 40` 行，锁死已选源流、品牌名印、OKLCH 色板、字骨双栈、网格公式与唯一合法破例）。
- **跨会话防漂移**：后续任何会话或跨模型接手修改前，必须先读 `.design-lineage/lock.md` 并严格沿用，防止跨轮次风格漂移。
- **覆写红线**：仅当用户明确要求更换源流或推翻重构时，才允许覆写此锁文件。

## 三、Mode B 写码前强制「5 行导演构图宣言（Art Direction Brief）」

在编写任何 HTML/CSS/组件代码之前，必须在思考或开工简报中锁定以下 5 行（缺一不可）：
1. **唯一视觉主锚点**：全屏第一眼（0.5s）锁死的压倒性主角是什么（字号悬崖 `≥ 3:1` 或核心图形实体）。
2. **破死板大师技法**：本次调用哪 1–2 项张力法则（微色温暗底 / 撤框立轴 / `62:38` 非对称力矩 / 图形拓扑替代 `01/02/03` 清单）。
3. **中西文字体与去粗化**：西文 + 中文免费商用配对（见 `typography-cjk.md`）及主标题字重（`≥ 2.5×` 正文时去粗化 `300/400`）。
4. **视觉权重守恒**：明确谁是全屏最亮/最醒目块，严防「设置/取消」等次要控件凭反白高亮反客为主。
5. **1 处神来之笔与豁免申请**：本页唯一克制的记忆点（Signature Gesture）；若需启用 `physics.md` 第二层的合法破例（每屏 ≤ 1 处），在此声明空间/情绪意图。

## 四、渲染后强制「双门禁看图自批（v1 → v2）」

完成 v1 后严禁直接交付。有本地浏览器/无头截图能力时，按目标视口渲染 `v1.png` 并**亲自读图**过双门禁（纯无 GUI 离线环境则执行同等逐条源码级审计）：
- **无头浏览器防卡死纪律**：截图核验优先直接探测标准安装路径下的本机 Chrome 或 Edge（如 Windows 下 `Program Files` 标准路径）并默认开启 `2x` 高清缩放（`--force-device-scale-factor=2`，防止 `1x` 灰度抗锯齿导致小字与 `1px` 纸棱发朦），**严禁全盘递归扫描 `C:\` 查找浏览器，也严禁私自安装 Playwright / Puppeteer**，防止命令行挂死超时。

### Gate A · 工程底盘合规（硬性一票否决）
- [ ] **静态确定性门禁（优先阻断）**：有 Python 3 环境时，交付前必须执行 `python scripts/gate-audit.py <目标路径> --lineage <源流ID>`（移动端追加 `--platform mobile|ios|android`），返回非 `0`（`FAIL`）严禁交付，须修至 `PASS`（`exit 0`）。
- [ ] **对比与色温**：WCAG 达标且暗色复核 APCA ≥ `Lc 75`；暗底带微色温（非 `#000000` 死黑）、字非纯白 `#FFFFFF`。
- [ ] **汉字渲染防糊**：跨端无微软雅黑 `500/600` 伪粗体、无 `font-synthesis` 暴力加粗；混排微隙无双倍裂口；端侧安全边距与最小字号（TV ≥ `24px`）达标。
- [ ] **图标风格与字高配平**：无必要不滥配图标；同组功能图标严禁混用“实心面性”与“细线空心”风格（笔画视觉重量必须统一，仅当前选中/激活态允许线转面作状态切换）；文字伴生图标视觉高度须与相邻文字字高（cap-height）保持 `1.0×–1.15×` 配平，严禁缩成远小于汉字的碎点。
- [ ] **动效零拖沓**：常规交互 `≤ 200ms`（硬上限 `250ms`），复用 `--dl-ease` 且严禁 `transition: all`、首屏瀑布流飘入与卡片大幅悬停上浮，已兜底 `prefers-reduced-motion`。
- [ ] **全视口自适应防死底**：未通过写死根容器固定宽高（如 `1440px`/`900px`）迎合截屏尺寸，桌面端全视口（含 2K/4K 大屏）延展自然无底部死黑或大片空底。
- [ ] **零营销废话**：无口号/客服腔/原生 Emoji 图标，文案具备克制器物感。

### Gate B · 毒舌审美把关（发现任一不通过即强制改出 v2 并重截复核）
- [ ] **① 眯眼测试（Squint Test）**：眯眼看缩略图，是否存在唯一清晰视觉中心与呼吸空域？若散成均匀灰盒/体检报告清单，**不通过**。
- [ ] **② 权重倒挂测试（Hierarchy Inversion）**：全屏最亮刺眼的色块是否落在了「设置/取消/返回」等次要入口上？若次要按钮抢走主标题/主内容焦点，**不通过**。
- [ ] **③ 塔夫特擦除测试（Tufte Erase Test）**：删掉一半灰底卡片框或横向分割线后，仅靠左对齐轴线和留白是否仍能分清分组？若能，说明存在冗余盒框噪声，**立刻擦除**；桌面软件界面须校验“静态 PDF 感 vs 器物触感”——确认主纸面、底槽与当前选中/核心入口具备毫米级高程与可按压暗示，严禁把立体层次擦除成二维贴纸。

> v1 须明确列出 **≥ 3 处具体瑕疵（位置 + 量化偏差）**，修正输出 `v2.png` 并再次看图复核无新增破损后方可交付。

## 五、交付汇报格式（4 行硬结构）
1. **路由与模式**：执行模式（A/B/C/D）、命中源流、明暗极性与精选的 2–3 张锚点图（多页项目同步标注是否读写 `.design-lineage/lock.md`）。
2. **构图宣言摘要**：唯一主锚点、字体配对与本页 1 处神来之笔（及豁免项）。
3. **双门禁自批与修正**：审计方式（看图/源码）及 v1→v2 修复的 ≥ 3 处具体瑕疵。
4. **工程受限说明**：如无原生多字重字体回退、离线降级等客观边界（无则写「无妥协」）。
