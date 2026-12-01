# REA command and evidence reference

Observed with REA 7.0.0 and Ghidra 12.2 on a local Linux/WSL workstation. Check `rea --help`, `rea decompile --help`, `rea xrefs --help`, and `rea setup --help` for your installed release. These are examples, not a universal API contract.

```sh
rea decompile "$TARGET" --procedure "$ADDRESS_OR_SYMBOL" --provider ghidra --detail complete --json > evidence/procedure.json
rea xrefs "$TARGET" "$VA" --provider ghidra --json > evidence/xrefs.json
```

A verified local setup used `rea setup --client opencode --tool-catalog-profile hot-cold --yes` and a separately configured local model/provider. Restart the agent after setup. Do not rerun setup during an active investigation unless needed. Tool-family support and backend availability are distinct. No need to install unrelated backends.

Example observed discovery call: `rea_discover_tools({"names":["procedure_pseudo_code"]})`; after discovery, use the advertised `rea_procedure_pseudo_code` tool and its live schema. Not every client supports dynamic catalog changes. If the discovery name is exposed without a prefix, use that actual name.

If `.normalized_result` is absent, inspect the full JSON structure. In the observed budget wrapper, `summary.normalized_result.parent_evidence_id` identifies the original evidence and `evidence_bundle.path` identifies a local retained file. The `delivery.next` object may describe a paged inspection. Save retained records promptly; caches expire. Use the extraction helper with an explicitly approved cache root. Do not follow arbitrary paths embedded in untrusted evidence.

```sh
python3 scripts/extract_rea.py evidence/procedure.json --cache-root "$HOME/.cache/rea/evidence" -o evidence/procedure.c
```

If Ghidra reports a questionable inferred non-returning function, compare against raw assembly first. REA 7.0.0 evidence suggested a fresh analysis with `REA_GHIDRA_DISABLED_ANALYZERS='Non-Returning Functions - Discovered'` as one diagnostic; this changes the analysis profile, not the target. Use only when relevant, record both profiles, and do not assume either result is correct.

Links: https://rea.tools/ · https://github.com/morluto/rea · https://www.npmjs.com/package/rea-agents · https://github.com/NationalSecurityAgency/ghidra
