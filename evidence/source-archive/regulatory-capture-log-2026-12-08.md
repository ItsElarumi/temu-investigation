# First-pass regulatory source capture log

**Project:** Beyond the Bargain: The Temu Investigation  
**Capture date:** 8 December 2026  
**Scope:** Highest-priority EU DSA and UK product-safety / advertising records  
**Status:** Full browser review of the ASA ruling and three OPSS report PDFs, plus Commission press-release/register review. Metadata and exact references are recorded; no source-file bytes have been saved into the repository or hashed.

## Capture results

| Evidence ID | Source and capture result | Exact page references recorded | Preservation status |
|---|---|---|---|
| TEMU-REG-001 | [European Commission €200m DSA fine announcement](https://digital-strategy.ec.europa.eu/en/news/commission-fines-temu-eu200-million-breaching-digital-services-act) opened | HTML lines 3–18; Commission page states publication 28 May 2026 and last update 3 June 2026 | METADATA_ONLY |
| TEMU-REG-002 | [European Commission preliminary findings announcement](https://digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-temu-breach-digital-services-act-failure-tackle-sale-illegal) and official press-release PDF IP/26/2463 reviewed from official search extracts | Official PDF extract, pages 1–2; direct HTML open failed | METADATA_ONLY |
| TEMU-REG-003 | [European Commission action-plan announcement](https://digital-strategy.ec.europa.eu/en/news/commission-accepts-temus-action-plan-remedy-breach-digital-services-act) reviewed from official Commission search extract; direct page open failed | Five measures; four months to conduct an interim risk assessment covering six months ending 30 November 2026, to ensure implementation of the measures | METADATA_ONLY |
| TEMU-REG-004 | [European Commission DSA supervision register](https://digital-strategy.ec.europa.eu/en/policies/list-designated-vlops-and-vloses) opened | Page update date lines 38–40; Temu entry lines 605–631 | METADATA_ONLY |
| TEMU-REG-005 | Same official DSA supervision register as TEMU-REG-004 | Page update date lines 38–40; Temu entry lines 605–631 | METADATA_ONLY |
| TEMU-UKPS-001 | [OPSS portable heater recall](https://www.gov.uk/product-safety-alerts-reports-recalls/product-recall-portable-electric-space-heater-sold-via-temu-2402-0315) and linked official PDF opened | HTML lines 52–108; PDF lines 0–21 | METADATA_ONLY |
| TEMU-UKPS-002 | [OPSS wireless microphone recall](https://www.gov.uk/product-safety-alerts-reports-recalls/product-recall-wireless-microphone-hifi-speaker-sold-via-temu-2404-0005) and linked official PDF opened | Official PDF lines 0–3; GOV.UK page metadata from official result | METADATA_ONLY |
| TEMU-UKPS-003 | [OPSS magnetic water-balloon recall](https://www.gov.uk/product-safety-alerts-reports-recalls/product-recall-cute-pet-series-5-pcs-magnetic-silicone-reusable-water-balloons-sold-via-temu-2412-0015) and linked official PDF opened | HTML lines 52–110; PDF page 1 extracted text | METADATA_ONLY |
| TEMU-ADV-001 | [ASA ruling on Whaleco UK Ltd t/a Temu](https://www.asa.org.uk/rulings/whaleco-uk-ltd-a25-1309492-whaleco-uk-ltd.html) opened and full assessment reviewed | Lines 125–165: ad descriptions, Temu response, complete assessment and action; lines 186–190 complaint metadata | METADATA_ONLY |

## Linked OPSS report PDFs identified

The official GOV.UK recall pages link to these one-page reports. All three PDFs were opened and their extracted text reviewed in the browser. Their bytes were not downloaded into the working archive or preserved in this commit; therefore no SHA-256 is recorded.

- TEMU-UKPS-001: [OPSS product report PDF](https://assets.publishing.service.gov.uk/media/65e75b95ce8540001c12c415/2402-0315-product-recall-portable-space-heater__1_.pdf)
- TEMU-UKPS-002: [OPSS product report PDF](https://assets.publishing.service.gov.uk/media/6610232dc4c84d00113469ff/2404-0005-product-recall-wireless-microphone.pdf)
- TEMU-UKPS-003: [OPSS product report PDF](https://assets.publishing.service.gov.uk/media/6756ebf1d89258d2868dae83/2412-0015-product-recall-reuseable-water-balloon.pdf)

## Interpretation controls

- The May 2026 Commission fine is a decision announcement about the risk-assessment issue. Do not merge it with the separate November 2026 preliminary findings.
- The Commission's 3 December 2026 register is a dated public chronology. It is not proof that no later non-public communication occurred.
- The three OPSS records concern specific products and listings. They do not establish a platform-wide failure rate. Their corrective-action statements must be retained.
- The ASA ruling concerns two particular paid Facebook ads. Temu's response and the ASA's findings must both be represented.
- A live page viewed in a research session is not a preserved archival copy. A URL, citation, page-line reference, or browser capture does not supply a local-file SHA-256.

## Outstanding preservation work

1. Download or otherwise lawfully preserve the official OPSS PDFs and calculate SHA-256 from the exact saved bytes.
2. Obtain a locally preserved copy of the Commission fine decision PDF and review its operative provisions, any appeal status and subsequent court/regulatory developments. The Commission's VLOP register links the PDF, but the linked file could not be retrieved in this capture session.
3. Capture the Commission action-plan and preliminary-findings announcements using a functioning official route; check the linked underlying documents and subsequent updates.
4. Preserve the full ASA ruling and any regulator-hosted ad exemplars that are publicly available. The full assessment and remedy have now been reviewed, but no local copy or ad creative archive has been preserved.
5. Store preserved files under `evidence/source-archive/<evidence-id>/`, then update the manifest with archive path, hash, version and exact page references.
6. Independently recompute each hash after files are committed. Only then consider `ARCHIVED_VERIFIED`.

**No source in this log is marked ARCHIVED_VERIFIED.**


## Substantive review notes added on 8 December 2026

### Commission action-plan timing correction

The Commission's 26 October 2026 announcement says Temu had four months to conduct an interim risk assessment covering a six-month period ending 30 November 2026, to ensure implementation of the action-plan measures. The announcement does not establish that four months was an implementation deadline. As at 8 December 2026, the investigation has not verified whether the interim assessment was submitted or the status of implementation. Earlier wording in the project audit and status files that described a four-month implementation deadline has been corrected.

### ASA full assessment

The ASA upheld the complaint about two particular paid Facebook ads. It found the ads' overall impression suggested an immediate £100 PayPal reward after downloading, whereas the promotion required qualifying purchases and accumulation of points/coins, and eligibility was limited to people who had never previously placed a Temu order. It considered the qualifications too small and contradictory to clarify the headline impression. Temu told the ASA it had voluntarily removed the ads, said eligible participants who completed the promotion had received the reward, and described changes to make conditions more prominent. The ASA directed that the ads must not appear again in the forms complained of and told Temu to ensure future promotional claims did not contradict their terms. The ruling is limited to these two ads and is not a finding about all Temu advertising.

### OPSS product-report PDFs

The three official one-page PDFs were opened and reviewed. They support the matching GOV.UK recall entries and product identifiers. The archive remains metadata-only because the PDF bytes were not saved locally and no SHA-256 was calculated. The notices also record corrective actions, including recalls and/or listing removal; those actions must remain part of any account.

### Commission fine decision PDF

The Commission's VLOP supervision register links a full decision PDF for the 28 May 2026 fine. The link was identified but the PDF could not be retrieved through this capture session. The public press release was reviewed, but the operative provisions, appeal/court status and full decision reasoning remain outstanding. Do not describe the underlying decision as fully archived or fully reviewed.


## Browser extraction provenance

On 8 December 2026, the official GOV.UK pages for the heater, wireless microphone and magnetic water-balloon recalls; the full ASA ruling; and the two European Commission announcements concerning the action plan and preliminary findings were fetched as readable text through a browser extraction service. This enabled full-page review of the ASA assessment and complete recall-page text, and recovery of the Commission announcements after direct-page capture failures. The extracted text was used for research and page-level review only. It has not been saved as an original HTML/PDF file in the repository, and no SHA-256 has been calculated for the source bytes. The Commission action-plan page's exact wording on timing is: four months to conduct an interim risk assessment covering a six-month period ending 30 November 2026, to ensure implementation of the measures. Do not describe this as a four-month implementation deadline.

The GOV.UK extraction results included publication timestamps and ETag validators for the heater and wireless microphone pages; the ASA ruling extraction returned the full ad descriptions, Temu response, assessment and action. The European Commission pages returned Last-Modified headers dated 8 December 2026 during this retrieval. These are capture metadata, not proof of a formal archived snapshot or source-file integrity.
