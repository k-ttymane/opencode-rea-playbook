---
name: rea-analysis
description: Authorized compiled-artifact analysis across formats and runtimes using REA or appropriate verified local tools, with reproducible evidence and targeted tracing.
---
# REA investigation workflow

## 1. Start or resume
Read the project instructions, `reports/STATUS.md` and `reports/INVESTIGATION-CHECKPOINT.md` when present. Check which evidence files actually exist. Preserve current findings; mark stale claims superseded with a reason. Use the templates under `templates/` and the references under `references/` in this skill. For tiny tasks, a minimal report is enough.

Record the target's path, SHA-256, size, format, architecture, image base where applicable, relevant modules, tool/provider versions, user objective and authorized scope. Distinguish installer, runtime and application modules. Do not assume a language based on extension or runtime import alone. Do not execute the target unless explicitly authorized for a controlled runtime investigation. Store evidence outside the target directory; avoid temporary-only artifacts. Verify hashes after analysis.

## 2. Tool operation
- Use the installed REA version's help and live MCP schemas. With hot/cold catalogs, discover a few canonical names at a time; call the actual names exposed by the host (observed OpenCode prefix `rea_`). Never guess a schema or pass a format inconsistent with the artifact.
- Verify active binary identity and provider on every module switch. Internal program names need not equal filenames; use reported identity, not a fabricated document argument. Prefer explicit target paths with CLI fallback if session identity is unreliable.
- Save CLI JSON before extracting fields. A top-level `summary` plus `evidence_bundle.path` may indicate retained complete evidence, not failure. Extract it locally with `scripts/extract_rea.py` or inspect the actual structure. Validate the parent evidence ID when available. A cache basename is not an evidence ID.
- Use bounded paging and continuation offsets. Search complete retained artifacts for the actual key, address or expression, allowing syntax and representation differences. Inspect matching context and cross-check a failed textual search against raw evidence before ruling anything out. Save complete outputs to disk when appropriate; read only the relevant ranges. Do not turn on every cold tool at once. Record errors and change strategy after repeated failures.
- Confirm command availability with help. Known examples from REA 7.0.0 are in `references/rea-cli.md`. Do not assume other releases have identical flags.

## 3. Trace a real execution path
Begin from the feature's entry points: imports, exports, strings, metadata, event registrations and callbacks. Prefer validated structured metadata (symbols, object/control descriptors, event tables, type information) over broad heuristic searches when available. Inventory competing candidates, rank by relevance and verify the highest-value path first. Names and nearby constants are leads, not decoded semantics. Follow callers, callees, data writes and reads, and actual conditional branches. Verify instruction boundaries and coordinate types. For indirect calls, resolve the descriptor, thunk, object and method table or callback registration; do not treat a vtable offset as an address. Empty direct cross-references do not establish absence. A byte pattern match is a candidate until validated as code/data of the expected type.

Choose references only after fingerprinting the target and establishing the task:
- `references/platforms/native.md`: PE, ELF, Mach-O, native ABI and stripped binaries.
- `references/platforms/managed.md`: .NET, JVM, Android bytecode and WebAssembly.
- `references/platforms/packages-and-firmware.md`: scripts, bundled applications, archives and firmware.
- `references/topics/performance.md`: timing, scheduling, rendering, throughput and latency.
- `references/languages/visual-basic-6/README.md`: only when evidence indicates classic VB6; includes a narrowly scoped helper.

Do not treat these references as exhaustive or assume a provider supports every operation. Choose a backend based on target format, architecture, installed capability and question.

## 4. Validate and record
For each claim record:
- target hash, module and address coordinate type; provider and operation;
- relevant raw instructions, decompiler excerpt or metadata, saved evidence path and genuine evidence ID when present;
- observed behavior, interpretation, confidence, alternate explanations and missing evidence.

Cross-check critical decompiler results with assembly, especially uncertain function extents, inferred non-returning calls, compiler runtime helpers and overlapping globals. Verify API constants against trusted definitions (local SDK/docs when offline). An API contract does not prove that the target uses that API; trace the implementation boundary or mark it unresolved. Use the engineering skill reference `../engineering-workflow/references/evidence-and-research.md` (relative to this skill directory) for research and completion rules. Never attribute evidence from another binary to the target. Do not claim an entire module is understood because a few functions were recovered.

## 5. Continue without loops
After each substantial finding, update STATUS and checkpoint with completed tasks, current blocker, evidence and one concrete next action. On resumption, reread both. Reconcile contradictions against source evidence, preserve unresolved claims, and execute the recorded next action rather than replaying a completed search. If supplied ground truth supersedes an old premise, pivot the task while preserving the pre-hint baseline. Limit retries to two substantially identical failures. Switch to a verified CLI, raw disassembly, metadata extraction or a targeted static script. If all viable paths are blocked, document why and the minimum needed to continue. Do not ask the user to choose routine analysis steps.

## 6. Deliver source-level recommendations
Use `templates/DEVELOPER-HANDOFF.md`. For code examples or implementation changes, apply `../engineering-workflow/references/implementation-verification.md`; keep rejected drafts out of the developer package. Do not let a change from analysis to implementation resurrect contradicted findings. If the developer has source, a conditional proposal and a minimal discriminating test may be more useful than an unvalidated replacement. Explain the smallest reliable change, where a developer can find the source, current reconstructed behavior, proposed code and its dependencies, lifecycle and regression risks. Label illustrative names/code as reconstructed, never original. For performance, distinguish static support from measured behavior; define runtime verification and measurable acceptance criteria without inventing measurements. If authorized runtime tests are not in scope, provide a test plan only. Separate independent findings, user/developer-supplied ground truth, and post-hint findings when benchmarking.
