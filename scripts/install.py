"""Cross-platform installer for the Research & Workflow AgentSkills catalog.

Offline-capable (with --local-root) and zero third-party dependencies (Python 3.9+ stdlib).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HUB_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = HUB_ROOT / "catalog.json"


def load_catalog(path=CATALOG_PATH):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or not isinstance(data.get("skills"), list):
        raise ValueError(f"invalid catalog format: {path}")
    return data


def default_target(agent):
    home = Path.home()
    if agent == "codex":
        codex_home = os.environ.get("CODEX_HOME")
        if codex_home:
            return Path(codex_home) / "skills"
        return home / ".codex" / "skills"
    if agent == "claude":
        return home / ".claude" / "skills"
    if agent == "claude-project":
        return Path.cwd() / ".claude" / "skills"
    raise ValueError(f"unknown agent target: {agent}")


def resolve_selection(catalog, names=None, category=None, install_all=False):
    skills = catalog["skills"]
    if install_all:
        return list(skills)
    selected = []
    seen = set()

    def add(item):
        if item["skill_name"] not in seen:
            seen.add(item["skill_name"])
            selected.append(item)

    if category:
        valid_cats = {c["id"] for c in catalog.get("categories", [])}
        for cat in category:
            c_norm = cat.strip().lower()
            if c_norm not in valid_cats:
                raise ValueError(f"unknown category '{cat}'; valid: {', '.join(sorted(valid_cats))}")
            for item in skills:
                if item["category"] == c_norm:
                    add(item)

    by_key = {}
    for item in skills:
        by_key[item["skill_name"].lower()] = item
        by_key[item["repo"].lower()] = item

    for raw in names or []:
        key = raw.strip().lower()
        if not key:
            continue
        if key not in by_key:
            raise ValueError(f"unknown skill or repo '{raw}'. Run with --list to see all available skills.")
        add(by_key[key])

    return selected


def copy_skill_dir(src_skill_dir, dst_skill_dir, force=False, dry_run=False):
    if not (src_skill_dir / "SKILL.md").is_file():
        raise ValueError(f"source skill directory missing SKILL.md: {src_skill_dir}")
    if dst_skill_dir.exists():
        if not force:
            return "skipped (exists; pass --force to overwrite)"
        if not dry_run:
            shutil.rmtree(dst_skill_dir)
    if not dry_run:
        dst_skill_dir.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(
            src_skill_dir,
            dst_skill_dir,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
        )
    return "would install" if dry_run else "installed"


def fetch_from_git(repo_url, skill_name, tmp_dir):
    clone_dir = Path(tmp_dir) / skill_name
    cmd = ["git", "clone", "--depth", "1", "--quiet", repo_url + ".git", str(clone_dir)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"git clone failed for {repo_url}: {proc.stderr.strip() or proc.stdout.strip()}")
    return clone_dir / "skills" / skill_name


def install_skills(catalog, selected, target_dir, local_root=None, force=False, dry_run=False):
    results = []
    local_base = Path(local_root) if local_root else None
    with tempfile.TemporaryDirectory(prefix="agentskills-install-") as tmp_dir:
        for item in selected:
            skill_name = item["skill_name"]
            repo = item["repo"]
            dst = Path(target_dir) / skill_name
            if dry_run:
                status = "would overwrite" if (dst.exists() and force) else ("would skip (exists)" if dst.exists() else "would install")
                results.append({"repo": repo, "skill_name": skill_name, "target": str(dst), "status": status})
                continue
            if local_base is not None:
                candidates = [
                    local_base / repo / "skills" / skill_name,
                    local_base.parent / repo / "skills" / skill_name,
                ]
                src = next((c for c in candidates if (c / "SKILL.md").is_file()), None)
                if src is None:
                    raise ValueError(f"skill '{skill_name}' not found under local root: {local_base}")
            else:
                src = fetch_from_git(item["url"], skill_name, tmp_dir)
            status = copy_skill_dir(src, dst, force=force, dry_run=False)
            results.append({"repo": repo, "skill_name": skill_name, "target": str(dst), "status": status})
    return results


def print_catalog(catalog):
    cats = {c["id"]: c for c in catalog.get("categories", [])}
    grouped = {}
    for item in catalog["skills"]:
        grouped.setdefault(item["category"], []).append(item)
    print(f"AgentSkills Catalog ({len(catalog['skills'])} skills)")
    for cid, meta in cats.items():
        items = grouped.get(cid, [])
        print(f"\n[{cid}] {meta['name_en']} / {meta['name_zh']} ({len(items)})")
        for item in items:
            print(f"  - {item['skill_name']:<20} ({item['repo']:<14}) {item['summary_en']}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skills", nargs="*", help="skill names or repo names (e.g. blind-check TableForge)")
    parser.add_argument("--list", action="store_true", help="list all available skills by category")
    parser.add_argument("--all", action="store_true", dest="install_all", help="install all skills in catalog")
    parser.add_argument("--category", action="append", default=[], help="install all skills in category (repeatable)")
    parser.add_argument("--agent", choices=["codex", "claude", "claude-project"], default="codex",
                        help="default agent skills directory (default: codex)")
    parser.add_argument("--target", type=Path, default=None, help="explicit target skills directory")
    parser.add_argument("--local-root", type=Path, default=None, help="install from local clone directory instead of git clone")
    parser.add_argument("--catalog", type=Path, default=CATALOG_PATH, help="path to catalog.json")
    parser.add_argument("--force", action="store_true", help="overwrite existing installed skill directories")
    parser.add_argument("--dry-run", action="store_true", help="preview installation plan without writing files")
    args = parser.parse_args(argv)

    try:
        catalog = load_catalog(args.catalog)
        if args.list:
            print_catalog(catalog)
            return 0
        selected = resolve_selection(catalog, names=args.skills, category=args.category, install_all=args.install_all)
        if not selected:
            parser.print_help()
            return 2
        target_dir = args.target if args.target is not None else default_target(args.agent)
        results = install_skills(
            catalog, selected, target_dir,
            local_root=args.local_root, force=args.force, dry_run=args.dry_run,
        )
        print(f"Target directory: {target_dir}")
        for row in results:
            print(f"  [{row['status']}] {row['skill_name']} ({row['repo']}) -> {row['target']}")
        return 0
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
