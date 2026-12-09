# 中西文大师排印与 UI 图标光学律（Typography & CJK Engineering）

> 本文件整合六大西文祖师爷字体机制、免费商用中西文神字配对、Bringhurst 音阶与大标题去粗化铁律、W3C CLREQ 汉字微排印工程及 UI 功能图标光学规范。

---

## 一、六大祖师爷字体源头与免费商用中西文配对矩阵

彻底摆脱 Windows 微软雅黑。西文一律采用 **SIL OFL 1.1** 开源字体前置，中文匹配免费商用神字：

| 祖师爷源头 | 核心光学机制 | 免费商用西文（SIL OFL） | 气质匹配中文（授权） | 适配源流 / 场景 |
| :--- | :--- | :--- | :--- | :--- |
| **Frutiger**（戴高乐机场） | 超大开放字腔（`c/e/a/s` 防斜视粘连）、高 x-height | `Source Sans 3` / `Hind` | **`HarmonyOS Sans SC`**（华为免商） / **`思源黑体`**（OFL） | `02` 导视、电视 10-foot、清晰交互 |
| **Univers**（21 数字矩阵） | 跨字重/宽窄统一 x-height 与基线坐标 | **`Inter`**（首选，含 `opsz`） / `Public Sans` | **`MiSans`**（小米免商，10 字重） / **`思源黑体`** | `01` 桌面工具、`03` 精密控制台 |
| **Helvetica**（新怪诞经典） | 水平切口、紧凑字腔、强印刷块面感（小字易混 `c/e/o`） | `Inter` / `Work Sans` | **`思源黑体`** / `HarmonyOS Sans SC` | `03` 强顶带标牌、现代 SaaS 官网 |
| **Futura**（包豪斯几何） | 圆/三角骨架 + `1.5%–3%` 光学越界 + 交汇减细 | **`Jost`** / `Outfit` | **`MiSans`**（现代平直中性骨相） | `01` 极简硬件官网、大字展示 |
| **DIN 1451**（德国导视） | 直线圆弧理性转折、原生等宽数字防误读（`1/4/6/9`） | **`Barlow`** / **`IBM Plex Sans`** | `HarmonyOS Sans SC` + 西文数字强前置 | `02` 仪表盘 KPI、IP 地址、规格标 |
| **Garamond / Bodoni** | 旧体斜轴低对比（阅读）vs 现代 `90°` `6:1–12:1` 对比（展示） | `EB Garamond` / `Bodoni Moda` | **`思源宋体`** / **`朱雀仿宋`** / **`霞鹜文楷`**（均 OFL） | `03` 阅读出版、`04` 温暖人文笔记 |

---

## 二、衬线体与无衬线体场景及 DPI 红线

- **「衬线大标题 + 无衬线正文」黄金混搭**：仅用于知识库、阅读器、个人笔记、文化/消费官网；标题须 ≥ `28px`（TV ≥ `48px`）且 ≥ 正文 `2.2×`，严禁用于高频监控看板与高速导视。
- **细横画衬线（宋体/仿宋/Bodoni）DPI 禁用底线**：
  - **`1x` 常规屏（96 DPI Windows 1080p）**：`< 20px` 严禁常规宋体/仿宋作正文与控件，`< 32px` 严禁 Bodoni 类高对比衬线（防断笔眩光）；楷体（霞鹜文楷笔画匀称）安全下限 `≥ 15px`。
  - **`2x / 3x` 高分屏（Retina）**：长文阅读宋体/仿宋下限 `≥ 15–16px`（配 `line-height: 1.75–1.85`），导航与按钮仍用无衬线。
  - **电视 10-foot 远距屏**：`< 48px` 严禁细横画宋体/仿宋，正文与引导锁死大字腔人文无衬线（HarmonyOS Sans / 思源黑体）。

---

## 三、Modular Scale 音阶与「大标题去粗化」铁律（Bringhurst & 鲁德）

单屏严格收敛至 **4 档字号**，按音程跳跃取值（Jump-Step，切忌堆满中间档）：
- **高密度桌面工具（`1.125` / `1.200`）**：`12 / 14 / 17 / 24 / 36px`；
- **标准文档 / 官网（`1.250` / `1.333`）**：`14 / 16 / 24 / 42 / 64px`；
- **电视 10-foot / 展示页（`1.333` / `1.618`）**：`24 / 32 / 44 / 84–104px`。

