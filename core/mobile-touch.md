# 移动端双平台触控物理底盘（Mobile Touch Ergonomics · iOS & Android）

> **条件按需模块**：仅在 iOS / SwiftUI、Android / Jetpack Compose、跨端手机 App 或移动端竖屏 Web 原型任务加载；与命中的 `LINEAGE.md` 叠加生效——**本文件锁死触控物理与平台骨架，源流文件锁死色板、字骨与几何性格**。

---

## 一、双端通用触控物理与反 Hover 覆盖律

### 1. 反 Hover 覆写与拇指热区纪律
- **反 Hover 覆写**：严禁将任何必要操作、编辑入口或关键信息藏在 `:hover` 之后。
- **渐进披露转译**：桌面流派（如 `01` / `03`）中的 Hover 显隐，在移动端必须改译为左/右滑动作、长按上下文菜单、显式 `•••` 按钮或单击展开单卡。
- **拇指舒适区下沉**：单手握持下屏幕中下 `45%` 为高频操作区，主导航、主行动按钮与核心确认动作必须下沉至底部导航栏、底部悬浮胶囊或半屏 Sheet。
- **左上角禁区**：屏幕左上角仅承载返回或次级状态，严禁塞入核心高频 CTA。

### 2. 反「网页套壳病」4 条硬禁区
1. **禁用左上角汉堡抽屉（`☰`）替代底部平级导航**：核心 `3–5` 个一级入口必须常驻底栏一键直达，禁止藏入侧滑抽屉。
2. **禁用桌面风居中暗幕 Modal 承载常规表单/筛选**：一律改用可下拉关闭的底部 Sheet（顶缘带 `36×4px` 拖拽柄），仅极端不可逆破坏性确认允许系统居中 Alert。
3. **禁用桌面网站式多栏 Footer**：手机 App 严禁堆砌站内链接、版权宣言与社交图标页脚。
4. **严禁竖屏意外横向溢出**：宽屏多列密集表须折叠为结构化纵向条目（主行左主角 + 右对齐 `tabular-nums` 核心值，次行收容辅助字段）；单张复杂图表局部横滑须露出右缘截断暗示。

### 3. 移动端 Web / 原型默认验收基线
- **基准视口与动态高度**：验收基准 **`393 × 852`**（`@ 2x / 3x` DPR）；全屏高度锁死 **`100dvh`**，**严禁裸写单条 `100vh`** 导致手机浏览器地址栏伸缩裁切底部按钮。
- **安全区与触控去噪**：`<meta name="viewport">` 必配 `viewport-fit=cover`；顶底固定栏必须消费 `env(safe-area-inset-top)` 与 `env(safe-area-inset-bottom)`；全站交互件配 `touch-action: manipulation` 与 `-webkit-tap-highlight-color: transparent`；Sheet / 抽屉配 `overscroll-behavior: contain` 阻断穿透滚动：
```css
.app-shell   { min-height: 100vh; min-height: 100dvh; padding-top: env(safe-area-inset-top); }
.bottom-bar  { padding-bottom: max(12px, env(safe-area-inset-bottom)); }
.sheet-body  { overscroll-behavior: contain; -webkit-overflow-scrolling: touch; }
button, a    { touch-action: manipulation; -webkit-tap-highlight-color: transparent; }
```

---

## 二、iOS 原生专规（HIG / SwiftUI）

### 1. 热区、安全区与物理同心圆角
- **最小热区**：触控目标 **`≥ 44 × 44 pt`**，相邻控件净间距 **`≥ 8pt`**，水平内容边距常规 `16pt`（宽裕卡片流 `20pt`）。
- **安全区避让**：画布底色/底图全屏满铺，一切交互控件与正文严格避让灵动岛/状态栏（约 **`59pt`**）与底部 Home Indicator（**`34pt`**），优先使用 SwiftUI `.safeAreaInset`。
- **屏幕物理同心圆角**：贴近屏幕大圆角（`~55pt`）的悬浮底栏、底部 Sheet 与全宽主按钮，采用连续超椭圆 **`RoundedRectangle(cornerRadius: R, style: .continuous)`** 并按 `R_inner = R_screen - Margin` 同心收口，消除标准圆角拐点突兀感。

### 2. 字标、导航骨架与触觉微反馈
- **字体与符号**：原生首选 `SF Pro` + `PingFang SC` + `SF Symbols`（笔画重量随命中源流同频），所有数值与时刻开启 `.monospacedDigit()`。
- **Dynamic Type 字阶**：全面响应系统字体缩放——标准 Body **`17pt`**、Large Title **`34pt`**（上滑平滑折叠为 `17pt` 居中顶栏）、全屏最小可读字号 **`≥ 11pt`**。
- **原生骨架**：一级导航用底部半透 Tab Bar（`3–5` 项）；层级推进用 `NavigationStack` 并保持原生**左边缘右滑返回**；轻任务/筛选用 `.sheet` + `.presentationDetents([.medium, .large])`。
- **按压与 Haptics**：触控按压给瞬时微压反馈（`scale(0.97)` + 微暗，**`≤ 100ms`**，严禁 Q 弹慢晃）；触觉按 **`Selection`（刻度/切换） / `Impact`（确认） / `Notification`（完成/告警）** 严格分级，普通滚动与常规点击禁滥震。

```swift
// SwiftUI 触控底盘基元：连续曲率同心收口 + 动态安全区 + 半屏 Sheet
RoundedRectangle(cornerRadius: 16, style: .continuous)
  .frame(minWidth: 44, minHeight: 44)
  .sheet(isPresented: $show) { SheetContent().presentationDetents([.medium, .large]) }
```

---

## 三、Android 原生专规（Material 3 / Jetpack Compose）

