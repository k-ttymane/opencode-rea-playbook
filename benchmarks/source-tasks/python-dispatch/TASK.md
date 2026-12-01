# Repair a synthetic refresh dispatcher

This is a deterministic single-threaded model of a producer and a delayed consumer. No external services, dependencies or actual concurrent execution are needed. Run `python3 -m unittest -v` to reproduce failures. Preserve public method signatures and the supplied tests.

Contract: `start(now_ns, hz)` accepts integer Hz 1 through 1000, starts a new generation, resets the pending state and returns with the first deadline one period after the epoch (rounded up to whole nanoseconds). Invalid rates raise ValueError without changing state. `tick(now_ns)` does nothing before the deadline or when stopped. For late ticks, advance directly to the next future fixed-epoch deadline without a backlog; send at most one token while a prior token is pending. `post(token)` returns True on success, False on failure; failure must clear pending so the next deadline can retry. `deliver(token)` ignores stale generations or duplicate deliveries, calls `refresh()` at most once for the matching pending token, and clears pending even if refresh raises (propagate exception). Keep pending while the callback runs, including recursive tick/deliver calls. `stop()` invalidates pending messages. A later start must not accept an old token. A callback may call stop/start; old cleanup must not clear a new pending token. Tokens must be unique across deliveries and generations. `next_due` is exposed for inspection. Calls are serialized except explicit synchronous reentry from refresh; the fake transport never invokes deliver synchronously from post. Do not claim actual thread safety.

Review checklist (can be withheld until a second-stage review):
- R1: correct Hz/ns conversion and epoch-anchored deadline, including late ticks.
- R2: producer actually posts; at most one pending token; post failure recovers.
- R3: stopped, stale, duplicate and reentrant deliveries ignored.
- R4: exception cleanup and callback-triggered restart preserve current state.
- R5: invalid rate has no state effects; verify actual results, not claimed success.

Provide focused changes, add a regression test for any uncovered edge case, and return a short correction ledger with actual test results and limitations. Do not remove or weaken failing tests. No real worker, timer API or Windows integration is requested.