**大标题去粗化公式（Bold Restraint）**：笔画绝对宽度随字号线性膨胀，`64px` 配 `700` 粗体会膨胀成臃肿黑砖。在配备原生多字重开源字体（思源/MiSans/HarmonyOS/Inter）时：
- 标题为正文 `1.0×–1.5×`：用 `600/700` 拉开层级；
- 标题为正文 **`2.5×–3.9×`**（如 Web `40–60px`）：**反向降至 `400`（Regular）或 `500`**；
- 标题为正文 **`≥ 4.0×`**（Web `≥ 64px` / TV `≥ 96px`）：**Web 降至 `300/400`，TV 暗底反白降至 `400`**（TV 绝不低于 `300`；若被迫回退 Windows 微软雅黑则严守 `400/700`）。

---

## 四、汉字独家微排印工程规范（W3C CLREQ & 小林章）

### 1. 字面率与行高 / 段距联动表（拒绝全字体一刀切 `1.5`）
| 中文字体类别 | 字面率与中宫特征 | 正文 `line-height` | 段距 | 大标题去粗化 & 防伪粗 |
| :--- | :--- | :---: | :---: | :--- |
| **大字面黑体**（思源黑体 / MiSans / 微软雅黑） | `91%–94%` 宽中宫 | **`1.65 – 1.75`**（表格下限 `1.45`） | `0.85–1.0em` | `≥ 2.5×` 用 `400`；`≥ 4×` 可用 `300` |
| **中字面人文黑体**（苹方 / HarmonyOS Sans） | `88%–91%` 适中中宫、微抬重心 | **`1.55 – 1.65`**（控件 `1.4`） | `0.75–0.9em` | `400`（暗底反白优先 `400` 防断笔） |
| **收中宫古典/人文体**（思源宋体 / 朱雀仿宋 / 霞鹜文楷） | `84%–88%` 紧中宫、大外留白 | **`1.70 – 1.85`** | `1.0–1.2em` | 仿宋/文楷仅单字重 `400`，强锁 `font-synthesis-weight: none` |

### 2. 字符微距、标点挤压与中西文光学配平
- **标点挤压与避头尾禁则**：正文容器统一启用 `line-break: strict; text-spacing-trim: trim-start; font-feature-settings: "chws" 1;`（**严禁全局盲开 `"halt" 1`** 导致句中普通逗号粘连，`"halt" 1` 仅限单行大标题内的紧凑书名号/引号）。
- **三类字距公式**：中文正文严格 `letter-spacing: 0`；**`2–6` 字独立无标点中文短眉标**可微放 **`+0.05em ~ +0.12em`**（`> 8` 字归零）；**西文/数字大标题（`≥ 32px`）**微收 **`-0.02em ~ -0.04em`**；**全大写英文短词/规格标（如 `4K HDR`）**强制拉宽 **`+0.06em ~ +0.12em`**。
- **汉西微隙与光学等大**：启用 `text-autospace: normal`（与人工空格二选一防双倍裂口）；用 `@font-face` 的 `unicode-range` 将西文/数字剥离并施加 **`size-adjust: 104%–106%`**（拉平汉字 `90%` 满框与西文 `70%` 大写高落差）；图文/数字同行一律 `display: flex; align-items: center`。
- **竖排落款红线**：`writing-mode: vertical-rl` 仅限高留白展示页/封面边缘 `≤ 1` 处 `2–8` 字题签，严禁用于交互按钮、导航及含多组 IP/英文的混合行。
- **中文包体工程落地**：固定文案单页用 `pyftsubset` 静态子集化（保留 `chws,halt,tnum,kern`，压至 `15–80KB` `.woff2`）；动态 Web 用 `cn-font-split` + `unicode-range` 按需分片（首屏 `< 250KB`）；桌面/TV 离线打包 6500 常用字（`1.2–2.2MB`）。
- **Web/HTML 预览字体生效校验**：预览使用 `朱雀仿宋`、`霞鹜文楷`、`Noto Serif SC`、`HarmonyOS Sans SC` 等开源字体时，若本机未安装，须通过合法开源 CDN（如 Google Fonts / 中文网字计划 / jsDelivr 分片）加载，并在无头浏览器截图前通过 `document.fonts.ready` 验证目标字体实际生效，禁止静默回退成系统默认字却不知情。

