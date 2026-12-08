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
- The files therefore remain `ARCHIVED_UNVERIFIED` in the source manifest pending source/version comparison against the official publisher copies and claim-level review.
- Do not upgrade these records to `ARCHIVED_VERIFIED` solely because the local checksum file passes.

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

**Qualification:** The Commission's opening notice says the document is made available for information purposes and that portions have been edited to protect confidential information. The local file has not yet been compared byte-for-byte against a second independent download. The hash records the preserved local bytes; it does not prove more than the source and document checks described here.

## OPSS source endpoint comparison

On 8 December 2026, fresh comparison downloads were retrieved from each official OPSS asset URL and compared with the three preserved local PDFs using `cmp -s`. All three results were `EXACT MATCH`. The manifest now records TEMU-UKPS-001 to TEMU-UKPS-003 as `ARCHIVED_VERIFIED`, limited to byte identity with the official asset endpoint as retrieved on the comparison date.

The comparison copies remain in the local directory `evidence/source-archive/verification-downloads-2026-12-08/`; they are not published. The preserved originals and `SHA256SUMS` remain in `originals-2026-12-08/`.


