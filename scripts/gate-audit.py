#!/usr/bin/env python3
"""Deterministic static Gate-A audit script for Design Lineage / Skill v3.1.

Zero external dependencies (Python 3 stdlib only, Windows UTF-8 safe).
Usage:
    python scripts/gate-audit.py <target_file_or_dir> [--lineage <lineage-id>]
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
SCAN_EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte"}
HTML_EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"}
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


def audit_file(path: Path, lineage: str | None) -> list[tuple[str, int, str, str]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    cleaned = strip_comments(raw)
    lines = cleaned.splitlines()
    ext = path.suffix.lower()
    rel = str(path)
    issues: list[tuple[str, int, str, str]] = []

    def add(lineno: int, code: str, hint: str) -> None:
        issues.append((rel, lineno, code, hint))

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

    issues.sort(key=lambda item: (item[1], item[2]))
    return issues


def collect_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    found: list[Path] = []
    for root, dirs, files in os.walk(target):
        dirs[:] = sorted(d for d in dirs if d not in IGNORE_DIRS)
        for fn in sorted(files):
            p = Path(root) / fn
            if p.suffix.lower() in SCAN_EXTS:
                found.append(p)
    return found


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Deterministic Gate-A static audit script (v3.1).")
    parser.add_argument("target", help="Target HTML/CSS/frontend file or directory to audit.")
    parser.add_argument("--lineage", choices=VALID_LINEAGES, default=None, help="Optional lineage ID for lineage-specific redlines.")
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(f"ERROR: target path does not exist: {target}", file=sys.stderr)
        return 2

    files = collect_files(target)
    if not files:
        print(f"ERROR: no auditable frontend files found under: {target}", file=sys.stderr)
        return 2

    all_issues: list[tuple[str, int, str, str]] = []
    for f in files:
        all_issues.extend(audit_file(f, args.lineage))

    if all_issues:
        for fpath, lineno, code, hint in all_issues:
            print(f"{fpath}:{lineno} [{code}] {hint}")
        print(f"\nFAIL: {len(all_issues)} violation(s) found across {len(files)} file(s).")
        return 1

    tag = f" (lineage={args.lineage})" if args.lineage else ""
    print(f"PASS: 0 violations across {len(files)} file(s){tag}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
