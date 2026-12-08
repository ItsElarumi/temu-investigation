# First-pass regulatory source capture log

**Project:** Beyond the Bargain: The Temu Investigation  
**Capture date:** 8 December 2026  
**Scope:** Highest-priority EU DSA and UK product-safety / advertising records  
**Status:** Metadata and page-reference capture only; no source files have been committed or hashed in this pass.

## Capture results

| Evidence ID | Source and capture result | Exact page references recorded | Preservation status |
|---|---|---|---|
| TEMU-REG-001 | [European Commission €200m DSA fine announcement](https://digital-strategy.ec.europa.eu/en/news/commission-fines-temu-eu200-million-breaching-digital-services-act) opened | HTML lines 3–18; Commission page states publication 28 May 2026 and last update 3 June 2026 | METADATA_ONLY |
| TEMU-REG-002 | [European Commission preliminary findings announcement](https://digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-temu-breach-digital-services-act-failure-tackle-sale-illegal) could not be opened through the capture tool | URL and publication date retained from register; exact page references not captured | NOT_ARCHIVED |
| TEMU-REG-003 | [European Commission action-plan announcement](https://digital-strategy.ec.europa.eu/en/news/commission-accepts-temus-action-plan-remedy-breach-digital-services-act) could not be opened through the capture tool | URL and publication date retained from register; exact page references not captured | NOT_ARCHIVED |
| TEMU-REG-004 | [European Commission DSA supervision register](https://digital-strategy.ec.europa.eu/en/policies/list-designated-vlops-and-vloses) opened | Page update date lines 38–40; Temu entry lines 605–631 | METADATA_ONLY |
| TEMU-REG-005 | Same official DSA supervision register as TEMU-REG-004 | Page update date lines 38–40; Temu entry lines 605–631 | METADATA_ONLY |
| TEMU-UKPS-001 | [OPSS portable heater recall](https://www.gov.uk/product-safety-alerts-reports-recalls/product-recall-portable-electric-space-heater-sold-via-temu-2402-0315) opened | Lines 52–68 metadata; 77–102 summary, product, hazard and corrective action | METADATA_ONLY |
| TEMU-UKPS-002 | [OPSS wireless microphone recall](https://www.gov.uk/product-safety-alerts-reports-recalls/product-recall-wireless-microphone-hifi-speaker-sold-via-temu-2404-0005) opened | Lines 52–69 metadata; 78–107 summary, product, hazard and corrective action | METADATA_ONLY |
| TEMU-UKPS-003 | [OPSS magnetic water-balloon recall](https://www.gov.uk/product-safety-alerts-reports-recalls/product-recall-cute-pet-series-5-pcs-magnetic-silicone-reusable-water-balloons-sold-via-temu-2412-0015) opened | Lines 52–69 metadata; 77–110 summary, product, hazard and corrective action | METADATA_ONLY |
| TEMU-ADV-001 | [ASA ruling on Whaleco UK Ltd t/a Temu](https://www.asa.org.uk/rulings/whaleco-uk-ltd-a25-1309492-whaleco-uk-ltd.html) opened | Lines 125–151: upheld status, ad descriptions, Temu response and start of assessment | METADATA_ONLY |

## Linked OPSS report PDFs identified

The official GOV.UK recall pages link to these one-page reports. The links were opened and identified, but the PDF bytes were not downloaded or preserved in this commit.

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
2. Obtain a locally preserved copy of the Commission fine decision PDF and review its operative provisions, any appeal status and subsequent court/regulatory developments.
3. Capture the Commission action-plan and preliminary-findings announcements using a functioning official route; check the linked underlying documents and subsequent updates.
4. Preserve the full ASA ruling and any regulator-hosted ad exemplars that are publicly available; review the full assessment and remedy.
5. Store preserved files under `evidence/source-archive/<evidence-id>/`, then update the manifest with archive path, hash, version and exact page references.
6. Independently recompute each hash after files are committed. Only then consider `ARCHIVED_VERIFIED`.

**No source in this log is marked ARCHIVED_VERIFIED.**
