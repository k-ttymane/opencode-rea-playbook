# OpenCode Agent Playbook (with REA)

**v0.4.0 · implementation verification and correction recovery**

A model-, language- and platform-independent engineering playbook for OpenCode, with optional reverse-engineering workflows using REA and other appropriate analysis tools. Designed for small local models that benefit from bounded output, persistent checkpoints and deterministic recovery paths. It is not affiliated with those projects. The existing repository slug `opencode-rea-playbook` can stay unchanged.

## Architecture: general first, specialized on demand

| Layer | Scope |
|---|---|
| `AGENTS.md` | Universal reliability rules for every session |
| `skills/engineering-workflow/` | Coding, debugging, testing and review in any source language |
| `agents/reverse-engineer.md` | Optional dedicated primary agent for compiled-artifact investigations |
| `skills/rea-analysis/` | Format-agnostic evidence and analysis workflow |
| `references/platforms/` (inside REA skill) | Native, managed, packages and firmware techniques |
| `references/topics/` (inside REA skill) | Cross-cutting performance analysis |
| `references/languages/visual-basic-6/` (inside REA skill) | Optional VB6-specific guidance and PE32 thunk scanner |

Only load the relevant skill and reference. Ordinary development does not require REA. A language-specific reference is selected only when target evidence justifies it. The reference catalog is a starting point, not a claim of universal backend or language support.

Example ordinary coding prompt: `Load engineering-workflow. Diagnose the failing tests, implement the smallest compatible fix and report actual verification.`

Example reverse-engineering prompt: `Load rea-analysis. Fingerprint this authorized artifact, select an appropriate installed backend and trace the requested behavior. Keep evidence and checkpoint state.`

## Research and evidence policy

The playbook does not require offline operation. Follow the latest explicit user authorization and actual tool permissions. Public technical research, dependency downloads, execution and external disclosure are separate permissions. See [evidence and research](skills/engineering-workflow/references/evidence-and-research.md) for targeted retrieval, source verification, completion gates and scope changes. No network permissions are changed by the installer.

## Implementation and review gates

For substantial implementation or remediation, use [implementation verification](skills/engineering-workflow/references/implementation-verification.md) and the [correction ledger](skills/engineering-workflow/templates/CORRECTION-LEDGER.md). Trace requirements into executable behavior, verify interfaces and units, test lifecycle boundaries, and inspect the actual release archive. After repeated failed corrections, change strategy rather than regenerating the same faulty code. Keep static findings, host tests, cross-compilation, target runtime and user observations separate.

## Install into OpenCode (Linux / WSL)

From the extracted repository:

```bash
bash install.sh --dry-run
bash install.sh
```

The installer backs up any changed existing managed files under the configuration directory's `.playbook-backups/`. It **replaces** the installed global AGENTS.md rather than merging its text; review the dry run and merge prior custom instructions manually as needed. It does not install models or tools, contact the network, change your OpenCode provider/MCP config or touch project-specific AGENTS.md. Restart OpenCode afterward.

Default locations:

| File | Destination |
|---|---|
| Global instructions | `~/.config/opencode/AGENTS.md` |
| Custom primary agent | `~/.config/opencode/agents/reverse-engineer.md` |
| Reverse-engineering skill | `~/.config/opencode/skills/rea-analysis/` |
| General engineering skill | `~/.config/opencode/skills/engineering-workflow/` |

The plural `AGENTS.md` is intentional: it is the global filename OpenCode documents. The global rules apply to ordinary sessions; select the `reverse-engineer` primary agent for the specialized workflow, or request the relevant skill. No model ID, provider or permissions are hard-coded. The installer honors `OPENCODE_CONFIG_DIR` as an install destination override, or `XDG_CONFIG_HOME`; ensure your OpenCode version actually reads that location. Verify instructions and skill discovery in a fresh session. For alternative versions/configuration paths, consult the installed client's documentation.

Upgrade from v0.1.0: the installer does not delete obsolete paths (including the previous Windows/VB6 reference and scanner). The new skill no longer references those paths. Review and manually remove obsolete copies only if unmodified and no other workflow uses them.

