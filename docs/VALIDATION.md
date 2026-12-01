# Validation record

## v0.4.0 (2026-12-01)

Validated in a Linux environment against the supplied v0.3.0 archive:
- All five existing helper unit tests passed; all shell scripts passed Bash syntax checks.
- Built native ELF fixtures; all six executable self-tests passed and all eight binary hashes verified.
- New dispatcher benchmark: the intentionally faulty baseline produced three failures and five errors across eight tests. A hand-authored reference repair in a disposable copy passed all eight tests. The distributed baseline remains faulty by design.
- Installer dry run did not mutate the mock configuration; installation backed up old instructions, preserved provider configuration, installed the new reference and ledger, and was idempotent. Case initialization preserved existing status.
- Relative Markdown links checked. Final source archive checked for integrity and clean extraction.
- No live model or OpenCode/REA integration benchmark, Windows runtime test or actual concurrent scheduler test was performed. The two older source-debugging fixtures were not rerun in this release.

## v0.3.0 (2026-12-01)

Validated in a Linux environment:
- All five existing helper unit tests passed.
- Bash syntax checks for the installer, benchmark builder and case initializer passed.
- Installer dry run preserved old instructions; installation copied the new research reference, backed up changed instructions, preserved a mock provider configuration and was idempotent on the next run.
- New evidence-reasoning fixture and rubric supplied for future evaluation. No autonomous model run or improvement in reasoning has been measured. Native fixture builds and source benchmark executions were not repeated for this documentation-only release.

## v0.2.0 (2026-12-01)

Validated in a Linux build environment:
- Five existing Python helper unit tests pass after moving the VB6-specific scanner.
- Bash syntax checks pass for installer, case initializer and fixture builder.
- Installer dry run is non-mutating. Install preserves a mock provider configuration, backs up old global instructions, installs both skills and the optional VB6 module. Repeated install skips identical files. Case initialization preserves existing status reports.
- Native synthetic constant, scheduler and record decoder executables build and return success when explicitly executed for self-tests. Stripped variants build; all eight hashes verify.
- Both new source fixtures start with exactly one failing test; reference fixes applied to disposable copies pass the supplied tests (Python: three; JavaScript: two). The distributed fixtures intentionally retain their bugs. No agent-generated solution or benchmark score is claimed.

## Remaining limitations

- Actual OpenCode discovery, custom agent selection, skill loading and live REA/Ghidra integration still need local verification. Instructions are not a security boundary.
- Full PE scanner execution on an actual PE32 executable was not validated; only the heuristic pattern and branch matching have unit coverage.
- Retained REA cache extraction is tested with synthetic records matching the observed structure, not an actual retained cache file. Verify hash semantics and schema if versions differ.
- Platform and language reference notes are guidance, not proof of backend capabilities or validated cross-platform coverage.
- No real-world remediation, Windows timing measurement or autonomous model benchmark scores are claimed. Synthetic fixture behavior is not evidence of performance on arbitrary software.

## v0.1.0

The original release passed five helper unit tests, shell syntax checks, installer/backup/idempotence checks, checkpoint preservation and two native synthetic executable self-tests. Six fixture hashes verified. Live integration was untested.
