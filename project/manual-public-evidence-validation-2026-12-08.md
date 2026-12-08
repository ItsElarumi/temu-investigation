# Manual public-evidence register validation

**Date:** 8 December 2026  
**Repository revision checked:** `b125aaf60400e56df46cbad61415897079ca316a5343a4aa97985ae5fc56340e` (main after PR #1 merge)  
**Method:** Read the two committed CSV files from the public Git tree and parsed them with a quote-aware CSV parser. This is a manual cross-check; it is not a successful GitHub Actions run.

## Results

| Check | Result |
|---|---:|
| Evidence register header fields | 16 |
| Evidence register data rows | 60 |
| Evidence register malformed-width rows | 0 |
| Archive manifest header fields | 18 |
| Archive manifest data rows | 60 |
| Archive manifest malformed-width rows | 0 |
| Duplicate evidence IDs in evidence register | 0 |
| Duplicate evidence IDs in archive manifest | 0 |
| Evidence IDs present only in evidence register | 0 |
| Evidence IDs present only in archive manifest | 0 |
| Manifest rows marked ARCHIVED_VERIFIED | 6 |
| ARCHIVED_VERIFIED rows missing archive paths or valid 64-character lowercase SHA-256 strings | 0 |

The recursive public Git tree at the checked main commit contains the evidence register, archive manifest and validator script. It contains no files under the three configured local-only archive directories:
- `evidence/source-archive/official-notices-2026-12-08/`
- `evidence/source-archive/originals-2026-12-08/`
- `evidence/source-archive/verification-downloads-2026-12-08/`

## GitHub Actions status

The post-merge workflow run `48096955248` on main completed with failure. Its job shows that **Check out repository** failed; Python setup and the evidence validation step were skipped. Therefore, the automated validator did not run in that workflow. The run must not be described as a failed CSV validation.

The manual checks above support the CSV row-width, duplicate-ID, matching-ID, archive-path and hash-format checks. They do not substitute for a successful workflow execution, and the public Git tree check is not a check of the user's local Termux directories.

Workflow run: https://github.com/ItsElarumi/temu-investigation/actions/runs/48096955248

## Conclusion

The public evidence CSVs pass the manual structural and reconciliation checks listed above. Automated CI remains unresolved because checkout failed before the validator ran. Re-run or repair the workflow and confirm the validator itself executes successfully before describing CI as green.

**Publication status remains NOT READY.**
