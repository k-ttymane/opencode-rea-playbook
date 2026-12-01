# Diagnostic playbook (select relevant sections only)

## Source and build failures
Read the actual compiler error, identify the first causal diagnostic, check versions and project-native commands. Separate source errors from dependency resolution, platform/toolchain and generated-file issues. Avoid modifying lockfiles or switching tooling unless needed.

## Runtime and state
Find the failing input and minimal reproduction. Trace values across boundaries. Check null/empty cases, units, ordering, state transitions, ownership, error handling and lifetime. Compare expected and actual invariants. Use instrumentation only within authorized environments.

## Services, APIs and data
Check contracts, request/response schemas, status handling, authentication context without exposing secrets, retries, idempotency, transactions and concurrency. Use local test fixtures or mocks rather than real production writes. Verify migrations, compatibility and rollback assumptions.

## UI and performance
Separate input, state, layout, rendering and presentation. Measure baseline, bottleneck and changed behavior with appropriate profiling. Check latency distributions, not only averages; distinguish workload and measurement overhead. Do not claim a speedup from code changes alone.

## Review and maintenance
Prioritize correctness, regressions, resource lifetime, compatibility, security and actionable tests. Cite concrete lines and execution paths. Do not inflate style preferences into bugs. For changes, preserve existing user work and avoid unnecessary rewrites.
