# elara-bitshift-codegraph (Cursor plugin)

Portable bundle of three ELARA skills and matching slash commands:

| Skill | Command | Purpose |
| --- | --- | --- |
| `lekola-bit-shift-arithmetic` | `/lekola-bit-shift-arithmetic` | Log-space INT64 bit-shift routing for kernels and numerics |
| `elara-codegraph-networkx` | `/elara-codegraph-networkx` | AST → NetworkX layers → Z3 certificates |
| `lro-bitshift-optimisation-rust` | `/lro-bitshift-optimisation-rust`, `/lro` | Integer LRO bitshift oracle + witness doctrine |

**Author:** KDC Lekola · CODE BY .LEKOLA · v1.0.0

## Install (Cursor)

1. Clone or unzip this folder.
2. In Cursor: **Settings → Plugins → Install local plugin** (or copy into  
   `%USERPROFILE%\.cursor\plugins\local\elara-bitshift-codegraph`).
3. Reload the window. Commands appear under the slash menu; skills attach to the plugin.

## Codegraph engine setup

```powershell
pip install -r skills/elara-codegraph-networkx/engine/requirements.txt
cd skills/elara-codegraph-networkx/engine
npm install
python cli.py --self-test
```

On bash/macOS: `bash skills/elara-codegraph-networkx/scripts/run-codegraph.sh`

Bake a cone:

```powershell
python skills/elara-codegraph-networkx/engine/cli.py <path-to-code> --out codegraph.json
```

## LRO bitshift (Rust)

This plugin ships the **skill and command text** only. The `lro-bitshift` Rust crate and witness
binary live in your product repo (for example ELZ4). After cloning that repo:

```bash
cargo run --release -p lro-bitshift --bin witness
```

See `skills/lro-bitshift-optimisation-rust/SKILL.md` for send-score and oracle rules.

## Layout

```
elara-bitshift-codegraph-plugin/
  .cursor-plugin/plugin.json
  commands/          # slash commands
  skills/            # agent skills (SKILL.md + engine)
```

## Fleet install (all agents on this machine)

After cloning from GitHub:

```powershell
python scripts/install_fleet.py --global --claude-settings --codex-config --discover
```

Optional single repo:

```powershell
python scripts/install_fleet.py --global --repo C:\ELZ4
```

This wires:

- **Cursor** — `~/.cursor/plugins/local/elara-bitshift-codegraph` plus commands in `~/.cursor/commands/`
- **Claude Code** — `~/.claude/commands/`, `~/.claude/helpers/skills-2026-08-05/`, marketplace in `settings.json`
- **Codex** — `~/.agents/skills/` plus local marketplace stanza in `~/.codex/config.toml`
- **Per-repo** — copies into `.claude/`, `.cursor/`, and `.agents/` under each discovered Elara git root

Reload Cursor / restart Claude Code and Codex after install.

## GitHub

Repository: `https://github.com/kgomotsok177-max/elara-bitshift-codegraph`  
**Plugin catalog (all ELARA plugins):** [kgomotsok177-max/elara → PLUGINS.md](https://github.com/kgomotsok177-max/elara/blob/main/PLUGINS.md)  
Release zip: build with `Compress-Archive` into `dist/` (see `SHA256SUMS.txt`).

## Provenance

- `lekola-bit-shift-arithmetic` — `~/.claude/helpers/skills-2026-08-05/` (v1.1.2)
- `elara-codegraph-networkx` — elara-home / ELZ4 `.claude/skills` (2026-12-06 engine)
- `lro-bitshift-optimisation-rust` — ELZ4 `.claude/skills`