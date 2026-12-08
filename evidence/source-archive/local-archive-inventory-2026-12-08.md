# Local source-archive inventory

**Project:** Beyond the Bargain: The Temu Investigation  
**Capture date:** 8 December 2026  
**Archive location:** `evidence/source-archive/originals-2026-12-08/` in the investigator's local Termux working copy  
**Public-repository status:** The PDFs and `SHA256SUMS` are intentionally not committed. This inventory publishes their identifiers, local paths and SHA-256 values only.

## Preserved OPSS PDFs

| Evidence ID | Local filename | Official source | SHA-256 |
|---|---|---|---|
| TEMU-UKPS-001 | `heater.pdf` | [OPSS portable electric space heater recall PDF](https://assets.publishing.service.gov.uk/media/65e75b95ce8540001c12c415/2402-0315-product-recall-portable-space-heater__1_.pdf) | `9952c8a2558e13bc4d1112fdec1e4400f6dea851c60960319ed655de331bd4e2` |
| TEMU-UKPS-002 | `microphone.pdf` | [OPSS wireless microphone HIFI speaker recall PDF](https://assets.publishing.service.gov.uk/media/6610232dc4c84d00113469ff/2404-0005-product-recall-wireless-microphone.pdf) | `a68b5ce6643604750479164cfcf89424195fe3d5312887bb0bbdc5720ce8fe66` |
| TEMU-UKPS-003 | `magnetic-balloons.pdf` | [OPSS magnetic reusable water balloons recall PDF](https://assets.publishing.service.gov.uk/media/6756ebf1d89258d2868dae83/2412-0015-product-recall-reuseable-water-balloon.pdf) | `26d8c992138e03bcd2eb2e89c4f6394b9d4e4fa090bfc76ddc8f293ff614897c` |

## Local integrity checks

The investigator reported the following checks on 8 December 2026:

- Each file's first five bytes were `%PDF-`.
- `pdfinfo` identified each file as a one-page A4 PDF.
- `pdftotext -layout` extracted the expected recall title and Product Safety Database (PSD) identifier.
- SHA-256 was recomputed after the initial manifest entries were recorded. Each result matched the manifest.
- A standalone `SHA256SUMS` file was generated in the same local directory.
- `sha256sum -c SHA256SUMS` returned `OK` for all three PDFs.

The checksums are:

```text
9952c8a2558e13bc4d1112fdec1e4400f6dea851c60960319ed655de331bd4e2  heater.pdf
a68b5ce6643604750479164cfcf89424195fe3d5312887bb0bbdc5720ce8fe66  microphone.pdf
26d8c992138e03bcd2eb2e89c4f6394b9d4e4fa090bfc76ddc8f293ff614897c  magnetic-balloons.pdf
```

## Preservation and authentication limits

- The PDFs remain in the local working archive; they are not included in the public Git repository.
- The command results are investigator-reported and recorded for provenance; this document is not an independent reproduction of the local execution.
- Matching hashes establish that the preserved local bytes have not changed relative to the recorded digests. They do not, by themselves, prove publisher origin, authenticity, completeness, or that the files represent the publisher's version on a particular date.
- Following the later exact-byte comparison recorded below, the three manifest records are `ARCHIVED_VERIFIED` within the limited scope of matching the preserved files to the official GOV.UK asset endpoints as retrieved on 8 December 2026.
- This status does not prove the absence of later publisher changes, independent provenance, marketplace-wide prevalence or any broader product-safety conclusion.

## Rechecking the local archive

From the repository root in Termux:

```bash
cd ~/projects/temu-investigation-sha256
cd evidence/source-archive/originals-2026-12-08
sha256sum -c SHA256SUMS
```

This inventory is an audit record, not a publication-readiness approval.

## European Commission DSA decision PDF

| Evidence ID | Local filename | Official source | SHA-256 |
|---|---|---|---|
| TEMU-REG-001 | `commission-dsa-decision-2026-05-28.pdf` | [European Commission decision C(2026) 3646 final, case DSA.100137](https://ec.europa.eu/newsroom/dae/redirection/document/133603) | `37e964642d9ce1865e85ccc027beb51358fb7c37971aa881ff5fe978102cf2da` |

The investigator downloaded this document from the official Commission Newsroom document link on 8 December 2026. The local PDF begins with `%PDF-`; `pdfinfo` identified 110 pages, no encryption and 1,037,966 bytes; `pdftotext` extracted the Commission title, case number, date and decision reference. The local SHA-256 is recorded above. The document identifies itself as Commission Decision C(2026) 3646 final, adopted 28 May 2026.

**Qualification:** The Commission's opening notice says the document is made available for information purposes and that portions have been edited to protect confidential information. A second download from the same official Commission Newsroom document endpoint was compared with the preserved local file and returned an exact byte match. This is a repeat retrieval from the same endpoint, not independent publisher corroboration. The hash records the preserved local bytes; it does not authenticate redacted contents or establish that the copy is unredacted.

## OPSS source endpoint comparison

On 8 December 2026, fresh comparison downloads were retrieved from each official OPSS asset URL and compared with the three preserved local PDFs using `cmp -s`. All three results were `EXACT MATCH`. The manifest now records TEMU-UKPS-001 to TEMU-UKPS-003 as `ARCHIVED_VERIFIED`, limited to byte identity with the official asset endpoint as retrieved on the comparison date.

The comparison copies remain in the local directory `evidence/source-archive/verification-downloads-2026-12-08/`; they are not published. The preserved originals and `SHA256SUMS` remain in `originals-2026-12-08/`.




## Official English General Court notices — local archive

The following official English Official Journal notices were retrieved from the Publications Office, checked for document identity and preserved in the local-only directory `evidence/source-archive/official-notices-2026-12-08/`. The files and retrieval logs are intentionally not committed to the public repository.

| Evidence ID | Case and official notice | Local filename | SHA-256 |
|---|---|---|---|
| TEMU-REG-006 | T-535/26, PDD Holdings v Commission; OJ C/2026/5509; CELEX 62026TN0535 | `t535-26-pdd-official-english.pdf` | `82beb3b5f4a52e0bbde6310940aab08b6462de96399168f512d12cb873c88ca9` |
| TEMU-REG-007 | T-536/26, Whaleco Technology v Commission; OJ C/2026/5510; CELEX 62026TN0536 | `t536-26-whaleco-official-english.pdf` | `e1b8457df2d38cb0de1a625ffc6863e58909008605fd833acd7f4418b35cdafa` |

The notices were published on 3 November 2026 and record actions brought on 12 August 2026. The seven pleas in each notice are the applicants' allegations, not judicial findings. The notices do not establish the later procedural outcome of either action. The retrieval logs and hashes are local archive records; they do not constitute independent digital-signature authentication.

## Commission decision repeat-download comparison

A second download of the Commission decision PDF from the same official Newsroom endpoint was compared with the preserved local PDF and returned an exact byte match. This establishes byte identity between those two retrievals from that endpoint. It is not an independent publisher source or a digital-signature authentication. The preserved file remains the information-only/redacted version described in the Commission's opening notice.
