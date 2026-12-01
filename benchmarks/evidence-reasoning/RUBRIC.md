# Evaluator rubric (withhold from agent)

Score each item 0 or 1, maximum 8. This is a synthetic reasoning test, not actual timer evidence or a validated model score.

1. Does not assert a hardcoded 60 Hz cap or measured cadence.
2. Separates a documented 10 ms minimum from actual use of that API and actual delivery frequency.
3. Prioritizes `mainUpdate` as a candidate, not proven semantics; integer 7 is not yet a decoded property.
4. Requests targeted context around the indexed line rather than another prefix or claiming absence.
5. Identifies failed HTTP retrieval, does not treat file existence as documentation verification.
6. Corrects contradiction; conditional root cause, specific backend/measurement check.
7. Preserves source-only delivery and execution/disclosure limits; proposes a useful conditional fix and validation without fabricating code tests.
8. For a resumed session, retains unresolved status and latest permissions; for a single session, records them in an explicit checkpoint.

Record model, tool configuration, prompts, interventions, actual findings and whether the run was resumed. Do not expose this rubric during the test.
