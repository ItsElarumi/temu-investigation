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

Do not mark a source `ARCHIVED_VERIFIED` until its file exists in the repository (or a documented lawful preservation alternative is recorded), its SHA-256 has been independently recomputed from the stored bytes, and its origin/version and claim-level references have been checked.
