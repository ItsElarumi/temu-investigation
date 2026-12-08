# Cross-department consistency audit

**Project:** Beyond the Bargain: The Temu Investigation  
**Audit date:** 8 December 2026  
**Scope:** Repository structure, eight department reports, central evidence register, methodology, right-of-reply record, corrections log, README and project status.  
**Audit type:** Editorial and repository consistency review. This is not a full independent fact-check of every underlying claim and does not provide legal clearance.

## 1. Executive result

Eight department desk reviews are present in the repository. The central evidence register contains 60 data records and has a consistent 16-column CSV structure. The archive manifest contains 60 data records and has a consistent 18-column structure; a quote-aware parse found no malformed rows or duplicate IDs, and the two registers have matching ID sets. One duplicate evidence ID was found and corrected. The audit also identified stale project-status wording, inconsistent report-to-register evidence-ID references, an unsent right-of-reply draft, and several material verification tasks that remain open.

**Publication decision: NOT READY.** No report or documentary release should be treated as approved by this audit.

## 2. Checks completed

| Check | Result | Notes |
|---|---|---|
| Eight department review files | Pass | Regulation, product safety, privacy, supply chain/labour, advertising, consumer rights, environment and corporate structure are present. |
| Evidence-register structure | Pass | 16 header columns; 60 data records; all parsed rows have 16 fields. |
| Archive-manifest structure | Pass | 18 header columns; 60 data records; all parsed rows have 18 fields. |
| Register ID reconciliation | Pass | Both registers contain the same 60 unique evidence IDs. |
| Duplicate evidence IDs | Corrected | TEMU-PRI-001 appeared twice. The initial URL-less lead is now TEMU-PRI-007, explicitly superseded; the verified policy record remains TEMU-PRI-001. |
| Core source metadata | Partial | The superseded TEMU-PRI-007 intentionally has no URL and must not be cited. Other rows still require source-by-source verification and archiving. |
| Report-to-register ID crosswalk | Needs work | Some reports use short labels such as REG-001, UKPS-001 and CORP-001, while the register uses full IDs such as TEMU-REG-001. Several reports do not visibly cite evidence IDs in their text. |
| Project status | Corrected | The prior status still said to create the remote repository and described research as not yet started. It now reflects the eight desk reviews and audit while retaining the not-publication-ready warning. |
| Right of reply | Open | legal-and-ethics/right-of-reply.md remains a draft. Its contact record is blank and the questions have not been sent. |
| Corrections log | Pass with caveat | No corrections were recorded at audit time. This is not evidence that no future corrections will be required. |
| Methodology and limitations | Pass | Methodology explicitly distinguishes source types and limits, and says the work is not an accredited testing or regulatory process. |

## 3. Evidence-register correction

The original register contained two records named TEMU-PRI-001:
- An initial lead with no source URL and status LEAD - VERIFY.
- A later verified Temu UK Privacy Policy record with the official URL and status PRIMARY SOURCE VERIFIED - COMPANY DISCLOSURE.

The initial lead has been retained as TEMU-PRI-007 for provenance and marked superseded. It must not be used as evidence. The verified record remains TEMU-PRI-001.

The evidence register and archive manifest were checked with quote-aware CSV parsing. The evidence register has 60 data rows with 16 fields each; the manifest has 60 data rows with 18 fields each. No malformed-width rows or duplicate IDs were found, and the two ID sets match.

## 4. Cross-department findings and remaining limits

### 4.1 Regulation

The Commission's latest reviewed supervision page still lists the sequence of Temu DSA actions through the 17 November 2026 preliminary findings. Those November findings concern Article 35 risk-mitigation measures and remain preliminary; they are distinct from the May 2026 €200 million decision concerning the risk-assessment obligation.

The Commission's two 26 October 2026 publications phrase the four-month period differently: the press release says four months to conduct an interim risk assessment, while the accompanying news article says four months to implement the action plan. Both describe an assessment period ending 30 November 2026. That date is not unambiguously stated to be a submission deadline. Submission and implementation status remain unverified; absence of a located public update is not evidence of failure.

The CPC Network accepted Temu's consumer-protection commitments on 26 November 2026. The commitments are described as applying to EU/EEA versions. Do not automatically present them as UK legal obligations or as proof that implementation has been completed.

### 4.2 Product safety

The reviewed UK recall notices concern specific identified products. They do not establish a marketplace-wide failure rate or the prevalence of unsafe products. The local-authority report must remain attributed to the council and should not be described as an enforcement action against Temu unless a separate record supports that.

### 4.3 Privacy and data protection

The privacy review is based on published policy and regulator materials. It does not independently verify actual data flows, retention practices, security controls or international-transfer safeguards. The ICO fee-register entry is an administrative registration, not a compliance certification. The limited DPC public-index search cannot establish that no complaint or confidential inquiry exists.

### 4.4 Supply chains and labour

The Temu code of conduct is a company policy, not proof of implementation. The US congressional report is an interim legislative-committee assessment in a US legal context, not a court finding about a particular UK product. The Modern Slavery Statement copy is hosted by a third party and remains a lead until checked against a company-controlled original.

### 4.5 Advertising and recommendations

The ASA ruling concerns two specific advertisements. The Which? reference-price work uses a small sample and must not be represented as a representative estimate of all Temu listings. EU CPC commitments, ASA rulings and DSA proceedings must remain separate records with their own jurisdictions and procedural statuses.

### 4.6 Consumer rights and marketplace accountability

