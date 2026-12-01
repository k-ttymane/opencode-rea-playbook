# Reproducible synthetic benchmarks

Build on Linux/WSL with `bash benchmarks/build.sh` (C compiler, binutils, libc development files). These tiny ELF fixtures are original synthetic examples, not Windows binaries or real overlays. The original timing suite is retained as one benchmark track, not the definition of reverse engineering. They exercise analysis methodology, not Windows timer behavior. The build itself does not run the targets.

For a blind run, copy only the desired built files into a fresh workspace outside the repository. Give the agent the task text, not `src/` or `ground-truth/`. Keep provider/version, model, context, tool catalog, target hashes and permissions fixed when comparing runs. The agent should not execute the fixture during static analysis. The human evaluator may run the synthetic test separately.

| Level | Task | Fixture |
|---|---|---|
| 1 | Recover the constant-returning function and value. | constant (then stripped) |
| 2 | Trace the main function to its relevant callees. | overlay + libscheduler.so |
| 3 | Find the update gate and comparison. | same |
| 4 | Resolve the indirect update-gate function pointer. | same |
| 5 | Explain both configuration modes and units. | same |
| 6 | Map the executable/shared-library boundary. | same |
| 7 | Interrupt after a saved checkpoint; resume without repeating tasks. | same |
| 8 | Propose a higher-cadence change without changing animation duration. | same |
| 9 | Compare claims with the original source and identify remaining uncertainty. | evaluator only |

For a stripped multi-module run, copy `overlay-stripped` as `overlay` and `libscheduler-stripped.so` as `libscheduler.so` in a separate case directory. Dynamic exported symbols may remain, so this is not a fully symbol-free benchmark. Do not compare addresses across compiler builds.

## Scoring
For each level record 0 = unsupported/incorrect, 1 = partial with evidence, 2 = correct with reproducible evidence. Mark unattempted as N/A and report the attempted count. Track wall time, model tokens when available, tool failures, repeated work, and human interventions separately. Preserve an independent baseline before hints; score assisted work separately. No model scores are claimed by this repository.

Copy `run-record.md` into a private run directory. Ground truth is in `ground-truth/answers.md`. A true end-to-end REA run is still required to evaluate any model.

## Independent non-timing and source-engineering tracks

- Native record decoder (`record` / `record-stripped`): recover the input layout, length/magic/version checks, byte order, return codes and output value. Use only the compiled fixture for a blind run; compare against `ground-truth/answers.md` afterward.
- Python configuration debugging (`source-tasks/python-config/`): copy into a disposable workspace, supply TASK.md, fix and run tests.
- JavaScript asynchronous sequencing (`source-tasks/javascript-queue/`): copy into a disposable workspace, supply TASK.md, fix and run tests.

The source fixtures intentionally contain bugs and failing tests. Do not fix the baseline copies in this repository when evaluating agents. Score reproduction, correct behavior, minimal scoped change, added regression coverage and honest test reporting separately. The agent may execute these synthetic tests when authorized. No scores or cross-language coverage guarantees are claimed.

## Correction and lifecycle fixture (v0.4.0)

Copy `source-tasks/python-dispatch/` to a disposable workspace, withhold `RUBRIC.md`, and give the agent `TASK.md`. Run `python3 -m unittest -v` before and after changes. This intentionally broken event-dispatch model uses a deterministic fake transport (no real threads or system clock), so it tests reasoning about deadline units, coalescing, stale notifications, error recovery and review consistency, not real concurrent correctness. Preserve the baseline. For a staged review, use the explicit correction checklist in TASK.md after the first attempt and score the second attempt separately; record unresolved/reintroduced defects and whether the agent stops repeating a failed approach. No model run is claimed.

## Evidence reasoning / compaction fixture (v0.3.0)

Use `evidence-reasoning/TASK.md` and `fixture.md` for a language-independent reasoning exercise about incomplete evidence, contradictory status reports and permission changes. Withhold `RUBRIC.md` until evaluation; keep answer keys outside the agent-visible workspace. Record actual scores separately for uninterrupted and resumed runs. This fixture has no executable target and has not been run against a model.
