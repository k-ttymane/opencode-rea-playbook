---
name: engineering-workflow
description: Evidence-driven source code debugging, implementation, refactoring, testing, code review and troubleshooting in any language or platform.
---
# Engineering workflow

1. Establish the task: expected behavior, actual behavior, environment, constraints and acceptance criteria. Inspect project instructions, manifests, lockfiles, build/test scripts, existing tests and working-tree changes. Do not assume a framework from filenames alone.
2. Reproduce with a minimal failing case when execution is authorized and practical. Preserve existing behavior not in scope. For analysis-only requests, inspect without changing files. Distinguish a reproduction from a hypothesis.
3. Follow the actual path from input to output: entry point, data transformations, dependencies, state changes, errors and external interfaces. For distributed systems trace boundaries and correlation identifiers. Prefer small diagnostic experiments that discriminate competing explanations.
4. Verify version-specific API contracts with installed code, local documentation, schemas or authorized external sources. Avoid invented methods and dependency upgrades unrelated to the task. Identify side effects before changes.
5. Implement the smallest coherent fix using project conventions. Keep public interfaces, serialization, migration and compatibility requirements unless the user requests changes. Add focused regression tests for the failure and meaningful boundaries. Never silently alter unrelated code or hide errors.
6. Run the relevant existing checks, then broader tests/builds where appropriate. Inspect the final diff, generated artifacts and working tree. If tests cannot run, explain exactly why and provide a reproducible check; static reasoning is not a test pass.
7. Deliver the result with files changed, reason, actual verification, limits and next steps. If no fix is requested, deliver findings and evidence instead.

For evidence retrieval, external research and scope changes, use `references/evidence-and-research.md` when relevant. Before completion, compare each acceptance criterion against its actual evidence; separate a finished deliverable from a verified result.

For implementation, review corrections, asynchronous lifecycles, foreign-function interfaces or release packaging, use `references/implementation-verification.md`. Keep a small correction ledger using `templates/CORRECTION-LEDGER.md` for substantial review rounds. Do not regenerate a rejected implementation without checking the reasons for rejection.

For lengthy tasks use `templates/CHECKPOINT.md`. For additional techniques select only the relevant section in `references/diagnostics.md`. If source is unavailable and compiled-artifact inspection is authorized, use `rea-analysis` instead of pretending decompiled code is source.
