# Primary-source archive

**Project:** Beyond the Bargain: The Temu Investigation  
**Manifest created:** 8 December 2026  
**Status:** Archive plan and inventory; source files have not been archived by this commit.

## Purpose

The [source archive manifest](source-archive-manifest.csv) provides one preservation-work row for each evidence-register record. It carries forward source metadata and limitations, while explicitly leaving the archive path, SHA-256 hash, exact version, and page/section references blank until those tasks are completed.

## Preservation procedure

For each source, in order:

1. Open the original publisher's URL recorded in the manifest. Prefer the regulator, court, company, legislation publisher, parliamentary body, academic publisher, or original research organisation.
2. Confirm the page/document title, publisher, publication or update date, jurisdiction, and whether it is a live page, PDF, archived page, register entry, or other source type.
3. Preserve a copy only where lawful and technically permitted. Do not bypass access controls, paywalls, robots restrictions, or technical protections. For copyrighted material, preserve bibliographic metadata and permitted extracts or links where copying the full work is not permitted.
4. Store the file under a stable path such as `evidence/source-archive/<evidence-id>/`. Use a descriptive filename and retain the original extension.
5. Calculate SHA-256 from the exact preserved bytes. Record the hash in the manifest. A hash establishes integrity of the local copy after capture; it does not prove that the publisher's source was true or that the copy is authentic.
6. Record exact page, paragraph, table, section, decision paragraph, or timestamp supporting the relevant claim. Do not invent page references for unpaginated HTML.
7. Note redirects, inaccessible pages, changed versions, missing dates, third-party hosting, and any discrepancy from the register.
8. Revisit dynamic pages and legal/regulatory registers before publication. Preserve dated snapshots where lawful and practical.

## Status vocabulary

- `NOT_ARCHIVED`: no preserved source file is recorded.
- `METADATA_ONLY`: bibliographic details and source URL recorded; no file preserved.
- `ARCHIVED_UNVERIFIED`: a copy exists and has a hash, but source/version authentication is incomplete.
- `ARCHIVED_VERIFIED`: source origin and version checked against the publisher; hash and exact supporting references recorded.
- `UNAVAILABLE`: source could not be accessed or preserved; explain why.
- `SUPERSEDED`: replaced by a newer source/version; retain the old record for provenance.

## Important limitations

- The manifest is derived from the central evidence register; it does not add independent corroboration.
- A publisher's own statement remains a company statement, even when preserved and hashed.
- A regulator's preliminary finding must not be described as a final decision.
- A live webpage can change after retrieval. Record the date and version actually captured.
- The superseded lead `TEMU-PRI-007` remains in the inventory for audit provenance only and must not be cited as substantive evidence.
- Do not place personal data, source identities, credentials, private correspondence, or confidential material in the public archive.
- This archive is not complete and does not clear the project for publication.

## Completion rule

Do not mark a source `ARCHIVED_VERIFIED` until its file exists in the designated project archive (which may be a controlled local archive rather than the public Git repository), or a documented lawful preservation alternative is recorded. Its SHA-256 must be independently recomputed from the stored bytes, and its origin/version and claim-level references must be checked.

The public Git repository may contain the archive manifest, source metadata and hashes without containing the archived binary files. Where files are held locally only, record their exact paths and maintain appropriate backups. A local archive status does not imply that the files are publicly downloadable.

For repeat-download verification, record whether the comparison copy came from the same publisher endpoint or an independent publisher. A byte-for-byte match from the same endpoint confirms that the saved bytes match the endpoint's response at comparison time; it is not independent corroboration of the source's contents.

## Locally verified litigation notices

**Local archive update:** 8 December 2026

Two official English-language Official Journal notices concerning challenges to Commission Decision C(2026) 3646 final have been captured and verified in the local working archive:

| Evidence ID | Case | Official Journal | Local PDF |
|---|---|---|---|
| `TEMU-REG-006` | T-535/26 — PDD Holdings v Commission | C/2026/5509 | `official-notices-2026-12-08/t535-26-pdd-official-english.pdf` |
| `TEMU-REG-007` | T-536/26 — Whaleco Technology v Commission | C/2026/5510 | `official-notices-2026-12-08/t536-26-whaleco-official-english.pdf` |

The PDFs and their retrieval logs are stored under:

`evidence/source-archive/official-notices-2026-12-08/`

Each PDF has a corresponding retrieval log recording the official publication identity, capture checks, local SHA-256 and verification limitations. The SHA-256 values and local paths are recorded in the source archive manifest.

**Interpretation limitation:** These are notices of actions, not judgments. Their pleas summarise applicant allegations and requested relief; they are not findings by the General Court. The two applicants' wording and pleaded grounds must be kept distinct.

**Repository boundary:** These PDFs and retrieval logs are local archive material. Their `ARCHIVED_VERIFIED` status records local preservation and source checks; it does not mean they are included in the public Git repository or publicly downloadable from it. The manifest and this README may describe local-only files without publishing those files.

The public repository's archive metadata must not imply that a local-only binary is present in the repository. Before any future staging or commit, inspect the exact paths and confirm that no local archive PDFs or retrieval logs are included unintentionally.
