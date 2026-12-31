#!/usr/bin/env python3
"""Install elara-bitshift-codegraph across Cursor, Claude, Codex, and local git repos."""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

PLUGIN_NAME = "elara-bitshift-codegraph"
SKILL_NAMES = (
    "lekola-bit-shift-arithmetic",
    "elara-codegraph-networkx",
    "lro-bitshift-optimisation-rust",
)
COMMAND_FILES = (
    "lekola-bit-shift-arithmetic.md",
    "elara-codegraph-networkx.md",
    "lro-bitshift-optimisation-rust.md",
    "lro.md",
)

HOME = Path.home()
CURSOR_PLUGIN = HOME / ".cursor" / "plugins" / "local" / PLUGIN_NAME
CLAUDE_COMMANDS = HOME / ".claude" / "commands"
CLAUDE_HELPERS = HOME / ".claude" / "helpers" / "skills-2026-08-05"
CURSOR_COMMANDS = HOME / ".cursor" / "commands"
AGENTS_SKILLS = HOME / ".agents" / "skills"
CODEX_CONFIG = HOME / ".codex" / "config.toml"

ELARA_REPO_RE = re.compile(
    r"(elara|elz4|lekola|shrink|solver|cortex|naviq|hermes|lro)",
    re.I,
)


def plugin_root() -> Path:
    return Path(__file__).resolve().parent.parent


def copy_tree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(
        src,
        dst,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "node_modules", ".git"),
    )