Temu's contractual terms and return policies are company disclosures, not conclusive determinations of statutory liability or proof of actual customer-service outcomes. The minimum-order-value page is not evidence of how every checkout displays the requirement. No user should be asked to create an account, purchase items or conduct platform testing; use public documentation and appropriately supervised, lawful research methods.

### 4.7 Environment

The review has not established a complete independently verified Temu environmental footprint. Tree-programme counters and survival estimates require dated capture and partner verification. Sector-level research cannot be converted into Temu-specific emissions or waste figures. UK packaging EPR applicability requires entity-specific turnover, activity and tonnage evidence.

### 4.8 Corporate structure

The report distinguishes Whaleco UK Limited, Whaleco Technology Limited and Temu Payments UK Limited. Their different legal and disclosed roles must not be collapsed. In particular, the reviewed records do not prove that Temu Payments UK Limited is the payment processor referred to in the UK terms. PDD Holdings consolidated figures must not be labelled Temu-only financial results. The latest filed UK and Irish company accounts still require detailed review.

## 5. Repository and editorial issues

1. **Evidence-ID crosswalk:** Add the full register ID next to each report's short internal reference, or add an explicit mapping table. Ensure every material claim in the final report can be traced to one or more register records.
2. **Source archive:** Store lawful copies or stable archived versions of the key primary documents, retrieval dates, page references and SHA-256 hashes. A URL alone is not a complete evidence archive.
3. **Department naming:** The tree contains both research/supply-chain/ and research/supply-chains/, and both research/consumer-rights/ and research/consumer-protection/. Confirm the canonical folders and either document the unused placeholders or remove them in a separate, reviewed cleanup.
4. **Right of reply:** Send the questions through a verified official corporate contact route, allow a reasonable deadline, and preserve the full response and any follow-up. Do not imply that silence proves any claim.
5. **Corrections:** Keep the corrections log current and record any material change arising from this audit or subsequent verification.
6. **Final editorial review:** Fact-check quotations, dates, jurisdiction, legal status, counter-evidence and the wording of conclusions. Obtain appropriate legal and privacy review before publication.

## 6. Publication blockers

The following remain blockers:
- Right of reply has not been sent.
- Evidence-ID cross-referencing is not yet consistent across reports.
- Material source files and historical versions have not all been archived and hashed.
- The post-30 November 2026 DSA action-plan milestone has not been verified.
- The third-party-hosted Modern Slavery Statement has not been authenticated against the company original.
- Companies House filing availability is confirmed for Whaleco UK Limited's 2025 full accounts (filed 30 September 2026; 23 pages) and Temu Payments UK Limited's 2025 dormant-company accounts (filed 30 September 2026; 7 pages). Detailed financial and related-party analysis remains outstanding.
- No final independent fact-check, legal review, privacy review or documentary source-to-scene review has been completed.

## 7. Audit conclusion

The repository is structurally usable for continued research, and the duplicate evidence ID and stale project-status wording have been addressed. The eight department reviews provide a substantial desk-research foundation, but they do not yet justify a final conclusion about the overall conduct, compliance or environmental impact of Temu.

The next stage should be evidence reconciliation and primary-source verification, followed by right of reply and independent editorial/legal review. Until those steps are complete, all department reviews and documentary material should remain clearly marked as research drafts.

## 8. Current regulatory references checked for this audit

- European Commission, supervision page for designated VLOPs and VLOSEs, latest reviewed 8 December 2026: https://digital-strategy.ec.europa.eu/en/policies/list-designated-vlops-and-vloses
- European Commission, acceptance of Temu's DSA action plan, 26 October 2026: https://digital-strategy.ec.europa.eu/en/news/commission-accepts-temus-action-plan-remedy-breach-digital-services-act
- European Commission, preliminary DSA findings on Temu, 17 November 2026: https://digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-temu-breach-digital-services-act-failure-tackle-sale-illegal
- European Commission / CPC Network, Temu consumer-protection commitments, 26 November 2026: https://commission.europa.eu/topics/consumers/consumer-rights-and-complaints/enforcement-consumer-protection/coordinated-actions/market-places-and-digital-services_en


## 7. Correction note — DSA action-plan timing

A previous version of this audit incorrectly described the Commission's four-month period as a deadline to implement the action plan and additionally attributed a later audit-report deadline to the 26 October announcement. The official Commission page reviewed states that Temu had four months to conduct an interim risk assessment covering a six-month period ending 30 November 2026, to ensure implementation of the action-plan measures. The page does not establish that four months was the implementation deadline. The previous wording is superseded and must not be repeated. The investigation has not verified whether the interim assessment was submitted or the implementation status.


## 9. Reconciliation update — 8 December 2026

The public repository's current evidence register and source-archive manifest each contain 60 records. Their 60 unique evidence IDs match exactly. The archive manifest has 18 columns; the evidence register has 16. TEMU-REG-006 and TEMU-REG-007 are the official English Official Journal notices for T-535/26 and T-536/26 respectively. The detailed T-536/26 comparison is now based on the official English notice, not the earlier Polish-language reproduction.

The local archive inventory and capture log have been reconciled to the later verification records: the three OPSS PDFs were byte-compared with the official asset endpoints and are marked ARCHIVED_VERIFIED within that limited scope; the Commission decision PDF has a second download from the same official Newsroom endpoint with an exact byte match. A same-endpoint repeat download is not independent publisher corroboration. The PDFs remain local-only and are not included in the public repository.

The public-repository consistency fixes do not complete the investigation. Claim-level source pinning, full review of the newly located company accounts, right of reply, final report, documentary script, legal/privacy review and independent editorial review remain outstanding. Publication status remains NOT READY.
