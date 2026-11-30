#!/usr/bin/env python3
"""Project scan: a quick overview of a game project.

Usage:
    python project_scan.py <game directory> [--json]

Output: engine, entry files, bundle size by category, largest files, assets
that are referenced but missing, placeholder content and to-do markers.
Standard library only. Modifies no files.

The results are leads, not facts: missing assets are detected by matching path
strings in the source, so dynamically built paths are not seen and false
positives are possible. Check them by hand.
"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict

SKIP_DIRS = {".git", "node_modules", ".godot", "Library", "Temp", "obj", ".idea",
             ".vscode", "__pycache__", "审核截图", "review-screenshots", ".import"}
TEXT_EXT = {".html", ".htm", ".js", ".mjs", ".ts", ".jsx", ".tsx", ".css", ".json",
            ".gd", ".cs", ".lua", ".py", ".tscn", ".tres", ".md", ".txt", ".xml", ".yaml", ".yml"}
CODE_EXT = {".html", ".htm", ".js", ".mjs", ".ts", ".jsx", ".tsx", ".css"}
ASSET_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp", ".ico",
             ".mp3", ".ogg", ".wav", ".m4a", ".aac", ".flac",
             ".mp4", ".webm", ".ttf", ".otf", ".woff", ".woff2",
             ".json", ".atlas", ".glb", ".gltf", ".fnt"}
CATEGORY = {
    "images": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp", ".ico"},
    "audio": {".mp3", ".ogg", ".wav", ".m4a", ".aac", ".flac"},
    "video": {".mp4", ".webm"},
    "fonts": {".ttf", ".otf", ".woff", ".woff2"},
    "code": {".html", ".htm", ".js", ".mjs", ".ts", ".jsx", ".tsx", ".css", ".gd", ".cs", ".lua", ".py"},
}
PLACEHOLDER = re.compile(
    r"TODO|FIXME|XXX|HACK|lorem ipsum|placeholder|占位|待定|待补|测试文本|临时|未完成|TBD",
    re.IGNORECASE)
# Path strings inside quotes that end in an asset extension
REF = re.compile(r"""["'`(]([^"'`()\s<>]+?\.(?:png|jpe?g|gif|webp|svg|mp3|ogg|wav|m4a|mp4|webm|ttf|otf|woff2?|json|js|mjs|css|atlas|glb|gltf|fnt))(?:\?[^"'`)]*)?["'`)]""",
                 re.IGNORECASE)
AUDIO_HINT = re.compile(r"new Audio\(|AudioContext|<audio|Howl\(|\.play\(\)|createOscillator|AudioStreamPlayer|AudioSource",
                        re.IGNORECASE)
TOUCH_HINT = re.compile(r"touchstart|touchend|touchmove|pointerdown|pointerup|InputEventScreenTouch|Input\.touches",
                        re.IGNORECASE)
KEY_HINT = re.compile(r"keydown|keyup|keypress|Input\.GetKey|is_action_pressed", re.IGNORECASE)
STORAGE_HINT = re.compile(r"localStorage|sessionStorage|indexedDB|PlayerPrefs|FileAccess|ConfigFile", re.IGNORECASE)


def human(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            full = os.path.join(dirpath, name)
            try:
                size = os.path.getsize(full)
            except OSError:
                continue
            yield full, os.path.relpath(full, root).replace(os.sep, "/"), size


def read_text(path, limit=2_000_000):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read(limit)
    except OSError:
        return ""


def detect_engine(root, rels):
    relset = set(rels)
    found = []
    if "project.godot" in relset:
        found.append("Godot")
    if any(r.startswith("ProjectSettings/") for r in rels) and any(r.startswith("Assets/") for r in rels):
        found.append("Unity")
    if any(r.endswith(".uproject") for r in rels):
        found.append("Unreal")
    if "project.json" in relset and any(r.startswith("assets/") for r in rels):
        found.append("Cocos Creator")
    if "game.json" in relset and "game.js" in relset:
        found.append("WeChat mini game")
    pkg = os.path.join(root, "package.json")
    if os.path.exists(pkg):
        try:
            data = json.loads(read_text(pkg))
            deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            for lib in ("phaser", "pixi.js", "three", "babylonjs", "@babylonjs/core", "kaboom", "kaplay",
                        "excalibur", "matter-js", "react", "vue", "vite", "cocos"):
                if lib in deps:
                    found.append(f"npm:{lib}")
        except (ValueError, AttributeError):
            pass
    return found


def scan(root):
    files = list(walk(root))
    rels = [r for _, r, _ in files]
    relset_lower = {r.lower() for r in rels}
    total = sum(s for _, _, s in files)

    by_cat = defaultdict(lambda: [0, 0])
    for _, rel, size in files:
        ext = os.path.splitext(rel)[1].lower()
        cat = next((c for c, exts in CATEGORY.items() if ext in exts), "other")
        by_cat[cat][0] += 1
        by_cat[cat][1] += size

    engines = detect_engine(root, rels)
    entries = [r for r in rels if os.path.basename(r).lower() in ("index.html", "main.html", "game.html")]
    html_files = [r for r in rels if r.lower().endswith((".html", ".htm"))]

    missing, placeholders = [], []
    hints = {"audio": False, "touch input": False, "keyboard input": False, "save data": False}
    scripts = {}
    cdn = set()

    for full, rel, size in files:
        ext = os.path.splitext(rel)[1].lower()
        if ext not in TEXT_EXT or size > 2_000_000:
            continue
        text = read_text(full)
        if ext != ".md":
            if AUDIO_HINT.search(text):
                hints["audio"] = True
            if TOUCH_HINT.search(text):
                hints["touch input"] = True
            if KEY_HINT.search(text):
                hints["keyboard input"] = True
            if STORAGE_HINT.search(text):
                hints["save data"] = True
        for i, line in enumerate(text.splitlines(), 1):
            if len(line) > 2000:
                continue
            m = PLACEHOLDER.search(line)
            if m and ext != ".md":
                placeholders.append({"file": rel, "line": i, "text": line.strip()[:160]})
            if ext in CODE_EXT:
                for ref in REF.findall(line):
                    if ref.startswith(("http://", "https://", "//")):
                        cdn.add(ref.split("?")[0])
                        continue
                    if ref.startswith(("data:", "#", "blob:")) or "${" in ref or "+" in ref:
                        continue
                    base = os.path.dirname(rel)
                    cand = os.path.normpath(os.path.join(base, ref.lstrip("/") if ref.startswith("/") else ref))
                    cand = cand.replace(os.sep, "/")
                    root_cand = os.path.normpath(ref.lstrip("./")).replace(os.sep, "/")
                    if cand.lower() not in relset_lower and root_cand.lower() not in relset_lower:
                        missing.append({"file": rel, "line": i, "ref": ref})
        if os.path.basename(rel) == "package.json":
            try:
                scripts = json.loads(text).get("scripts", {}) or {}
            except ValueError:
                pass

    seen, uniq_missing = set(), []
    for m in missing:
        key = (m["file"], m["ref"])
        if key not in seen:
            seen.add(key)
            uniq_missing.append(m)

    largest = sorted(files, key=lambda f: -f[2])[:8]
    return {
        "root": os.path.abspath(root),
        "engines": engines or (["plain HTML/JS (no engine or framework detected)"] if html_files else ["unrecognised"]),
        "entries": entries or html_files[:5],
        "npm_scripts": scripts,
        "file_count": len(files),
        "total_size": total,
        "by_category": {k: {"count": v[0], "size": v[1]} for k, v in by_cat.items()},
        "largest": [{"file": r, "size": s} for _, r, s in largest],
        "missing_refs": uniq_missing,
        "external_refs": sorted(cdn),
        "placeholders": placeholders[:60],
        "placeholder_total": len(placeholders),
        "hints": hints,
    }


def render(r):
    out = [f"# Project scan: {r['root']}", ""]
    out.append(f"- Engine / framework: {', '.join(r['engines'])}")
    out.append(f"- Entry files: {', '.join(r['entries']) if r['entries'] else 'no HTML entry found'}")
    if r["npm_scripts"]:
        out.append("- npm scripts: " + "; ".join(f"{k} = {v}" for k, v in r["npm_scripts"].items()))
    out.append(f"- Files: {r['file_count']}, total size: {human(r['total_size'])}")
    out.append("- Detected in code: " + ", ".join(f"{k} {'yes' if v else 'no'}" for k, v in r["hints"].items()))
    out += ["", "## Bundle by category"]
    for cat, v in sorted(r["by_category"].items(), key=lambda kv: -kv[1]["size"]):
        out.append(f"- {cat}: {v['count']} files, {human(v['size'])}")
    out += ["", "## Largest files"]
    out += [f"- {f['file']} ({human(f['size'])})" for f in r["largest"]]
    out += ["", f"## Referenced but missing assets ({len(r['missing_refs'])}, check by hand)"]
    out += [f"- {m['file']}:{m['line']} references `{m['ref']}`" for m in r["missing_refs"]] or ["- none"]
    if r["external_refs"]:
        out += ["", "## External network resources (fail to load offline or on restricted networks)"]
        out += [f"- {u}" for u in r["external_refs"]]
    out += ["", f"## Placeholder content and to-do markers ({r['placeholder_total']})"]
    out += [f"- {p['file']}:{p['line']} {p['text']}" for p in r["placeholders"]] or ["- none"]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Game project scan")
    ap.add_argument("path", help="game project directory")
    ap.add_argument("--json", action="store_true", help="output JSON")
    args = ap.parse_args()
    if not os.path.isdir(args.path):
        print(f"Directory not found: {args.path}", file=sys.stderr)
        return 2
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    result = scan(args.path)
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
