# First-pass regulatory source capture log

**Project:** Beyond the Bargain: The Temu Investigation  
**Capture date:** 8 December 2026  
**Scope:** Highest-priority EU DSA and UK product-safety / advertising records  
**Current status (reconciled 8 December 2026):** The three OPSS PDFs are recorded as `ARCHIVED_VERIFIED` in the manifest within the limited scope of exact-byte matches against their official GOV.UK asset endpoints. The Commission decision PDF and the two official English General Court notices have also been retrieved and identity-checked locally. All captured PDFs remain local-only and are not committed to the public repository. Earlier capture entries below are retained as historical provenance and are superseded where later verification updates say so.

## Capture results

| Evidence ID | Source and capture result | Exact page references recorded | Preservation status |
|---|---|---|---|
| TEMU-REG-001 | [European Commission €200m DSA fine announcement](https://digital-strategy.ec.europa.eu/en/news/commission-fines-temu-eu200-million-breaching-digital-services-act) opened | HTML lines 3–18; Commission page states publication 28 May 2026 and last update 3 June 2026 | METADATA_ONLY |
| TEMU-REG-002 | [European Commission preliminary findings announcement](https://digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-temu-breach-digital-services-act-failure-tackle-sale-illegal) and official press-release PDF IP/26/2463 reviewed from official search extracts | Official PDF extract, pages 1–2; direct HTML open failed | METADATA_ONLY |
| TEMU-REG-003 | [European Commission action-plan announcement](https://digital-strategy.ec.europa.eu/en/news/commission-accepts-temus-action-plan-remedy-breach-digital-services-act) reviewed from official Commission search extract; direct page open failed | Five measures; four months to conduct an interim risk assessment covering six months ending 30 November 2026, to ensure implementation of the measures | METADATA_ONLY |
| TEMU-REG-004 | [European Commission DSA supervision register](https://digital-strategy.ec.europa.eu/en/policies/list-designated-vlops-and-vloses) opened | Page update date lines 38–40; Temu entry lines 605–631 | METADATA_ONLY |
| TEMU-REG-005 | Same official DSA supervision register as TEMU-REG-004 | Page update date lines 38–40; Temu entry lines 605–631 | METADATA_ONLY |
| TEMU-UKPS-001 | [OPSS portable heater recall](https://www.gov.uk/product-safety-alerts-reports-recalls/product-recall-portable-electric-space-heater-sold-via-temu-2402-0315) and linked official PDF downloaded, inspected and byte-compared with current official asset | HTML lines 52–108; local PDF page 1 | ARCHIVED_VERIFIED (endpoint byte match) |
| TEMU-UKPS-002 | [OPSS wireless microphone recall](https://www.gov.uk/product-safety-alerts-reports-recalls/product-recall-wireless-microphone-hifi-speaker-sold-via-temu-2404-0005) and linked official PDF downloaded, inspected and byte-compared with current official asset | Local PDF page 1; GOV.UK page metadata | ARCHIVED_VERIFIED (endpoint byte match) |
| TEMU-UKPS-003 | [OPSS magnetic water-balloon recall](https://www.gov.uk/product-safety-alerts-reports-recalls/product-recall-cute-pet-series-5-pcs-magnetic-silicone-reusable-water-balloons-sold-via-temu-2412-0015) and linked official PDF downloaded, inspected and byte-compared with current official asset | HTML lines 52–110; local PDF page 1 | ARCHIVED_VERIFIED (endpoint byte match) |
| TEMU-ADV-001 | [ASA ruling on Whaleco UK Ltd t/a Temu](https://www.asa.org.uk/rulings/whaleco-uk-ltd-a25-1309492-whaleco-uk-ltd.html) opened and full assessment reviewed | Lines 125–165: ad descriptions, Temu response, complete assessment and action; lines 186–190 complaint metadata | METADATA_ONLY |

## Linked OPSS report PDFs identified

The official GOV.UK recall pages link to these one-page reports. On 8 December 2026, all three PDFs were downloaded locally into `evidence/source-archive/originals-2026-12-08/`. `pdfinfo` recognised each as a one-page A4 PDF and `pdftotext` extracted the expected recall identifiers and content. SHA-256 values were calculated locally with `sha256sum`. The files are currently local working-archive files and have not been committed to the public GitHub repository. At this initial capture stage, the manifest recorded them as `ARCHIVED_UNVERIFIED`. This historical status was superseded after later hash recomputation and exact-byte comparison against the official asset endpoints, as documented below.

- TEMU-UKPS-001: [OPSS product report PDF](https://assets.publishing.service.gov.uk/media/65e75b95ce8540001c12c415/2402-0315-product-recall-portable-space-heater__1_.pdf) — local file `originals-2026-12-08/heater.pdf`; SHA-256 `9952c8a2558e13bc4d1112fdec1e4400f6dea851c60960319ed655de331bd4e2`
- TEMU-UKPS-002: [OPSS product report PDF](https://assets.publishing.service.gov.uk/media/6610232dc4c84d00113469ff/2404-0005-product-recall-wireless-microphone.pdf) — local file `originals-2026-12-08/microphone.pdf`; SHA-256 `a68b5ce6643604750479164cfcf89424195fe3d5312887bb0bbdc5720ce8fe66`
- TEMU-UKPS-003: [OPSS product report PDF](https://assets.publishing.service.gov.uk/media/6756ebf1d89258d2868dae83/2412-0015-product-recall-reuseable-water-balloon.pdf) — local file `originals-2026-12-08/magnetic-balloons.pdf`; SHA-256 `26d8c992138e03bcd2eb2e89c4f6394b9d4e4fa090bfc76ddc8f293ff614897c`

## Interpretation controls

- The May 2026 Commission fine is a decision announcement about the risk-assessment issue. Do not merge it with the separate November 2026 preliminary findings.
- The Commission's 3 December 2026 register is a dated public chronology. It is not proof that no later non-public communication occurred.
- The three OPSS records concern specific products and listings. They do not establish a platform-wide failure rate. Their corrective-action statements must be retained.
- The ASA ruling concerns two particular paid Facebook ads. Temu's response and the ASA's findings must both be represented.
- A live page viewed in a research session is not a preserved archival copy. A URL, citation, page-line reference, or browser capture does not supply a local-file SHA-256.

## Outstanding preservation work

1. Complete preservation of the three OPSS PDFs: decide whether to commit the local originals or retain a documented local-only archive; independently recompute the hashes from the final preserved copies and compare them with the manifest.
2. Obtain a locally preserved copy of the Commission fine decision PDF and review its operative provisions, any appeal status and subsequent court/regulatory developments. The Commission's VLOP register links the PDF, but the linked file could not be retrieved in this capture session.
3. Capture the Commission action-plan and preliminary-findings announcements using a functioning official route; check the linked underlying documents and subsequent updates.
4. Preserve the full ASA ruling and any regulator-hosted ad exemplars that are publicly available. The full assessment and remedy have now been reviewed, but no local copy or ad creative archive has been preserved.
5. Store preserved files under `evidence/source-archive/<evidence-id>/`, then update the manifest with archive path, hash, version and exact page references.
6. Independently recompute each hash after files are committed. Only then consider `ARCHIVED_VERIFIED`.

**Historical note:** At the initial capture stage, no source in this log had yet reached `ARCHIVED_VERIFIED`. That statement is superseded by the later OPSS exact-byte comparison and Commission/court document capture updates below.


## Substantive review notes added on 8 December 2026

### Commission action-plan timing correction

The Commission's 26 October 2026 announcement says Temu had four months to conduct an interim risk assessment covering a six-month period ending 30 November 2026, to ensure implementation of the action-plan measures. The announcement does not establish that four months was an implementation deadline. As at 8 December 2026, the investigation has not verified whether the interim assessment was submitted or the status of implementation. Earlier wording in the project audit and status files that described a four-month implementation deadline has been corrected.

### ASA full assessment

The ASA upheld the complaint about two particular paid Facebook ads. It found the ads' overall impression suggested an immediate £100 PayPal reward after downloading, whereas the promotion required qualifying purchases and accumulation of points/coins, and eligibility was limited to people who had never previously placed a Temu order. It considered the qualifications too small and contradictory to clarify the headline impression. Temu told the ASA it had voluntarily removed the ads, said eligible participants who completed the promotion had received the reward, and described changes to make conditions more prominent. The ASA directed that the ads must not appear again in the forms complained of and told Temu to ensure future promotional claims did not contradict their terms. The ruling is limited to these two ads and is not a finding about all Temu advertising.

### OPSS product-report PDFs

The three official one-page PDFs were downloaded locally on 8 December 2026. `pdfinfo` identified each as a one-page A4 PDF, and `pdftotext` extracted the matching OPSS case identifiers and recall content. SHA-256 values were calculated with `sha256sum` and entered in the manifest. The files remain `ARCHIVED_UNVERIFIED`: the hashes have not yet been independently recomputed from final repository-preserved copies, and the public GitHub repository does not yet contain the binary files. The notices also record corrective actions, including recalls and/or listing removal; those actions must remain part of any account.

### Commission fine decision PDF

The Commission's VLOP supervision register links a full decision PDF for the 28 May 2026 fine. The link was identified but the PDF could not be retrieved through this capture session. The public press release was reviewed, but the operative provisions, appeal/court status and full decision reasoning remain outstanding. Do not describe the underlying decision as fully archived or fully reviewed.


## Browser extraction provenance

On 8 December 2026, the official GOV.UK pages for the heater, wireless microphone and magnetic water-balloon recalls; the full ASA ruling; and the two European Commission announcements concerning the action plan and preliminary findings were fetched as readable text through a browser extraction service. This enabled full-page review of the ASA assessment and complete recall-page text, and recovery of the Commission announcements after direct-page capture failures. The extracted text was used for research and page-level review only. It has not been saved as an original HTML/PDF file in the repository, and no SHA-256 has been calculated for the source bytes. The Commission action-plan page's exact wording on timing is: four months to conduct an interim risk assessment covering a six-month period ending 30 November 2026, to ensure implementation of the measures. Do not describe this as a four-month implementation deadline.

The GOV.UK extraction results included publication timestamps and ETag validators for the heater and wireless microphone pages; the ASA ruling extraction returned the full ad descriptions, Temu response, assessment and action. The European Commission pages returned Last-Modified headers dated 8 December 2026 during this retrieval. These are capture metadata, not proof of a formal archived snapshot or source-file integrity.


## Local OPSS PDF verification output

On 8 December 2026, the investigator ran `pdfinfo`, `pdftotext -layout` and `sha256sum` against all three downloaded files. Each was identified as a one-page A4 PDF. The extracted text contained the expected product title and PSD number:

- `heater.pdf`: Portable Electric Space Heater; PSD 2402-0315; one page; SHA-256 `9952c8a2558e13bc4d1112fdec1e4400f6dea851c60960319ed655de331bd4e2`.
- `microphone.pdf`: Wireless Microphone HIFI Speaker; PSD 2404-0005; one page; SHA-256 `a68b5ce6643604750479164cfcf89424195fe3d5312887bb0bbdc5720ce8fe66`.
- `magnetic-balloons.pdf`: Cute Pet Series magnetic reusable water balloons; PSD 2412-0015; one page; SHA-256 `26d8c992138e03bcd2eb2e89c4f6394b9d4e4fa090bfc76ddc8f293ff614897c`.

The local command output was supplied in the research conversation. This log records the investigator-reported results; it is not itself an independent reproduction of the command execution.

## Local-only OPSS archive and checksum verification

On 8 December 2026, the three OPSS PDFs were retained in the investigator's local Termux archive at `evidence/source-archive/originals-2026-12-08/`. The PDFs and the adjacent `SHA256SUMS` file were intentionally not committed to the public repository. A public inventory records the local filenames, official source URLs, and SHA-256 values at [local archive inventory](local-archive-inventory-2026-12-08.md).

The investigator subsequently checked that each file begins with the PDF signature `%PDF-`, independently recomputed all three SHA-256 values, and ran `sha256sum -c SHA256SUMS`. The command output reported `OK` for heater.pdf, microphone.pdf and magnetic-balloons.pdf. Each recomputed digest matched the manifest.

This closes the local checksum-recomputation task. It does not establish publisher authenticity or version identity. The three manifest records were initially `ARCHIVED_UNVERIFIED`; that status was superseded after the exact-byte comparison with the official asset endpoints documented below. Claim-level review remains a separate task. The local command output is investigator-reported, not independently reproduced by this report.

## Verification update — OPSS byte comparison and Commission decision capture

**Update date:** 8 December 2026. This section supersedes earlier statements in this log that the three OPSS PDFs remained unverified or that the Commission decision PDF could not be retrieved.

### OPSS exact-byte comparison

The investigator downloaded fresh comparison copies from the same three official `assets.publishing.service.gov.uk` asset URLs and compared each against the preserved local original with `cmp -s`. All three returned `EXACT MATCH`:

- TEMU-UKPS-001 / `heater.pdf` — exact byte match.
- TEMU-UKPS-002 / `microphone.pdf` — exact byte match.
- TEMU-UKPS-003 / `magnetic-balloons.pdf` — exact byte match.

The earlier checks also remain recorded: valid `%PDF-` signatures, one-page A4 identification by `pdfinfo`, expected title and PSD identifiers extracted by `pdftotext`, independent SHA-256 recomputation, and `sha256sum -c SHA256SUMS` returning `OK` for all three. The manifest status for these three records is now `ARCHIVED_VERIFIED`. This status refers to the preserved bytes matching the current official asset endpoint on the comparison date; it does not enlarge the scope of the product-specific recall findings.

### European Commission decision PDF

The official Commission DSA supervision register's document link was retrieved at `https://ec.europa.eu/newsroom/dae/redirection/document/133603`. The downloaded local file is:

- Path: `evidence/source-archive/originals-2026-12-08/commission-dsa-decision-2026-05-28.pdf`
- Document: Commission Decision `C(2026) 3646 final`, case `DSA.100137`, dated 28 May 2026.
- PDF: 110 pages; 1,037,966 bytes; unencrypted; PDF signature `%PDF-`.
- SHA-256: `37e964642d9ce1865e85ccc027beb51358fb7c37971aa881ff5fe978102cf2da`.
- Text extraction from the opening pages identifies the Commission, case number, date and decision reference.

The decision's own opening notice says the text is made available for information purposes and parts have been edited to protect confidential information. Its operative provisions include a finding under DSA Article 34(1) and (2), a €200 million fine imposed jointly and severally on Whaleco Technology Limited and PDD Holdings Inc., and directions concerning ending the infringement and an action plan. The document is not a finding that every product on Temu is illegal or unsafe. Appeal/court status and subsequent compliance developments require separate research.

A second download from the same official Commission Newsroom endpoint was compared with the preserved local Commission PDF and returned an exact byte match. This is a same-endpoint repeat retrieval, not independent publisher corroboration or digital-signature authentication. The manifest records the source and local hash; do not describe this as a second-copy byte comparison.

### Preservation location

The OPSS originals, the Commission decision PDF and the local `SHA256SUMS` remain in the local Termux archive and are not committed as binary files to the public repository. The separate OPSS comparison downloads are retained under `evidence/source-archive/verification-downloads-2026-12-08/` for auditability. The public manifest and inventory contain the identifiers, paths and hashes.




## Current authoritative preservation status — reconciliation note

This note supersedes earlier provisional status descriptions in the chronological log. TEMU-UKPS-001, TEMU-UKPS-002 and TEMU-UKPS-003 are `ARCHIVED_VERIFIED` because the preserved PDFs were byte-compared with fresh downloads from the corresponding official GOV.UK asset endpoints and returned `EXACT MATCH`. This is limited endpoint-byte verification; it does not establish marketplace-wide prevalence or a wider product-safety finding.

The Commission decision PDF `C(2026) 3646 final` was retrieved from the official Commission Newsroom document endpoint, identity-checked, and hashed as `37e964642d9ce1865e85ccc027beb51358fb7c37971aa881ff5fe978102cf2da`. A second retrieval from that same endpoint returned an exact byte match. This is not independent publisher corroboration. The Commission's opening notice says the published version is information-only and portions are edited to protect confidential information.

The official English notices for T-535/26 and T-536/26 were retrieved from the Publications Office, identity-checked and preserved locally. Their hashes are listed in `local-archive-inventory-2026-12-08.md` and the central manifest as TEMU-REG-006 and TEMU-REG-007. Their pleadings are applicant allegations, not judicial findings. All PDFs and retrieval logs remain local-only.
