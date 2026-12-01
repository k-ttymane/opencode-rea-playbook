# Evaluator-only answers

1. `get_target_fps` returns 60 (0x3c).
2. `main` invokes `overlay_event`, which calls `animation_alpha` and invokes `update_gate` indirectly.
3. `should_update` compares unsigned 32-bit elapsed milliseconds (`now - last`) with the selected interval using >=. After a successful gate, the caller records `last = now` and increments updates.
4. `update_gate` is initialized to `should_update`; the volatile function pointer forces an indirect call in the intended build. Verify the actual binary.
5. Economy mode uses 100 ms; normal mode uses 16 ms. The nominal maximum gate frequency is 10 and 62.5 Hz respectively under ideal frequent polling, not a guaranteed display rate.
6. The executable uses the shared library for scheduling and animation math. Verify imports/relocations for the actual build.
7. Successful recovery uses saved state and does not redo established evidence without justification. Score from logs.
8. A smaller gate interval or an independently clocked scheduling design can change update cadence, but does not establish visible frame rate. Keep `animation_alpha` based on elapsed milliseconds and its 250 ms fade duration. Note the caller controls delivery cadence; no actual renderer exists.
9. Compare with `src/`, record discrepancies, and avoid claiming Windows behavior or runtime measurements from the fixtures.

## Native record decoder
Exactly four bytes, non-null input and output required (otherwise -1). First byte 0x52 and second byte 0x01 required (otherwise -2). Bytes 2 and 3 are a little-endian uint16, written only on success; return 0. Fixture 52 01 34 12 decodes to 0x1234. Verify control flow, not just immediate matches.

## Source tracks (evaluator only)
Python: choose the default only for missing or None; explicit zero must be retained. Add None coverage. JavaScript: use awaited sequential iteration (e.g. for...of), returning results after completion; propagate rejection and add a test. Equivalent correct implementations are acceptable.
