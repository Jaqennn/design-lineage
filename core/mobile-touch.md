# 移动端双平台触控物理底盘（Mobile Touch Ergonomics · iOS & Android）

> **核心原则：物理归物理，审美归源流。** 本模块仅在涉及手机端或竖屏移动原型时按需加载，只约束触控人因与系统硬件安全边界；**色板、字骨、圆角、图标线风与视觉骨架一律以命中的 `LINEAGE.md` 为第一优先级**。

---

## 一、通用触控物理与反 Hover 覆盖律

- **反 `:hover` 隐藏律**：严禁将任何必要操作或关键信息藏在 `:hover` 之后；桌面端 Hover 渐进披露须改译为左/右滑动作、长按菜单、显式入口或单击展开。
- **拇指可达与骨架松绑**：高频主操作应落在单手拇指易达的下半屏，多模块切换避免左上角汉堡抽屉（`☰`），长表单优先可拖拽底部 Sheet（禁用桌面式多栏 Footer）；**明确允许单屏工具、手势驱动或硬件风 App 完全省略底部 Tab Bar**。
- **字标流派优先**：**以命中 `LINEAGE.md` 的专属字骨与图标线风为第一优先级**，`SF Pro / PingFang SC / Roboto / 系统图标` 仅作原生轻量工具的零包体可选兜底，严禁用系统默认皮肤磨平 `04`/`05`/`07` 的独特气质。
- **形态与屏角避让**：默认服从所选流派的圆角体系（`07` 零圆角与 `05` 精密小倒角完全合法），仅在控件紧贴圆角屏幕物理边缘时留足安全边距或做曲率避让，避免物理割裂。
- **防竖屏横向溢出**：严禁竖屏意外横向溢出；宽屏多列密集表须折叠为纵向主次条目，单张宽图表局部横滑须露出边缘截断提示。

---

## 二、移动端 Web / 原型物理基线

- **视口与动态高度**：默认验收视口 **`393 × 852`**（`@ 2x / 3x` DPR）；全屏高度锁死 **`100dvh`**（可配降级 `min-height: 100vh; min-height: 100dvh;`），**严禁裸写单条 `100vh`** 导致手机浏览器地址栏伸缩裁切底部控件。
- **安全区与触控防噪**：`<meta name="viewport">` 必配 `viewport-fit=cover`；顶底固定元素消费 `env(safe-area-inset-top)` / `env(safe-area-inset-bottom)`；交互控件配 `touch-action: manipulation` 与 `-webkit-tap-highlight-color: transparent`；滚动 Sheet / 抽屉配 `overscroll-behavior: contain` 阻断穿透滚动。

```css
.app-shell  { min-height: 100vh; min-height: 100dvh; padding-top: env(safe-area-inset-top); }
.bottom-bar { padding-bottom: max(12px, env(safe-area-inset-bottom)); }
.sheet-body { overscroll-behavior: contain; }
button, a   { touch-action: manipulation; -webkit-tap-highlight-color: transparent; }
```

---

## 三、iOS 硬件与系统红线（HIG / SwiftUI）

- **触控热区**：最小触控热区 **`≥ 44 × 44 pt`**，相邻可点控件净间距 **`≥ 8pt`**。
- **硬件安全区**：画布背景满铺，交互与文本严格避让顶部灵动岛/状态栏（约 `59pt`）与底部 Home Indicator（`34pt`），优先使用动态 `.safeAreaInset` 而非写死像素值。
- **系统手势与缩放**：保持原生左边缘右滑返回不冲突；尊重 **Dynamic Type** 字体缩放，全屏最小可读字号 **`≥ 11pt`**，数字开启 `.monospacedDigit()`。
- **按压与触觉克制**：触控按压给瞬时反馈（`≤ 100ms`，如微压 `scale(0.97)` 或微暗）；Haptics 按 `Selection / Impact / Notification` 分级触发，普通滚动与常规点击禁滥震。

---

## 四、Android 硬件与系统红线（Material 3 / Jetpack Compose）

- **触控热区**：最小触控热区 **`≥ 48 × 48 dp`**，相邻可点控件净间距 **`≥ 8dp`**。
- **Edge-to-Edge 动态安全区**：严格遵循 Android 15+ 强制 Edge-to-Edge，严禁写死固定顶底像素/dp，必须动态消费 `WindowInsets`（`statusBarsPadding()`、`navigationBarsPadding()`、`imePadding()`），同时兼容手势小白条与底部三键导航。
- **双边缘预测性返回（Predictive Back）**：安卓左右双侧屏边向内滑均触发系统返回；严禁把不可替代的核心横滑交互贴死左右屏边（须留 `≥ 24dp` 避让或提供显式点击替代）；顶栏返回图标使用标准 `←`。
- **反 Material You 审美污染铁律**：仅借用 Material 3 的无障碍、手势仲裁与组件工程骨架，**严禁默认淡紫/糖果色 Dynamic Color（如 `#6750A4` / `#D0BCFF`）、肥厚大圆角药丸与高饱和水波纹覆盖所选 `LINEAGE.md` 的色板与几何性格**；按压水波纹/状态层压制在同色系 **`8%–12%`**（`≤ 120ms`）。
- **无障碍缩放与触觉**：字号强制用 **`sp`** 响应系统缩放（禁写死 `dp`），可读下限 **`≥ 11sp`**，数字开启 `fontFeatureSettings = "tnum"`；触觉按 `HapticFeedbackConstants` 分级克制触发。

```kotlin
// Compose Edge-to-Edge 与反 Material You 污染基元（禁止 dynamicColor / dp 字号）
val lineageRipple = RippleConfiguration(color = lineageInk, rippleAlpha = RippleAlpha(0.10f, 0.10f, 0.08f, 0.12f))
Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().imePadding()
```

---

## 五、跨端统一开发（Flutter / React Native / Tauri Mobile）安全底线

| 维度 | 统一物理底线 | 平台分流红线 |
| :--- | :--- | :--- |
| 热区与安全区 | 触控热区统一 **`48dp / 48px`** 保底，间距 `≥ 8`；运行时动态读取安全区 Inset | 严禁硬编码 `59pt` / `34pt` / `48dp` 静态魔数 |
| 手势与软键盘 | 禁用 `:hover` 隐藏核心操作；输入区接入键盘顶起（`imePadding` / `KeyboardAvoidingView`） | iOS 守左缘右滑返回；Android 守双缘预测性返回与标准 `←` |
| 缩放与数字 | 尊重系统字体缩放、可读下限 `≥ 11pt/sp`、数字强制 `tabular-nums` | 审美完全服从命中源流，禁双端互抄对方默认系统皮肤 |
