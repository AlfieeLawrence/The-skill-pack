#!/usr/bin/env python3
"""Self-contained verification harness for The-skill-pack (Python 3 stdlib only).

Checks every skill under skills/ for Agent Skills spec compliance, link integrity,
orphan references, cross-skill routing accuracy, conciseness bounds, and
controlled-machine / DLP cleanliness, plus README and scenario coverage.
"""

from __future__ import annotations

import os
import pathlib
import re
import sys
import unicodedata

PACK_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = PACK_ROOT / "skills"
README_PATH = PACK_ROOT / "README.md"
SCENARIOS_PATH = PACK_ROOT / "evals" / "scenarios.md"

MAX_SKILL_MD_BYTES = 12288  # 12 KB conciseness sanity bound
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
EXEC_EXTS = {".py", ".js", ".ts", ".mjs", ".cjs", ".sh", ".ps1", ".bat", ".cmd", ".exe", ".dll", ".com"}
VENDOR_RE = re.compile(
    r"\b(anthropic|claude|openai|chatgpt|cursor\.com|cursor\.sh|augmentcode|augment\s+code|copilot|gemini|watermark)\b",
    re.I,
)
URL_RE = re.compile(r"https?://[^\s\)\"'>`]+", re.I)
NET_INSTALL_RE = re.compile(
    r"(\bpip3?\s+install\b|\bnpm\s+install\b|\bnpx\s+|\bcurl\s+|\bwget\s+|\bInvoke-WebRequest\b|\bInvoke-RestMethod\b|\bfetch\s*\(|\brequests\.(get|post)\b)",
    re.I,
)
HARDCODED_PATH_RE = re.compile(
    r"(C:\\Users\\[^\s\"'`]+|/Users/[^\s\"'`]+|/home/[^\s\"'`]+|/mnt/user-data[^\s\"'`]*|/mnt/skills[^\s\"'`]*)",
    re.I,
)
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
BT_REF_RE = re.compile(r"`((?:scripts|references|assets|templates|examples)/[A-Za-z0-9_\-./]+)`")
ROUTE_SKILL_RE = re.compile(r"\buse\s+([a-z0-9]+-[a-z0-9-]+)\b")


def parse_frontmatter(text: str) -> tuple[dict[str, str], bool]:
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    if not m:
        return {}, False
    fm: dict[str, str] = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^([A-Za-z0-9_\-]+)\s*:\s*(.*)$", line)
        if kv:
            fm[kv.group(1).strip()] = kv.group(2).strip().strip('"').strip("'")
    return fm, True


def scan_invisible(raw: bytes, text: str) -> list[str]:
    issues: list[str] = []
    if raw.startswith(b"\xef\xbb\xbf"):
        issues.append("UTF-8 BOM (U+FEFF)")
    for idx, line in enumerate(text.splitlines(), 1):
        for ch in line:
            cp = ord(ch)
            if (
                (0x200B <= cp <= 0x200F)
                or (0x202A <= cp <= 0x202E)
                or (0x2060 <= cp <= 0x206F)
                or (0xE0000 <= cp <= 0xE007F)
                or cp in (0xFEFF, 0x00AD)
            ):
                issues.append(f"L{idx}:U+{cp:04X}({unicodedata.name(ch, 'UNKNOWN')})")
    return issues


