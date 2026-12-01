# Implementation verification and correction recovery

Load only the sections relevant to the task. A source file, a successful command, a working component and a verified end-to-end feature are different results.

## 1. Freeze the contract before editing

- Record functional requirements, non-goals, preserved behavior, constraints, actual versions and authorized execution. Keep user-confirmed facts and contradicted claims visible during the transition from investigation to implementation.
- Identify the smallest real path from input/event to observable output. Trace producer, transport, consumer and side effect. A timer that expires but never notifies the consumer is not an implementation of a refresh scheduler. A comment or proposed API call is not an implemented path.
- Prefer reusing a working component over rewriting it; establish the baseline by diff or hash. Avoid adding features or compatibility requirements the user did not request.

## 2. Treat review as a set of verifiable obligations

Use the correction ledger for multi-issue reviews. For each defect, cite its location, required behavior, actual revised location and proof. Mark pending, fixed but unverified, verified, or disputed with evidence. Read the revised code, not its explanatory comments. Check explicitly for regressions and contradicted facts. Preserve rejected drafts separately if requested; do not package them as usable artifacts.

After a failed correction, diagnose the cause and change strategy. After two correction attempts repeat the same fundamental failure, stop repeating that approach. Use a smaller patch, deterministic checks, a genuinely independent reviewer or an available more capable model; do not claim another agent was used unless it was. If those options are unavailable, deliver verified work and a clear blocker. A long replacement document is not a correction test. Do not restart completed evidence collection just because implementation failed.

## 3. Verify interfaces and mathematics

- Inspect the installed headers, schemas, declarations, compiler version or authoritative version-specific reference. Check argument count/order, types, return/error semantics, flags, library/module, supported runtime, calling convention and ownership. For ABI/FFI check widths, signedness, pointer size, struct layout, symbol exports and language dialect. Do not use features of a newer language/runtime merely because the name is similar.
- Carry units through every transformation. Write equations with units; test known numerical examples, boundary values, precision loss, rounding, overflow and invalid inputs. Check the actual expression and types, not just the intended equation.
- For recurring work distinguish fixed-epoch deadlines from relative delays; define late/missed work policy. Separate requested cadence, scheduler wakeups, consumer delivery, successful work and externally visible effects. Measure each relevant stage independently.

## 4. Trace lifecycle and errors

For stateful/asynchronous code check creation, ownership, start, normal work, busy consumer, error paths, reconfiguration, cancellation and shutdown. Verify event delivery and thread affinity. Bound pending work, define reentrancy/stale-event behavior and release state even on callback or post failure. Use the correct synchronization primitive; signaling a timer/event does not establish worker termination. Join or otherwise establish completion before releasing resources used by a worker. Avoid busy-waits, arbitrary sleep-based cleanup, silent fallback and unbounded retries. Test stop during wait/work, repeated start/stop, failure at each acquisition and late notifications where applicable. Use deterministic fake clocks and transports when possible; those tests do not establish real concurrent safety or runtime performance.

## 5. Validate actual code and artifacts

- Run focused regressions, then relevant existing checks. Compile with the intended language dialect/target/toolchain where available; inspect warnings and error output. Check symbol exports/dependencies for native libraries if relevant. Host-only tests and cross-compilation do not establish target runtime success. Record OS, architecture, compiler, commands and outcome; distinguish not run from failed.
- If a toolchain is absent, provide exact installation/build instructions for the requested host(s), verified package names when feasible, target architecture, output names and deployment requirements. Avoid pretending a build host is a supported runtime. Do not install dependencies without authorization. A build script existing is not proof of a build.
- Review the final diff and compare each requirement against actual behavior. State whether evidence is static, host test, target build, target runtime, or user-reported observation. A successful standalone demonstration does not establish another program's root cause, integration compatibility or presentation cadence.
- For releases inspect the archive from a clean extraction. Verify that referenced assets, relative links, build scripts, license, required sources, docs and expected output paths exist. Do not ship private evidence, credentials, rejected drafts, unrelated binaries or caches. Confirm archive integrity and list exact delivery paths. Separate local packaging/commit from publishing or pushing. Preserve existing user changes and license unless explicitly changed.

Report only completed checks, missing checks and residual risks. Keep global instructions short; put domain-specific techniques in conditional references.
