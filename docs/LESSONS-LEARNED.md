# Lessons learned

These are generalized failure modes from an assisted local static-analysis investigation, not a claim of a completed or validated remediation.

| Symptom | Recovery |
|---|---|
| Tool not found | Discover canonical names, invoke the host-advertised name, inspect schema. |
| Incorrect format/provider | Fingerprint artifact; never force unrelated format. |
| Session identity mismatch | Verify active hash/program; use explicit CLI target if needed. |
| `jq` returns null | Read raw response; inspect retained evidence wrapper before rerunning. |
| Context compaction loses facts | Persist checkpoint and status with sources and one next action. |
| API-name string lacks xrefs | Trace pointer/descriptors/thunks, then verify code. |
| Data treated as code | Label VA/RVA/file offset, verify section and instruction boundaries. |
| Decompiler output looks plausible but wrong | Cross-check assembly, constants, types, flow and source when available. |
| Numeric constant treated as FPS | Establish actual units, comparison and relevant execution path. |
| Configuration key mistaken for behavior | Follow load/store through actual runtime use. |
| Repeated operation or broad enumeration | Switch to a focused, deterministic approach. |
| External hint treated as independent discovery | Preserve baseline and provenance; score assisted findings separately. |
| Arbitrary prefix of a large artifact | Search full saved evidence for the actual question and read surrounding context. |
| Important candidate overlooked | Inventory and rank competing leads; test the most relevant candidate first. |
| Generic search misses structured metadata | Parse validated metadata before guessing from nearby bytes or names. |
| Missing directory or masked pipeline failure | Inspect actual errors; create approved output paths, check exit codes and nonempty expected output. |
| HTTP download reported as successful without checking content | Verify HTTP status, source identity, relevant body and version; a saved file is not a verified claim. |
| Documented API restriction treated as proven target behavior | Establish the call path or state a conditional hypothesis. |
| Hypothesis becomes confirmed after compaction | Require evidence to change claim status; preserve open questions. |
| User changes scope or discloses ground truth | Update checkpoint, retain baseline, honor new authorization and skip redundant work. |
| Delivery frequency inferred from requested frequency | Measure each stage separately; do not equate API limits with observed results. |
| Review defects reappear in a rewritten draft | Track every defect to revised code and concrete verification; change approach after repeated failed corrections. |
| Architecture describes a missing producer/consumer link | Trace actual end-to-end notification and consumer behavior. |
| API documentation and implementation disagree | Verify real signatures, modules, ABI and language version before coding. |
| Units or rounding are wrong despite plausible comments | Check dimensional analysis and independent numeric examples. |
| Stop event created but not used / wrong object joined | Trace ownership and lifecycle; verify completion before releasing resources. |
| Host tests presented as target runtime validation | Record build host, target architecture, actual compiler and execution environment separately. |
| Working standalone demo treated as proof of original target root cause | Separate controlled demonstration from actual target integration and causal evidence. |
| README references assets absent from release | Inspect fresh extracted package, including relative paths and assets. |

## Scope and extensibility
The original case motivated the rules; it is not a default target. Keep global instructions language-neutral. Place runtime, format and compiler-specific heuristics in conditional references. For new platforms, add a focused reference and synthetic fixture without changing the global prompt unless the lesson is universal.

## Known limitations
- Global instructions are guidance, not access controls or an execution sandbox.
- Local inference does not guarantee privacy if evidence is subsequently uploaded elsewhere.
- The original real-world root cause and source-level fix were still under investigation at the time of this draft.
- The included PE scan is a heuristic for one native VB6 thunk pattern, not a full decompiler.
- Test results for synthetic fixtures are not transferable to proprietary Windows applications.