### 3. 开源可移植性、实战排坑与实测可用 Web Font CDN 速查表
- **朱雀仿宋多族名兜底与标点排坑**：所有涉及朱雀仿宋的字栈，须同时声明 `"Zhuque Fangsong"`、`"Zhuque Fangsong (technical preview)"` 与 `"朱雀仿宋（预览测试版）"`，防止不同版本 OpenType 族名差异引发静默回退；预览版若缺右书名号 `》` 挤压表按需微调字距，中文省略号严禁用 6 个英文句点替代全角 `……`。
- **Windows 可变字体 DirectWrite 防塌陷**：Windows Chrome 下加载 `.ttf` 可变字体（如 `Source Sans 3 VF`）须实测渲染字重，若发现静默塌陷至极细 `ExtraLight(200)`，须显式指定 `font-variation-settings` 或切换为带完整 `tnum` 的稳定字体（如 `Inter`）。
- **`@font-face` `unicode-range` 中西标点避坑**：严禁将 `U+2000-206F` 整段划给西文字体，必须避开 `U+2014`（`—`）与 `U+2026`（`…`）并将其归入中文字体范围，防止中文破折号与全角省略号被西文劫持导致基线错位。

| 字体 | 实测 CSS 族名 | 实测可用分片 CSS 入口（HTTP `200` + `.woff2` 均已验证） |
| :--- | :--- | :--- |
| **Noto Sans SC** | `'Noto Sans SC'` | `https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&display=swap` |
| **Noto Serif SC** | `'Noto Serif SC'` | `https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;500;700&display=swap` |
| **Inter** | `'Inter'` | `https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300..700&display=swap` |
| **EB Garamond** | `'EB Garamond'` | `https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400..700;1,400..700&display=swap` |
| **LXGW WenKai** | `"LXGW WenKai"` | `https://fontsapi.zeoseven.com/292/main/result.css`（镜像：`https://cdn.jsdelivr.net/npm/@chinese-fonts/lxgwwenkai@3.0.0/dist/LXGWWenKai-Regular/result.css`） |
| **Zhuque Fangsong** | `"Zhuque Fangsong (technical preview)"` | `https://fontsapi.zeoseven.com/7/main/result.css`（镜像：`https://cdn.jsdelivr.net/npm/@chinese-fonts/zqfs@3.0.0/dist/ZhuqueFangsong-Regular/result.css`） |

- **客户端发版打包规范**：离线桌面/TV 客户端发版时，从官方 GitHub Release 下载字体至目标项目的 `assets/fonts/` 并用 `pyftsubset` 裁剪常用字子集打包，**绝不将字体文件塞进 Skill 仓库本身**。

---

## 五、UI 功能图标光学律（图标即文字）

1. **Keyline 光学等重（`24×24px` 视框）**：正方形图标限宽 **`18×18px`**，圆形/三角形/斜线图标扩至 **`20×20px`**（补偿视觉面积收缩），严禁所有图标撑满 `24px` 导致圆形显得比方形小一圈。
2. **线宽联动与同组风骨统一**：桌面/Web 图标 `stroke-width` 锁死 **`1.5–1.75px`**（TV 10-foot 锁 **`2.0–2.25px`**），全屏严格统一单一开源图标体系（首选 **Lucide / Phosphor / Tabler**）；**同组功能图标严禁混用“实心面性”与“细线空心”风格，笔画视觉重量必须统一**。
3. **文字伴生图标字高配平**：文字伴生图标的视觉高度须与相邻文字字高（cap-height）保持 **`1.0×–1.15×`** 配平（同排以 `display: flex; align-items: center` 对齐），严禁缩成远小于汉字的碎点。
4. **艾舍 & Isotype 几何纪律**：自绘象形图与引导箭头严格约束在 **`0° / 45° / 90°`** 主轴角、等宽圆角端点（`stroke-linecap: round; stroke-linejoin: round`），不加多余内部细节线，确保 `16px` 缩略下依然 0.5 秒可辨。