### 1. 热区与 Edge-to-Edge 动态安全区
- **最小热区**：触控目标 **`≥ 48 × 48 dp`**（覆盖单手偏心误触），相邻控件净间距 **`≥ 8dp`**。
- **Android 15+ 强制 Edge-to-Edge**：内容背景须延伸至状态栏与导航栏后方透明铺满，**严禁写死固定顶底像素/dp 值**。
- **动态消费 `WindowInsets`**：所有顶栏、底栏、列表尾项与底部输入区必须动态接入 `statusBarsPadding()`、`navigationBarsPadding()`、`imePadding()`，同时无缝兼容手势小白条与底部三大金刚键。

### 2. 双边缘预测性返回（Predictive Back）
- **边缘避让**：安卓全面屏手势下**左右双侧屏幕边缘向内滑均触发系统返回**；严禁把不可替代的核心横滑交互（如滑块起点、贴边删除）贴死左右屏边，须预留 `≥ 24dp` 安全避让或提供显式点击入口。
- **返回图标规范**：顶栏返回按钮严格采用标准左箭头 **`←`**（`Icons.AutoMirrored.Rounded/Sharp.ArrowBack`），严禁套用 iOS 尖角 `<`。

### 3. 反 Material You 审美污染铁律（核心）
- **只借工程骨架，严禁外包审美**：仅复用 Material 3 的无障碍、手势仲裁与组件状态机；**严禁放任默认淡紫/糖果色 Dynamic Color（如 `#6750A4` / `#D0BCFF`）、肥厚大圆角药丸和高饱和扩散水波纹覆盖所选 `LINEAGE.md` 的 OKLCH 色板与几何性格**。
- **低噪状态层与屏角兼容**：按压水波纹/状态层压制为同色系 **`8%–12%`** 低不透明度瞬时反馈（`≤ 120ms`）；因安卓机型物理屏角从直角到大圆角跨度极大，贴边容器保持稳妥 **`16dp`** 边距并严格服从命中源流圆角体系。

### 4. 字标、导航骨架与触觉微反馈
- **字号单位与字体**：正文与标签强制用 **`sp`** 响应系统缩放（Body **`14–16sp`**，可读下限 **`≥ 11sp`**，数字开启 `fontFeatureSettings = "tnum"`），**严禁写死 `dp` 字号**；原生首选 `Roboto` + 系统中文无衬线（`Noto Sans CJK` / 端侧内置字库）+ 与流派骨相一致的 `Material Symbols`。
- **原生骨架与触觉**：一级导航用底部 `NavigationBar`（`3–5` 项，收紧激活药丸厚度与色度）+ 必要时单枚克制 FAB + `ModalBottomSheet`；触觉按 `HapticFeedbackConstants`（`CLOCK_TICK` / `CONTEXT_CLICK` / `CONFIRM` / `REJECT`）克制分级触发。

```kotlin
// Compose Edge-to-Edge 与反 Material You 污染基元（禁止 dynamicColor / dp 字号）
val lineageRipple = RippleConfiguration(color = lineageInk, rippleAlpha = RippleAlpha(0.10f, 0.10f, 0.08f, 0.12f))
Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().imePadding()
Text("标题", fontSize = 16.sp, style = TextStyle(fontFeatureSettings = "tnum"))
```

---

## 四、跨端统一开发（Flutter / React Native / Tauri Mobile）折中准则

| 维度 | 跨端统一安全底线 | 按 OS 分流红线（严禁跨端串味） |
| :--- | :--- | :--- |
| 热区与安全区 | 最小热区统一 **`48dp / 48px`**；运行时动态读取安全区 Inset（`SafeArea` / `useSafeAreaInsets` / `env()`） | 严禁写死 `59pt` / `34pt` / `48dp` 静态魔数 |
| 导航与返回 | 底部 `3–5` 项平级导航 + 可拖拽底部 Sheet + 键盘顶起（`imePadding` / `KeyboardAvoidingView`） | 禁在安卓硬仿 iOS 顶栏居中大标题与 `<`；禁在 iOS 硬套安卓扩散水波纹与右下 FAB |
| 手势与反馈 | 按压响应 `≤ 100ms`；响应系统字号缩放与 `tabular-nums` | iOS 守左缘右滑返回 + `scale(0.97)`；Android 守双缘预测性返回 + `8%–12%` 状态层 |
| 图标体系 | Web/跨端统一单一开源图标集（`Lucide` / `Phosphor`），线帽随流派同频 | 纯原生端分别落回 `SF Symbols`（iOS）与 `Material Symbols`（Android） |

---

## 五、7 源流向移动端竖屏的轻量映射速查

| 源流 | 移动端竖屏核心落点（色板与字骨仍以对应 `LINEAGE.md` 为准） |
| :--- | :--- |
| `01` 包豪斯 / `06` 北欧 | 底部 `3–5` 项导航 + 无框左齐列表；`01` 守中性浅灰/微冷暗底理性分隔，`06` 以漫射浅灰底槽托起 `14–16pt` 轻浮白卡与半透底部 Sheet |
| `02` 导视 / `05` 遥测 | `02` 压为单屏 1 核心大数 + 简明拓扑状态条；`05` 降维为顶置主波形 + 纵向 `tabular-nums` 指标流（`4–6px` 微圆角，零大圆角浮卡） |
| `03` 瑞士 / `04` 宋本 | 单栏限宽阅读（边距 `16–20px`、每行 `18–24` 汉字）；`03` 用 `1px` 横流线压轴，`04` 保留宽裕顶部留白与暖米纸手账节奏 |
| `07` 构成与粗野 | 竖屏零阴影零毛玻璃，凭 `1px` 裸露横线、巨幅短标与单点朱红锚定视窗，**严禁在窄屏塞入 `≥ 3px` 粗黑框或偏移黑影** |