def mirror_file(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def install_global(root: Path) -> list[str]:
    logs: list[str] = []
    copy_tree(root, CURSOR_PLUGIN)
    logs.append(f"cursor_plugin={CURSOR_PLUGIN}")

    skills_src = root / "skills"
    commands_src = root / "commands"

    for name in SKILL_NAMES:
        copy_tree(skills_src / name, CLAUDE_HELPERS / name)
        copy_tree(skills_src / name, AGENTS_SKILLS / name)
        logs.append(f"helpers_skill={CLAUDE_HELPERS / name}")
        logs.append(f"agents_skill={AGENTS_SKILLS / name}")

    for cmd in COMMAND_FILES:
        mirror_file(commands_src / cmd, CLAUDE_COMMANDS / cmd)
        mirror_file(commands_src / cmd, CURSOR_COMMANDS / cmd)
        logs.append(f"command={cmd}")

    return logs


def sync_repo(repo: Path, root: Path) -> list[str]:
    logs: list[str] = []
    skills_src = root / "skills"
    commands_src = root / "commands"
    claude_skills = repo / ".claude" / "skills"
    claude_commands = repo / ".claude" / "commands"
    agents_skills = repo / ".agents" / "skills"
    cursor_skills = repo / ".cursor" / "skills"
    cursor_commands = repo / ".cursor" / "commands"

    for name in SKILL_NAMES:
        copy_tree(skills_src / name, claude_skills / name)
        copy_tree(skills_src / name, agents_skills / name)
        copy_tree(skills_src / name, cursor_skills / name)
        logs.append(f"repo_skill={repo}\\.claude\\skills\\{name}")

    for cmd in COMMAND_FILES:
        mirror_file(commands_src / cmd, claude_commands / cmd)
        mirror_file(commands_src / cmd, cursor_commands / cmd)

    bootstrap = repo / "scripts" / "bootstrap-elara-bitshift-codegraph.md"
    bootstrap.parent.mkdir(parents=True, exist_ok=True)
    bootstrap.write_text(
        f"# Bootstrap {PLUGIN_NAME}\n\n"
        f"Clone or pull https://github.com/kgomotsok177-max/{PLUGIN_NAME} "
        f"then run:\n\n"
        f"```powershell\n"
        f"python path\\to\\{PLUGIN_NAME}\\scripts\\install_fleet.py --global --repo {repo}\n"
        f"```\n",
        encoding="utf-8",
    )
    logs.append(f"bootstrap={bootstrap}")
    return logs


SKIP_DIR_NAMES = {
    ".git",
    ".claude",
    ".cursor",
    ".agents",
    "node_modules",
    "target",
    "dist",
    ".venv",
    "__pycache__",
    "worktrees",
}


def is_git_root(path: Path) -> bool:
    git = path / ".git"
    if not git.exists():
        return False
    try:
        subprocess.run(
            ["git", "-C", str(path), "rev-parse", "--show-toplevel"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False
    return True


def discover_local_repos(scan_roots: list[Path], max_depth: int = 3) -> list[Path]:
    found: list[Path] = []
    seen: set[Path] = set()

    def walk(base: Path, depth: int) -> None:
        if depth > max_depth or not base.is_dir():
            return
        if is_git_root(base):
            norm = base.resolve()
            if norm not in seen and ELARA_REPO_RE.search(str(norm)):
                seen.add(norm)
                found.append(norm)
            return
        try:
            children = list(base.iterdir())
        except OSError:
            return
        for child in children:
            if child.name in SKIP_DIR_NAMES:
                continue
            walk(child, depth + 1)

    for root in scan_roots:
        if root.is_dir():
            walk(root, 0)
    return sorted(found)


def patch_claude_settings() -> str:
    settings_path = HOME / ".claude" / "settings.json"
    if not settings_path.is_file():
        return "skip_no_claude_settings"
    data = json.loads(settings_path.read_text(encoding="utf-8"))
    marketplaces = data.setdefault("extraKnownMarketplaces", {})
    marketplaces[PLUGIN_NAME] = {
        "source": {"source": "github", "repo": f"kgomotsok177-max/{PLUGIN_NAME}"}
    }
    enabled = data.setdefault("enabledPlugins", {})
    key = f"{PLUGIN_NAME}@{PLUGIN_NAME}"
    enabled[key] = True
    settings_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return f"claude_settings={key}"


def patch_codex_config(plugin_path: Path) -> str:
    if not CODEX_CONFIG.is_file():
        return "skip_no_codex_config"
    text = CODEX_CONFIG.read_text(encoding="utf-8")
    market_key = f'marketplaces.{PLUGIN_NAME}'
    plugin_key = f'plugins."{PLUGIN_NAME}@{PLUGIN_NAME}"'
    block = (
        f'\n[marketplaces.{PLUGIN_NAME}]\n'
        f'source_type = "local"\n'
        f'source = \'\\\\?\\{plugin_path}\'\n\n'
        f'[plugins."{PLUGIN_NAME}@{PLUGIN_NAME}"]\n'
        "enabled = true\n"
    )
    if market_key not in text:
        text = text.rstrip() + block
        CODEX_CONFIG.write_text(text + "\n", encoding="utf-8")
        return "codex_config_patched"
    return "codex_config_unchanged"


def main() -> int:
    ap = argparse.ArgumentParser(description=f"Install {PLUGIN_NAME} fleet-wide")
    ap.add_argument("--global", action="store_true", dest="global_install", help="User-scope Cursor/Claude/Codex")
    ap.add_argument("--repo", type=Path, action="append", default=[], help="Repo root to sync (repeatable)")
    ap.add_argument("--discover", action="store_true", help="Scan C:\\ for Elara-related git repos")
    ap.add_argument("--claude-settings", action="store_true", help="Register GitHub marketplace in settings.json")
    ap.add_argument("--codex-config", action="store_true", help="Append local marketplace to codex config.toml")
    args = ap.parse_args()

    root = plugin_root()
    reports: list[str] = []

    if args.global_install:
        reports.extend(install_global(root))
    if args.claude_settings:
        reports.append(patch_claude_settings())
    if args.codex_config and args.global_install:
        reports.append(patch_codex_config(CURSOR_PLUGIN))

    repos = list(args.repo)
    if args.discover:
        repos.extend(discover_local_repos([Path(r"C:\\"), HOME / "Documents"]))

    for repo in repos:
        if (repo / ".git").exists():
            reports.extend(sync_repo(repo.resolve(), root))

    receipt = {
        "plugin": PLUGIN_NAME,
        "root": str(root),
        "actions": reports,
    }
    print(json.dumps(receipt, indent=2))
    return 0 if reports else 1


if __name__ == "__main__":
    raise SystemExit(main())