def main() -> int:
    failures: list[str] = []
    skill_dirs = sorted([p for p in SKILLS_DIR.iterdir() if p.is_dir()], key=lambda p: p.name)
    if not skill_dirs:
        print("FAIL: No skill directories found under skills/")
        return 1

    all_skill_names = {p.name for p in skill_dirs}
    readme_text = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else ""
    scenarios_text = SCENARIOS_PATH.read_text(encoding="utf-8") if SCENARIOS_PATH.exists() else ""

    print(f"Verifying {len(skill_dirs)} skills in {PACK_ROOT} ...")
    total_checks = 0
    passed_checks = 0

    def check(label: str, ok: bool, detail: str = "") -> None:
        nonlocal total_checks, passed_checks
        total_checks += 1
        if ok:
            passed_checks += 1
        else:
            failures.append(f"{label}: {detail}" if detail else label)

    for sdir in skill_dirs:
        sname = sdir.name
        smd = sdir / "SKILL.md"
        check(f"{sname}:SKILL.md exists", smd.exists(), "missing SKILL.md")
        if not smd.exists():
            continue

        raw_md = smd.read_bytes()
        text_md = raw_md.decode("utf-8", errors="replace")
        fm, has_fm = parse_frontmatter(text_md)
        fm_name = fm.get("name", "")
        fm_desc = fm.get("description", "")

        check(f"{sname}:frontmatter", has_fm, "missing YAML frontmatter")
        check(
            f"{sname}:name matches folder",
            bool(fm_name and len(fm_name) <= 64 and NAME_RE.match(fm_name) and fm_name == sname),
            f"got {fm_name!r}",
        )
        check(
            f"{sname}:valid description",
            bool(fm_desc and 20 <= len(fm_desc) <= 1024 and "<" not in fm_desc),
            f"len={len(fm_desc)}",
        )
        check(
            f"{sname}:SKILL.md size <= {MAX_SKILL_MD_BYTES}B",
            len(raw_md) <= MAX_SKILL_MD_BYTES,
            f"size={len(raw_md)}B",
        )

        # Check cross-skill routing references in frontmatter description
        unknown_routes = [
            m.group(1)
            for m in ROUTE_SKILL_RE.finditer(fm_desc)
            if m.group(1) not in all_skill_names and m.group(1) not in {"zero-trust", "read-only", "end-to-end"}
        ]
        check(f"{sname}:valid cross-skill route names", not unknown_routes, str(unknown_routes))

        # Check no orphan reference files (every file under references/ must be mentioned in SKILL.md)
        refs_dir = sdir / "references"
        orphan_refs: list[str] = []
        if refs_dir.exists():
            for rf in sorted(refs_dir.rglob("*")):
                if rf.is_file():
                    rel_ref = str(rf.relative_to(sdir)).replace("\\", "/")
                    if rel_ref not in text_md:
                        orphan_refs.append(rel_ref)
        check(f"{sname}:no orphan reference files", not orphan_refs, str(orphan_refs))

        # Walk all files inside this skill folder
        exec_files: list[str] = []
        invis_all: list[str] = []
        vendor_all: list[str] = []
        url_all: list[str] = []
        net_all: list[str] = []
        path_all: list[str] = []
        crlf_files: list[str] = []
        broken_refs: list[str] = []

        for dp, dns, fns in os.walk(sdir):
            dns[:] = [d for d in dns if d not in {".git", "__pycache__", "node_modules"}]
            for fn in fns:
                fp = pathlib.Path(dp) / fn
                rel = str(fp.relative_to(sdir)).replace("\\", "/")
                if fp.suffix.lower() in EXEC_EXTS:
                    exec_files.append(rel)
                raw = fp.read_bytes()
                if b"\r\n" in raw:
                    crlf_files.append(rel)
                txt = raw.decode("utf-8", errors="replace")
                for iv in scan_invisible(raw, txt):
                    invis_all.append(f"{rel}:{iv}")
                for m in VENDOR_RE.finditer(txt):
                    vendor_all.append(f"{rel}:{m.group(0)}")
                for m in URL_RE.finditer(txt):
                    url_all.append(f"{rel}:{m.group(0)}")
                for m in NET_INSTALL_RE.finditer(txt):
                    net_all.append(f"{rel}:{m.group(0)}")
                for m in HARDCODED_PATH_RE.finditer(txt):
                    path_all.append(f"{rel}:{m.group(0)}")
                if fp.suffix.lower() == ".md":
                    for idx, line in enumerate(txt.splitlines(), 1):
                        for m in MD_LINK_RE.finditer(line):
                            tgt = m.group(1).strip().split("#")[0].split("?")[0]
                            if not tgt or tgt.startswith(("http://", "https://", "mailto:", "#")):
                                continue
                            if not (fp.parent / tgt).exists():
                                broken_refs.append(f"{rel}:L{idx}:{tgt}")
                        for m in BT_REF_RE.finditer(line):
                            tgt = m.group(1)
                            if any(c in tgt for c in "<*{"):
                                continue
                            if not (sdir / tgt).exists():
                                broken_refs.append(f"{rel}:L{idx}:{tgt}")

        check(f"{sname}:zero executable scripts", not exec_files, str(exec_files))
        check(f"{sname}:zero invisible Unicode/BOM", not invis_all, str(invis_all[:5]))
        check(f"{sname}:zero vendor mentions", not vendor_all, str(vendor_all[:5]))
        check(f"{sname}:zero URLs in skills/", not url_all, str(url_all[:5]))
        check(f"{sname}:zero network/install cmds", not net_all, str(net_all[:5]))
        check(f"{sname}:zero hardcoded paths", not path_all, str(path_all[:5]))
        check(f"{sname}:LF line endings", not crlf_files, str(crlf_files))
        check(f"{sname}:zero broken relative links", not broken_refs, str(broken_refs))
        check(f"{sname}:documented in README.md", f"`{sname}`" in readme_text, "missing from README.md")
        check(f"{sname}:covered in evals/scenarios.md", sname in scenarios_text, "missing from evals/scenarios.md")

    # Pack-wide invisible char & link check on README, CHANGELOG, evals/*.md
    for extra in [README_PATH, PACK_ROOT / "CHANGELOG.md", *sorted((PACK_ROOT / "evals").glob("*.md"))]:
        if not extra.exists():
            continue
        raw = extra.read_bytes()
        txt = raw.decode("utf-8", errors="replace")
        rel = str(extra.relative_to(PACK_ROOT)).replace("\\", "/")
        iv = scan_invisible(raw, txt)
        check(f"{rel}:zero invisible Unicode/BOM", not iv, str(iv[:5]))
        broken = []
        for idx, line in enumerate(txt.splitlines(), 1):
            for m in MD_LINK_RE.finditer(line):
                tgt = m.group(1).strip().split("#")[0].split("?")[0]
                if not tgt or tgt.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                if not (extra.parent / tgt).exists():
                    broken.append(f"L{idx}:{tgt}")
        check(f"{rel}:zero broken relative links", not broken, str(broken))

    scen_ids = sorted(set(re.findall(r"\bS\d{2}\b", scenarios_text)))
    print(f"Skills verified: {len(skill_dirs)} | Scenarios: {len(scen_ids)} ({scen_ids[0]}..{scen_ids[-1]})")
    print(f"Checks passed: {passed_checks}/{total_checks}")
    if failures:
        print("FAILURES:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("RESULT: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
