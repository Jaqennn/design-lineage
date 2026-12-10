#!/usr/bin/env python3
"""Deterministic static Gate-A audit script for Design Lineage / Skill v3.1.

Zero external dependencies (Python 3 stdlib only, Windows UTF-8 safe).
Usage:
    python scripts/gate-audit.py <target_file_or_dir> [--lineage <lineage-id>] [--platform mobile|ios|android]
Exit codes:
    0 = PASS (no hard gate violations found)
    1 = FAIL (one or more hard gate violations found)
    2 = CLI / path error
"""

import argparse
import os
import re
import sys
from pathlib import Path

VALID_LINEAGES = (
    "01-bauhaus-spatial",
    "02-wayfinding-clarity",
    "03-swiss-editorial",
    "04-organic-ma",
    "05-dark-telemetry",
    "06-nordic-tactile",
    "07-structural-brutalism",
)
VALID_PLATFORMS = ("mobile", "ios", "android")
SCAN_EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte"}
HTML_EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"}
ANDROID_EXTS = {".kt", ".xml"}
IGNORE_DIRS = {".git", "node_modules", "dist", "build", ".next", "__pycache__", ".venv"}

# Compiled rule patterns
RE_TRANS_ALL = re.compile(r"\btransition(?:-property)?\s*:\s*[^;\n}]*\ball\b", re.I)
RE_TRANS_DECL = re.compile(r"\btransition(?:-duration)?\s*:\s*([^;\n}]+)", re.I)
RE_TIME_TOKEN = re.compile(r"(?<![\w.-])(\d+(?:\.\d+)?)(ms|s)\b", re.I)
RE_DEAD_BLACK = re.compile(
    r"\bbackground(?:-color)?\s*:\s*[^;\n}]*?"
    r"(?:#000000\b|#000(?![0-9a-fA-F])|rgb\(\s*0\s*,\s*0\s*,\s*0\s*\)|rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*1(?:\.0+)?\s*\))",
    re.I,
)
RE_YAHEI = re.compile(r"Microsoft\s+YaHei|微软雅黑", re.I)
RE_NATIVE_CJK = re.compile(
    r"Noto\s+Sans\s+SC|Noto\s+Serif\s+SC|HarmonyOS\s+Sans|MiSans|PingFang\s+SC|Source\s+Han", re.I
)
RE_FW_FAUX = re.compile(r"\bfont-weight\s*:\s*(500|600)\b", re.I)
RE_GFONT_LINE = re.compile(r"fonts\.googleapis\.com[^\s\"'<>)]*", re.I)
RE_FAKE_GFONT = re.compile(
    r"(HarmonyOS|MiSans|Zhuque|LXGW[\s+]+WenKai(?![\s+]*(?:Mono[\s+]+)?TC\b))",
    re.I,
)
RE_UI_TAG = re.compile(
    r"<(button|nav|a|h[1-6]|li|span|label|summary|th|title)\b[^>]*>(.*?)</\1>", re.I | re.S
)
RE_EMOJI = re.compile(
    r"[\U0001F300-\U0001FAFF\u2600-\u2605\u2611\u2614\u2615\u267B\u267F"
    r"\u2699\u26A0\u26A1\u26D4\u26F5\u2705\u2708-\u270D\u2728\u2733\u2734"
    r"\u2744\u2747\u274C\u2753-\u2755\u2757\u2764\u27A1\u27B0\u27BF\u2B50]"
)
RE_SVG_BLOCK = re.compile(r"<svg\b([^>]*)>(.*?)</svg>", re.I | re.S)
RE_LOGO_ATTR = re.compile(r"\b(?:id|class|className)\s*=\s*[\"'][^\"']*(?:logo|mark)[^\"']*[\"']", re.I)
RE_SVG_PRIM = re.compile(r"<(path|rect|circle|polygon|line|polyline|ellipse)\b", re.I)
RE_BORDER_RADIUS = re.compile(r"\bborder-radius\s*:\s*([^;\n}]+)", re.I)
RE_LEN_TOKEN = re.compile(r"(\d+(?:\.\d+)?)(px|rem)\b", re.I)
RE_BACKDROP = re.compile(r"\b(?:-webkit-)?backdrop-filter\s*:\s*(?!none\b)[^;\n}]+", re.I)
RE_CARTOON_SHADOW = re.compile(
    r"\bbox-shadow\s*:\s*[^;\n}]*?"
    r"(?:[1-9]\d*(?:px)?\s+\d+(?:px)?|\d+(?:px)?\s+[1-9]\d*(?:px)?)"
    r"\s+0(?:px)?(?:\s+0(?:px)?)?\s+"
    r"(?:#000000\b|#000(?![0-9a-fA-F])|black\b|rgb\(\s*0\s*,\s*0\s*,\s*0\s*\))",
    re.I,
)
# Mobile / platform patterns
RE_100VH = re.compile(r"\b100vh\b", re.I)
RE_100DVH = re.compile(r"\b100dvh\b", re.I)
RE_VIEWPORT_FIT = re.compile(r"viewport-fit\s*=\s*cover", re.I)
RE_HOVER_BLOCK = re.compile(r"([^{}\n]*:hover[^{}]*)\{([^{}]*)\}", re.I | re.S)
RE_VISIBILITY_PROP = re.compile(r"\b(?:opacity|display|visibility)\s*:", re.I)
RE_ANDROID_DP_FONT = re.compile(r"\bfontSize\s*=\s*\d+(?:\.\d+)?\.dp\b|android:textSize\s*=\s*\"\d+(?:\.\d+)?dp\"", re.I)
RE_ANDROID_COMPOSE_UI = re.compile(r"@Composable\b")
RE_ANDROID_LAYOUT = re.compile(r"\b(?:Scaffold|Column|Box|LazyColumn|Surface|Row)\s*\(")
RE_ANDROID_INSETS = re.compile(
    r"\b(?:WindowInsets|statusBarsPadding|navigationBarsPadding|imePadding|safeDrawingPadding|systemBarsPadding|contentWindowInsets)\b"
)
RE_ANDROID_M3_PURPLE = re.compile(
    r"\b(?:Purple80|Purple40|PurpleGrey80|dynamicLightColorScheme|dynamicDarkColorScheme)\b"
    r"|0xFF(?:6750A4|6650A4|D0BCFF)\b|(?:#6750A4|#6650A4|#D0BCFF)\b",
    re.I,
)


