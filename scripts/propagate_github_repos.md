# Propagate to every GitHub repo (kgomotsok177-max)

Cloud repos are not on disk until cloned. Use this checklist after `git clone` on a machine:

```powershell
git clone https://github.com/kgomotsok177-max/elara-bitshift-codegraph.git
cd elara-bitshift-codegraph
python scripts/install_fleet.py --global --claude-settings --codex-config --repo C:\path\to\your-repo
git -C C:\path\to\your-repo add .claude .cursor .agents scripts/bootstrap-elara-bitshift-codegraph.md
git -C C:\path\to\your-repo commit -m "Add elara-bitshift-codegraph skills and commands from fleet plugin."
git -C C:\path\to\your-repo push
```

**Claude Code (recommended):** enable the marketplace once globally (install script already patches `~/.claude/settings.json`):

```text
/plugin install elara-bitshift-codegraph@elara-bitshift-codegraph
```

**Cursor:** install local plugin from clone → `~/.cursor/plugins/local/elara-bitshift-codegraph` (install script copies it).

**Codex:** restart after install so `config.toml` local marketplace loads.

**ElaraOne / other agent hosts:** point skill roots at `~/.agents/skills/` (populated by `install_fleet.py --global`).