To roll back, copy the backed-up versions to their original locations and remove newly installed playbook files that did not previously exist. No automatic uninstall is provided.

## Prerequisites

Existing OpenCode and a configured model (local or otherwise). REA and an appropriate provider are optional for compiled-artifact analysis, not prerequisites for general engineering. For a local-only case use a local provider and restrict network and tool permissions separately. Python 3.10+ for helpers; `pefile` is optional for the PE scanner; GNU binutils and a C compiler for the ELF benchmarks. No cloud service or proprietary target is bundled.

Relevant docs: [OpenCode instructions](https://opencode.ai/docs/instructions/), [agents](https://opencode.ai/docs/agents/), [skills](https://opencode.ai/docs/skills/), [REA](https://rea.tools/), [Ghidra](https://github.com/NationalSecurityAgency/ghidra), [MCP](https://modelcontextprotocol.io/). See the skill's CLI reference for observed REA 7.0.0 commands. Do not assume every model/provider supports dynamic discovery.

## Start an investigation

```bash
bash skills/rea-analysis/scripts/init_case.sh ~/analysis-case
```

Copy an authorized target into the new `target/` directory (keep the original separately). Record hashes; make the analysis copy read-only if appropriate. Start OpenCode in the case directory with your configured model and select the reverse-engineer agent. Supply the specific question and scope:

> Load the rea-analysis skill. Analyze the authorized target in target/ using local, read-only static analysis. Identify [specific behavior], follow relevant execution paths, and produce an evidence-backed source-level remediation plan. Maintain the checkpoint and status reports. Do not execute or modify the target or use external services.

Resume after interruption:

> Read reports/STATUS.md and reports/INVESTIGATION-CHECKPOINT.md. Inspect existing evidence and resume the highest-priority incomplete task. Do not repeat completed work.

## Included tools

- `extract_rea.py`: recover text from inline or retained REA JSON, require an approved cache root, validate available hash and evidence identity, and avoid overwriting outputs.
- `references/languages/visual-basic-6/pe_trace.py` (within REA skill): optional PE32 x86 file-offset mapping, one observed VB6 thunk signature, import jump stubs and candidate relative branches. Requires `pefile` (see `requirements-optional.txt`). Byte matches need disassembly verification.
- `init_case.sh`: create target/evidence/report directories and non-overwriting report templates.

```bash
python3 skills/rea-analysis/scripts/extract_rea.py evidence/procedure.json --cache-root "$HOME/.cache/rea/evidence" -o evidence/procedure.c
python3 skills/rea-analysis/references/languages/visual-basic-6/pe_trace.py target/example.exe --offset 0x1000 --api GetCursorPos > evidence/pe-trace.json
```

Use the paths relative to the actual case or absolute paths. If an output already exists, choose a new name or inspect it before replacement.

## Test and benchmark

```bash
python3 -m unittest discover -s tests -v
bash benchmarks/build.sh
```

See [validation record](docs/VALIDATION.md) for the checks completed and their limits. See [benchmark methodology](benchmarks/README.md) for the original nine-level timing track, a native record decoder, Python and JavaScript source-debugging tasks, separate assisted/unassisted scoring, and the new correction/lifecycle fixture. Run only the synthetic fixtures when explicitly testing execution; do not apply that permission to investigation targets.

## Publish safely

The repository contains original instructions, original synthetic source, and generalized lessons. No real application binary, decompiled proprietary code, private correspondence, machine-specific paths or evidence cache is included. Review `git status` and `git diff --cached` before committing. `.gitignore` is a convenience, not a data-loss-prevention system. Store investigation case directories outside this repository.

The playbook retains its existing MIT license; external tools remain under their own licenses. See [LICENSE](LICENSE).

## Status

Modular draft, not a fully validated autonomous engineering system. The instructions, helpers and synthetic tests are versioned separately from any case. Actual OpenCode/REA integration and model performance require a local run; no real-world root-cause success or performance benchmark is claimed.