def line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def strip_comments(text: str) -> str:
    """Replace CSS/HTML comments with same-line-count spaces to preserve exact line numbers."""
    def _blank(match: re.Match) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))
    text = re.sub(r"/\*.*?\*/", _blank, text, flags=re.S)
    text = re.sub(r"<!--.*?-->", _blank, text, flags=re.S)
    return text


def has_primary_yahei(text: str) -> bool:
    for m in re.finditer(r"\bfont-family\s*:\s*([^;\n}]+)", text, re.I):
        val = m.group(1)
        ym = RE_YAHEI.search(val)
        if ym:
            nm = RE_NATIVE_CJK.search(val)
            if not nm or ym.start() < nm.start():
                return True
    return False


def audit_file(path: Path, lineage: str | None, platform: str | None) -> list[tuple[str, int, str, str]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    cleaned = strip_comments(raw)
    lines = cleaned.splitlines()
    ext = path.suffix.lower()
    rel = str(path)
    issues: list[tuple[str, int, str, str]] = []

    def add(lineno: int, code: str, hint: str) -> None:
        issues.append((rel, lineno, code, hint))

    # Android native Kotlin/Compose & XML checks when --platform android
    if ext in ANDROID_EXTS:
        if platform == "android":
            for idx, line in enumerate(lines, start=1):
                if RE_ANDROID_DP_FONT.search(line):
                    add(idx, "M4-ANDROID-DP-FONTSIZE", "Android 字号严禁写死 dp，必须使用 sp（Compose 用 .sp）以响应系统字体缩放。")
                m3 = RE_ANDROID_M3_PURPLE.search(line)
                if m3:
                    add(idx, "M6-ANDROID-PURPLE-M3", f"禁止默认紫色 Material 3 主题或 Dynamic Color（{m3.group(0)}）覆盖所选源流 OKLCH 色板。")
            if ext == ".kt" and RE_ANDROID_COMPOSE_UI.search(cleaned) and RE_ANDROID_LAYOUT.search(cleaned):
                if not RE_ANDROID_INSETS.search(cleaned):
                    cm = RE_ANDROID_COMPOSE_UI.search(cleaned)
                    add(line_of(cleaned, cm.start()) if cm else 1, "M5-ANDROID-MISSING-INSETS",
                        "Android 15+ 强制 Edge-to-Edge，Compose 布局须动态消费 WindowInsets（statusBarsPadding / navigationBarsPadding / imePadding）。")
        issues.sort(key=lambda item: (item[1], item[2]))
        return issues

    # 1. Motion rules (G1) & Dead black (G2) & Fake Google Fonts CDN (G3-CDN)
    for idx, line in enumerate(lines, start=1):
        if RE_TRANS_ALL.search(line):
            add(idx, "G1-MOTION-ALL", "禁止 transition: all，请拆分为具体 GPU 属性（transform / opacity / color）并复用核心缓动曲线。")
        for tm in RE_TRANS_DECL.finditer(line):
            for seg in tm.group(1).split(","):
                dur_m = RE_TIME_TOKEN.search(seg)
                if dur_m:
                    val = float(dur_m.group(1))
                    ms = val * 1000.0 if dur_m.group(2).lower() == "s" else val
                    if ms > 250.0:
                        add(idx, "G1-MOTION-SLOW", f"常规 transition 时长 {dur_m.group(0)} 超过 250ms 硬上限，请收敛至 80–200ms。")
                        break
        if RE_DEAD_BLACK.search(line):
            add(idx, "G2-DEAD-BLACK", "禁止纯黑死底（#000/#000000/rgb(0,0,0)），请改用带微色温 OKLCH 暗底（如 oklch(16.5% 0.012 255)）。")
        for gurl in RE_GFONT_LINE.finditer(line):
            for gm in RE_FAKE_GFONT.finditer(gurl.group(0)):
                add(idx, "G3-FAKE-GOOGLE-FONT", f"Google Fonts 不存在字体 '{gm.group(1)}'，Web 直连中文请改用 Noto Sans SC / Noto Serif SC 或实测分片 CDN。")

    # 3. CJK Faux-Bold with Microsoft YaHei (G3-CJK)
    yahei_primary = has_primary_yahei(cleaned)
    flagged_fw: set[int] = set()
    for blk in re.finditer(r"\{[^{}]*\}|style\s*=\s*\"[^\"]*\"|style\s*=\s*'[^']*'", cleaned, re.S):
        seg = blk.group(0)
        if RE_YAHEI.search(seg):
            for fm in RE_FW_FAUX.finditer(seg):
                ln = line_of(cleaned, blk.start() + fm.start())
                if ln not in flagged_fw:
                    flagged_fw.add(ln)
                    add(ln, "G3-CJK-FAUX-BOLD", f"微软雅黑环境下禁用 font-weight: {fm.group(1)}（触发 Windows 伪粗体发糊），请改用 400/700 或前置多字重开源中文字体。")
    if yahei_primary:
        for fm in RE_FW_FAUX.finditer(cleaned):
            ln = line_of(cleaned, fm.start())
            if ln not in flagged_fw:
                flagged_fw.add(ln)
                add(ln, "G3-CJK-FAUX-BOLD", f"文件以微软雅黑为首选中文字体，禁用 font-weight: {fm.group(1)}，请改用 400/700 或前置 Noto Sans SC / HarmonyOS Sans SC。")

    # 4. Native Emoji Pollution in UI elements (G4) & 5. Inline SVG Logo Gate (G5)
    if ext in HTML_EXTS:
        emoji_lines: set[int] = set()
        for tm in RE_UI_TAG.finditer(cleaned):
            for em in RE_EMOJI.finditer(tm.group(2)):
                ln = line_of(cleaned, tm.start(2) + em.start())
                if ln not in emoji_lines:
                    emoji_lines.add(ln)
                    add(ln, "G4-EMOJI-POLLUTION", f"UI 标签 <{tm.group(1)}> 中禁止使用装饰性原生 Emoji（{em.group(0)}），请改用统一光学线宽 SVG 图标或纯文字。")
        for sm in RE_SVG_BLOCK.finditer(cleaned):
            if RE_LOGO_ATTR.search(sm.group(1)):
                prims = RE_SVG_PRIM.findall(sm.group(2))
                if len(prims) > 5:
                    ln = line_of(cleaned, sm.start())
                    add(ln, "G5-SVG-LOGO-PRIMITIVES", f"Logo/Mark SVG 几何原语数为 {len(prims)}（硬上限 ≤ 5），请精简剪影确保 16×16px 清晰可辨。")

    # 6. Lineage-specific hard redlines (G6)
    if lineage == "05-dark-telemetry":
        for idx, line in enumerate(lines, start=1):
            for rm in RE_BORDER_RADIUS.finditer(line):
                for lm in RE_LEN_TOKEN.finditer(rm.group(1)):
                    px = float(lm.group(1)) * (16.0 if lm.group(2).lower() == "rem" else 1.0)
                    if 14.0 <= px < 900.0:
                        add(idx, "G6-05-LARGE-RADIUS", f"05-dark-telemetry 禁用消费级大圆角（{lm.group(0)} ≥ 14px），仪表模块请收敛至 2–6px（弹窗 ≤ 8px）。")
                        break
    elif lineage == "07-structural-brutalism":
        for idx, line in enumerate(lines, start=1):
            if RE_BACKDROP.search(line):
                add(idx, "G6-07-BACKDROP-BLUR", "07-structural-brutalism 禁用 backdrop-filter 毛玻璃，请改用硬切块面与 1px 裸露结构线。")
            if RE_CARTOON_SHADOW.search(line):
                add(idx, "G6-07-CARTOON-SHADOW", "07-structural-brutalism 严禁网红粗野风硬偏移黑影（如 4px 4px 0 #000），全页应守 box-shadow: none。")

    # 7. Mobile platform checks (--platform mobile|ios|android)
    if platform in VALID_PLATFORMS:
        vh_flagged: set[int] = set()
        for blk in re.finditer(r"\{[^{}]*\}|style\s*=\s*\"[^\"]*\"|style\s*=\s*'[^']*'", cleaned, re.S):
            seg = blk.group(0)
            if RE_100VH.search(seg) and not RE_100DVH.search(seg):
                vm = RE_100VH.search(seg)
                ln = line_of(cleaned, blk.start() + vm.start())
                if ln not in vh_flagged:
                    vh_flagged.add(ln)
                    add(ln, "M1-BARE-100VH", "移动端禁用裸 100vh（浏览器地址栏伸缩会裁切底栏），请改用或补齐 100dvh。")
        if ext in {".html", ".htm"} and re.search(r"<(?:head|meta)\b", cleaned, re.I):
            if not RE_VIEWPORT_FIT.search(cleaned):
                vp_m = re.search(r"<meta\b[^>]*viewport[^>]*>|<head\b", cleaned, re.I)
                ln = line_of(cleaned, vp_m.start()) if vp_m else 1
                add(ln, "M2-MISSING-VIEWPORT-FIT", "移动端 HTML 的 viewport meta 缺失 viewport-fit=cover，无法正确消费安全区 env(safe-area-inset-*)。")
        for hm in RE_HOVER_BLOCK.finditer(cleaned):
            if RE_VISIBILITY_PROP.search(hm.group(2)):
                ln = line_of(cleaned, hm.start())
                add(ln, "M3-HOVER-VISIBILITY", "移动端禁用 :hover 控制 opacity/display/visibility 显隐操作，请改用显式按钮、左/右滑或长按菜单。")

    issues.sort(key=lambda item: (item[1], item[2]))
    return issues


def collect_files(target: Path, platform: str | None) -> list[Path]:
    allowed = SCAN_EXTS | (ANDROID_EXTS if platform == "android" else set())
    if target.is_file():
        return [target]
    found: list[Path] = []
    for root, dirs, files in os.walk(target):
        dirs[:] = sorted(d for d in dirs if d not in IGNORE_DIRS)
        for fn in sorted(files):
            p = Path(root) / fn
            if p.suffix.lower() in allowed:
                found.append(p)
    return found


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Deterministic Gate-A static audit script (v3.1).")
    parser.add_argument("target", help="Target HTML/CSS/frontend/mobile file or directory to audit.")
    parser.add_argument("--lineage", choices=VALID_LINEAGES, default=None, help="Optional lineage ID for lineage-specific redlines.")
    parser.add_argument("--platform", choices=VALID_PLATFORMS, default=None, help="Optional mobile platform target (mobile|ios|android).")
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(f"ERROR: target path does not exist: {target}", file=sys.stderr)
        return 2

    files = collect_files(target, args.platform)
    if not files:
        print(f"ERROR: no auditable frontend files found under: {target}", file=sys.stderr)
        return 2

    all_issues: list[tuple[str, int, str, str]] = []
    for f in files:
        all_issues.extend(audit_file(f, args.lineage, args.platform))

    if all_issues:
        for fpath, lineno, code, hint in all_issues:
            print(f"{fpath}:{lineno} [{code}] {hint}")
        print(f"\nFAIL: {len(all_issues)} violation(s) found across {len(files)} file(s).")
        return 1

    meta = [x for x in (f"lineage={args.lineage}" if args.lineage else "", f"platform={args.platform}" if args.platform else "") if x]
    tag = f" ({', '.join(meta)})" if meta else ""
    print(f"PASS: 0 violations across {len(files)} file(s){tag}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
