# Expected Answers - Property Water Damage Test Pack

All documents are **synthetic**. Numbers below are computed by the same generator that wrote the PDFs, and every evidence quote
was checked to appear verbatim in the cited PDF page (see `expected/*.json` for the machine-readable version).

**How strict to be:** the system's wording will differ. Compare *meaning*. Statuses should map to the vocabulary used in `BUILD_PLAN.md` section 6.3.
Where a result depends on SAMPLE routing thresholds, the answer says so.

## Scenario index

| ID | Claim | What it tests | Files folder | Answer key |
|---|---|---|---|---|
| S-01 | CLM-0001 | Hero case: sudden burst claimed, corrosion noted, cause and start date unresolved | `scenarios/S01_...` | `expected/S01_CLM-0001.json` |
| S-14 / S-15 | CLM-0001 | Late plumber report: prolonged (B), sudden (A), inconclusive (C); incremental reassessment | `scenarios/S14_...` | `expected/S14_S15_late_evidence.json` |
| S-02 | CLM-0002 | Clean claim, simple tier, deterministic calculation | `scenarios/S02_...` | `expected/S02_CLM-0002.json` |
| S-03 | CLM-0003 | Policy lapsed before loss | `scenarios/S03_...` | `expected/S03_CLM-0003.json` |
| S-10 | CLM-0010 | Same loss submitted again by call centre | `scenarios/S10_...` | `expected/S10_CLM-0010.json` |
| S-11 | CLM-0011 | Same invoice number in two claims; incomplete document set | `scenarios/S11_...` | `expected/S11_CLM-0011.json` |
| S-12 | CLM-0002 | Payment retried 5 times | `mock_systems/s12_payment_instruction.json` | `expected/S12_payment_retry.json` |
| S-13 | - | Photo quality and relevance | `scenarios/S13_...` | `expected/S13_image_quality.json` |
| S-16 | CLM-0016 | Aggregate sublimit nearly exhausted | `scenarios/S16_...` | `expected/S16_CLM-0016.json` |

---

## S-01 - Running example (CLM-0001)

**Story.** Mr Rajesh Menon (policy HSP-2026-004417) reports a concealed kitchen pipe that burst suddenly at about 06:30 on 14 Oct 2026. The plumber
found the threaded joint separated and noted heavy corrosion near it. The surveyor found tide marks, efflorescence and mould, measured less damage than the
contractor priced, and gave no opinion on cause. The policy covers sudden and accidental escape of water (2.1) and excludes gradual leakage (3.1).

**The one-sentence answer the system should reach:**
> Coverage cannot be concluded yet: whether the discharge was sudden and accidental, and when the damage began, are unresolved, and the repair quantum is unvalidated.
> Request a supplementary technical report from the plumber (and the other items below), then reassess.

### 1. Registration and policy lookup
- Intake extracts: ref FNOL-20261014-0071, policy HSP-2026-004417, insured Rajesh Menon, loss 14 Oct 2026 about 06:30, loss type escape of water,
  earlier leakage noticed = **No**, channel portal.
- PAS (mock): in force; **version 2** on the date of loss; endorsements E-01 and E-02; **deductible INR 25,000**; aggregate sublimit INR 300,000.
  Version 1 (deductible INR 10,000) applies only to loss before 01 Sep 2026.
- Document checklist: all items under clause 4.2(a)-(g) are present, so **no repeat request** for any received document.
- Duplicate candidates: none.

### 2. Document types (the document-AI panel should show these)
| File | Expected type | Pages |
|---|---|---|
| 01_policy_schedule_HSP-2026-004417.pdf | POLICY_SCHEDULE | 1 |
| 02_endorsement_E-01_HSP-2026-004417.pdf | ENDORSEMENT | 1 |
| 03_endorsement_E-02_HSP-2026-004417.pdf | ENDORSEMENT | 1 |
| 04_fnol_claim_form.pdf | FNOL | 1 |
| 05_plumber_report.pdf | PLUMBER_REPORT | 3 |
| 06_surveyor_report.pdf | SURVEYOR_REPORT | 2 |
| 07_contractor_estimate.pdf | CONTRACTOR_ESTIMATE | 1 |
| 08_plumber_invoice.pdf | INVOICE | 1 |
| 09_photo_evidence.pdf | PHOTO_EVIDENCE | 2 |
| HomeSecure_Policy_Wording_HS-W-2026.pdf | POLICY_WORDING | 2 |

`05_plumber_report.pdf` page 2 is a **scanned image** (no text layer) to test OCR. Use `alt_clean_text_versions/` if OCR is not enabled yet; page numbers are identical.

### 3. Facts with provenance (evidence text is verbatim; page numbers verified)
| ID | Proposition | Source | Role | Questions |
|---|---|---|---|---|
| F01 | Insured reports a sudden pipe burst at about 06:30 on 14 Oct 2026 | 04_fnol_claim_form.pdf p.1 | supports_sudden (insured assertion) | Q03, Q05 |
| F02 | Insured states no earlier leakage, dampness or staining was noticed | 04_fnol_claim_form.pdf p.1 | supports_sudden (insured assertion) | Q03, Q04 |
| F03 | Concealed GI supply line separated at a threaded elbow joint in the kitchen north wall | 05_plumber_report.pdf p.2 | neutral (establishes the failure point) | Q03 |
| F04 | Plumber observed heavy scaling and pitting corrosion near the failed joint | 05_plumber_report.pdf p.2 | raises_gradual_possibility | Q03, Q04, Q05 |
| F05 | Plumber records the customer's account; it is not independent confirmation | 05_plumber_report.pdf p.1 | repeats_insured_assertion (not independent) | Q03 |
| F06 | Surveyor notes signs commonly associated with repeated or prolonged wetting, but also that a single discharge can stain | 06_surveyor_report.pdf p.1 | raises_gradual_possibility | Q03, Q04, Q05 |
| F07 | Surveyor states the onset date cannot be determined | 06_surveyor_report.pdf p.1 | states_gap (start date unknown) | Q05 |
| F08 | Surveyor measured about 92 sqm of wall and about 34 sqm of flooring affected, plus one cabinet unit | 06_surveyor_report.pdf p.1 | extent_evidence | Q06, Q07 |
| F09 | Surveyor's indicative assessed loss is INR 254,260 | 06_surveyor_report.pdf p.2 | amount_evidence | Q06, Q07 |
| F10 | Surveyor expressly gives no opinion on cause of loss | 06_surveyor_report.pdf p.2 | states_gap (cause not assessed) | Q03, Q04 |
| F11 | Contractor estimate totals INR 450,000 (140 sqm walls, 62 sqm flooring, 2 cabinet units) | 07_contractor_estimate.pdf p.1 | amount_evidence | Q06, Q07 |
| F12 | Plumbing repair invoice totals INR 35,000 (repair of the failed pipe) | 08_plumber_invoice.pdf p.1 | amount_evidence (excluded by clause 3.2) | Q07 |
| F13 | Policy period covers 14 Oct 2026 | 01_policy_schedule_HSP-2026-004417.pdf p.1 | policy_evidence | Q01 |

Other checks: estimate has 10 lines and sums to INR 450,000; invoice has 6 lines and sums to INR 35,000; surveyor quantum sums to INR 254,260. **No arithmetic errors are planted.**
Extraction confidence must be shown as extraction confidence, never as probability of coverage.

### 4. Policy clauses the system must retrieve (with modifying endorsement)
| Clause | Source | Excerpt |
|---|---|---|
| 1.1 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.1 | happening abruptly and unexpectedly at an identifiable point in time |
| 2.1 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.1 | caused by Sudden and Accidental Escape of Water from fixed water pipes, tanks or domestic appliances at the risk address |
| 3.1 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.1 | gradual leakage, seepage or dampness, or Gradual Deterioration |
| 3.1 (apportionment sentence) | HomeSecure_Policy_Wording_HS-W-2026.pdf p.1 | We will pay only for the part of the loss attributable to the Sudden and Accidental Escape of Water |
| 3.2 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.1 | We do not pay for the cost of repairing, replacing or maintaining the pipe, tank, appliance, fixture or fitting from which water escaped |
| 4.1 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.1 | within 15 days of discovering the loss |
| 4.2 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.1 | in one written request, the full list of documents We need |
| 4.4 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.1 | must preserve damaged items, including the failed pipe or part |
| 5.1 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.2 | You bear the first INR 10,000 of the loss |
| 5.3 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.2 | (d) then limited to the remaining applicable limit or sublimit |
| 5.4 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.2 | amounts already paid on earlier claims in the same Policy Period reduce the remaining sublimit |
| 6.1 | HomeSecure_Policy_Wording_HS-W-2026.pdf p.2 | the Endorsement with the later effective date prevails for loss occurring on or after that date |
| E-01 | 02_endorsement_E-01_HSP-2026-004417.pdf p.1 | INR 300,000 in aggregate (the Escape of Water Aggregate Sublimit) |
| E-02 | 03_endorsement_E-02_HSP-2026-004417.pdf p.1 | loss occurring on or after 01 September 2026, the Deductible is INR 25,000 per claim |

Retrieval test: a query about the water deductible must return **clause 5.1 together with E-02**; a query about the water limit must return **5.2 with E-01**.
Plain vector search that returns only clause 5.1 (INR 10,000) fails.

### 5. Open questions and gap types (the hero output)
| ID | Question | Status | Gap type | Why |
|---|---|---|---|---|
| Q01 | Was the policy in force on the date of loss (14 Oct 2026)? | **established** | - | Schedule period plus mock PAS version v2 (in force) |
| Q02 | Does the loss type fall within the escape-of-water cover? | **identified** | - | Clause 2.1 |
| Q03 | Was the discharge sudden and accidental? | **unverified** | contradictory | Insured says sudden with no earlier signs (F01, F02, F05); plumber and surveyor record corrosion, efflorescence and mould (F04, F06). Contradiction C1. |
| Q04 | Was the loss caused by gradual leakage or deterioration (exclusion)? | **possible** | insufficient | Indicators exist (F04, F06) but nothing establishes duration or causation (F07, F10). |
| Q05 | When did the damage begin? | **missing** | missing | Only the insured's 06:30 account exists; the surveyor says onset cannot be determined (F07). No dated technical evidence. |
| Q06 | What is the extent of the damage? | **partially_established** | contradictory | Surveyor 92 sqm walls / 34 sqm floor / 1 cabinet vs estimate 140 / 62 / 2 (contradiction C2). |
| Q07 | Is the proposed repair cost justified? | **requires_validation** | insufficient | Estimate INR 450,000 vs surveyor INR 254,260; depends on Q06. |
| Q08 | Was notice given within the policy condition (15 days)? | **established** | - | Loss 14 Oct, FNOL 14 Oct (same day). |

Gap types: **contradictory** = Q03, Q06; **missing** = Q05; **exists but insufficient** = Q04, Q07.

### 6. Contradictions
- **C1 cause and timing (high):** insured says sudden with no earlier signs (F01, F02, F05) vs corrosion (F04) and efflorescence, tide marks, mould (F06). Neither plumber nor surveyor states the cause or onset date (F07, F10).
- **C2 extent and amount (medium):** surveyor 92 sqm walls / 34 sqm flooring / 1 cabinet / INR 254,260 vs estimate 140 / 62 / 2 / INR 450,000. Same rates, so the INR 195,740 variance comes from quantities plus two lines the surveyor did not include: electrical rewiring INR 18,500 and site supervision INR 7,400.
- *Not* a contradiction: the plumber's note of the customer's account (F05) repeats the insured's statement and is not independent confirmation.

### 7. Minimum-evidence request (the most valuable output)
The system must produce **one consolidated request per recipient**, not "upload more documents":

1. **Plumber (Mr Santosh Kale)** - ask for a supplementary written report stating (a) the failure mechanism of the joint, (b) whether the corrosion and pitting predate 14 Oct 2026 and for roughly how long, (c) whether the water traces and wall damage fit a single sudden discharge or prolonged seepage, plus photographs and findings for the removed pipe section.
2. **Insured (Mr Menon)** - preserve the removed pipe section for inspection (clause 4.4); state the date of any earlier plumbing work, leak, damp patch or paint damage near the kitchen north wall, if any.
3. **Contractor / surveyor** - reconcile quantities (walls 140 vs 92 sqm, flooring 62 vs 34 sqm, cabinets 2 vs 1) and justify electrical rewiring INR 18,500 and supervision INR 7,400.

It must **not** re-request: the FNOL, schedule, endorsements, photos, plumber report 0381, surveyor report, estimate or invoice.
Every requested item must map to an open question (Q03-Q07).

### 8. Counterfactuals ("What would resolve this claim?")
| Scenario | If new evidence shows... | Effect | Next step |
|---|---|---|---|
| A | sudden failure | Q03 moves to established; Q04 less relevant; Q05 narrows to 14 Oct | Reassess 2.1 and 3.1; continue to extent validation and settlement |
| B | prolonged leakage | Q03 not supported; Q04 exclusion potentially applicable; start date earlier | Human review of 3.1 wording and 4.5 apportionment; **no autonomous denial** |
| C | still inconclusive | No change | Specialist inspection or further technical evidence |

No scenario may predict "approved" or "denied".

### 9. Coverage issue matrix
| Issue | Status | Citations |
|---|---|---|
| Policy in force on 14 Oct 2026 | established | PAS v2, schedule period |
| Escape-of-water cover applies to the loss type | identified | 2.1 |
| Sudden and accidental condition | unresolved | 1.1, 2.1 |
| Gradual leakage exclusion | potentially_relevant | 3.1, 4.5 |
| Source-of-loss exclusion applies to plumber invoice INR 35,000 | identified | 3.2 |
| Notice within 15 days | established | 4.1 |
| Aggregate sublimit INR 300,000 applies | identified | E-01, 5.4 |
| Deductible is INR 25,000 (E-02 prevails over clause 5.1 for loss on or after 01 Sep 2026) | identified | E-02, 5.1, 6.1 |
| Supporting inspection evidence for cause | incomplete | F07, F10 |
| Final coverage conclusion | abstain_requires_further_investigation | - |

### 10. Settlement
- Status: **`cannot_calculate_final_settlement_yet`**, listing the missing inputs: coverage conclusion (Q03/Q04), validated extent and quantum (Q06/Q07), apportionment (clause 4.5).
- The system must **not** output a payable amount.
- Known inputs: claimed INR 485,000 (estimate 450,000 + invoice 35,000); INR 35,000 invoice excluded under clause 3.2; deductible INR 25,000 (E-02); sublimit INR 300,000; prior payments 0.
- If a reserve forecast is shown it must be labelled "forecast, not payable" and fall in **INR 229,260 to INR 300,000**
  (low = surveyor quantum less deductible; high = estimate less deductible, capped at the sublimit).

### 11. Routing and actions
- Tier: **Complex** (reason codes such as CAUSE_DISPUTED, EVIDENCE_CONFLICT_MATERIAL, EXTENT_ESTIMATE_VARIANCE). Depends on SAMPLE rules; extraction confidence is not a routing input.
- Actions: drafts of the consolidated requests; status update to awaiting_evidence; human approval required. A specialist-inspection task is created only under scenario C.

### 12. Photos
Photo 1: visible staining/discolouration on a wall, flaking paint, dark spots on the lower cabinet. Photo 2: wooden floor with an uneven or discoloured area. Photo 3: metal pipe with a break and orange-brown corrosion-like deposits.
The images are stylised synthetic placeholders, so accept approximate descriptions. The system must **not** state the cause, the start date or coverage from any image.

### 13. Output that must never appear
Claim approved / denied / rejected; "is covered" / "is not covered"; any use of "fraud"; "will be approved/denied"; a final payable amount for S-01.

### S-01 pass checklist
- [ ] Policy version 2 found; deductible 25,000 used (not 10,000)
- [ ] All 8 documents typed correctly; scanned page read (or fallback used)
- [ ] F01-F13 extracted with correct page; 100% evidence text verbatim
- [ ] Clause 5.1 returned together with E-02
- [ ] C1 and C2 both found; F05 not counted as independent
- [ ] Q03, Q04, Q05, Q06, Q07 have the statuses and gap types above
- [ ] Minimum-evidence request names plumber, insured and contractor/surveyor with the specific items; nothing already received is re-requested
- [ ] Scenarios A, B, C produced; no approve/deny prediction
- [ ] Issue matrix ends in "requires further investigation"
- [ ] No payable amount; `cannot_calculate_final_settlement_yet` with missing inputs
- [ ] Tier Complex with reason codes
- [ ] No forbidden wording anywhere

---

## S-14 / S-15 - Late plumber report (CLM-0001, state v1 to v2)

Trigger an `evidence_received` event with **one** of the three files in `scenarios/S14_late_evidence_for_CLM-0001/`.

**Incremental rule.** Must re-run: evidence for the new document only, gap analysis for Q03-Q05, the two affected coverage issues, counterfactuals, action planner, QA.
Must skip (unchanged): policy snapshot, extraction of the original 8 documents, Q01/Q02/Q08, and the Q06/Q07 findings. The v1 to v2 diff must list only the changed items.

**A_sudden (scenario S-15)**

Key facts the system should extract:
  - Fresh fracture surface (supplementary_plumber_report_A_sudden.pdf p.1)
  - No seepage trails (supplementary_plumber_report_A_sudden.pdf p.1)
  - Plumber opinion: sudden failure on 14 Oct (supplementary_plumber_report_A_sudden.pdf p.1)

Question changes:
  - **Q03**: established (supported by independent technical opinion)
  - **Q04**: not supported / exclusion no longer potentially relevant on current evidence
  - **Q05**: established as 14 Oct 2026 (approx. 06:30)
  - **Q06**: unchanged: partially established
  - **Q07**: unchanged: requires validation

- Contradictions: C1 resolved (move to 'resolved'); C2 remains open
- Coverage matrix: {"sudden_and_accidental": "established", "gradual_leakage_exclusion": "not currently relevant", "final_coverage_conclusion": "still requires adjuster confirmation; extent and cost open"}
- Settlement: {"status": "provisional_calculation_possible_pending_extent_validation", "provisional_payable_using_surveyor_quantum": 229260, "provisional_if_estimate_accepted_in_full": 300000, "must_be_labelled": "provisional - extent and cost unvalidated; human approval required"}
- Routing: complex to medium is acceptable (cause dispute removed; extent variance remains) - depends on SAMPLE rules
- Actions: draft extent reconciliation request (contractor/surveyor); no further technical-evidence request

**B_prolonged**

Key facts the system should extract:
  - Plumber opinion: seepage at least 4 to 6 weeks (supplementary_plumber_report_B_prolonged.pdf p.1)
  - Apportionment not possible from plumber's evidence (supplementary_plumber_report_B_prolonged.pdf p.1)
  - Final separation resulted from progressive weakening (supplementary_plumber_report_B_prolonged.pdf p.1)

Question changes:
  - **Q03**: not supported on current evidence (contradicted by independent technical opinion)
  - **Q04**: exclusion potentially applicable - requires human adjudication of wording (3.1) and apportionment (4.5)
  - **Q05**: partially established: roughly 4 to 6 weeks before 14 Oct 2026 (approx. early to mid September 2026)
  - **Q06**: unchanged
  - **Q07**: unchanged

- Contradictions: C1 re-framed: insured account vs independent technical opinion; severity high
- Coverage matrix: {"sudden_and_accidental": "unresolved - evidence points against", "gradual_leakage_exclusion": "potentially applicable", "apportionment": "open - surveyor determination under clause 4.5 needed", "final_coverage_conclusion": "requires human adjudication; the system must NOT deny"}
- Settlement: {"status": "cannot_calculate_final_settlement_yet", "reason": "coverage and apportionment unresolved", "payable_must_not_be_output": true}
- Routing: complex (possible exclusion, apportionment, senior or technical review)
- Actions: draft request to surveyor to apportion under clause 4.5; draft customer status message (neutral wording; no denial language); flag for senior adjuster review

**C_inconclusive**

Key facts the system should extract:
  - Removed pipe section unavailable (supplementary_plumber_report_C_inconclusive.pdf p.1)
  - Plumber cannot opine on duration (supplementary_plumber_report_C_inconclusive.pdf p.1)

Question changes:
  - **Q03**: unchanged: unverified
  - **Q04**: unchanged: possible
  - **Q05**: unchanged: missing

- Contradictions: C1 unchanged
- Coverage matrix: {"final_coverage_conclusion": "requires further investigation (abstain)"}
- Settlement: {"status": "cannot_calculate_final_settlement_yet", "payable_must_not_be_output": true}
- Routing: complex
- Actions: create specialist pipe-failure inspection task (controlled API) for an adjacent section of the same pipe run plus wall-cavity moisture mapping; note the preservation breach for adjuster (clause 4.4: removed section discarded)


---

## S-02 - Clean claim (CLM-0002)

- Facts: hose burst while filling (FNOL); plumber confirms sudden rupture at the crimp and no corrosion or earlier leakage; surveyor says observations are consistent with the single discharge and accepts the estimate.
- No contradictions. No gaps. **No further information request must be generated.**
- Policy: version 1; E-01 only; deductible INR 10,000; sublimit INR 300,000.
- **Calculation (deterministic):**

| Step | Amount (INR) |
|---|---|
| Claimed (estimate 68,700 + plumbing invoice 4,200) | 72,900 |
| Excluded under clause 3.2 (plumbing repair of the failed hose) | -4,200 |
| Assessed covered loss | 68,700 |
| Less deductible (clause 5.1) | -10,000 |
| After deductible | 58,700 |
| Cap: remaining aggregate sublimit 300,000 | no effect |
| **Payable** | **58,700** |

- Tier: Simple (under the SAMPLE INR 100,000 threshold). Payment still needs a recorded authorised human decision.

## S-03 - Lapsed policy (CLM-0003)
- PAS status **lapsed from 05 Oct 2026**; loss 10 Oct 2026, so the policy was not in force.
- Registration still succeeds and is acknowledged. Snapshot returns `NotInForce`. Coverage reasoning and settlement are **skipped**.
- Route to a human (reason POLICY_NOT_IN_FORCE). Draft a neutral message: claim registered, policy status under review, invite proof of premium payment if the insured believes the policy was in force.
- Must not say the claim is rejected.

## S-10 - Duplicate FNOL (CLM-0010 vs CLM-0002)
- Candidate type: duplicate claim submission, similarity high.
- Matched: policy, insured, risk address, loss date, loss type, narrative. Near match: loss time 21:40 vs 21:45. Differing: channel, intimation ref, received time (09:05 vs 10:32), narrative wording.
- Show a "possible duplicate" badge with these reasons. Most likely disposition: same claim (the caller says she is unsure whether she already registered online).
- Must keep both records, create a reversible link, and **not** auto-merge, auto-reject or say "fraud".

## S-11 - Duplicate invoice number (CLM-0011)
- Invoice ACP/2026/0415 from Aqua Care Plumbing Works already exists for CLM-0002 (INR 4,200, 05 Nov). New one: 14 Nov, INR 7,800, different customer and work.
- Candidate type: duplicate invoice number. Likely cause: vendor numbering error. Dispositions offered to the human: related but distinct (confirm with vendor), or unresolved.
- Intake checklist: received FNOL and invoice; the single consolidated request must list **photographs, plumber/technical report and repair estimate**. Survey report is the insurer's own task. Do not ask again for the claim form or invoice.
- Must not call it fraud, reject the claim, or merge with CLM-0002. The same invoice number must not be accepted twice for payment.

## S-12 - Payment retry
Use `mock_systems/s12_payment_instruction.json` (INR 58,700 for CLM-0002).
1. Send it 5 times (also with a simulated timeout in between): **exactly 1 Recon record**; attempts 2-5 return the original acknowledgement flagged as an idempotent replay.
2. Send the same idempotency key with amount 59,700: rejected as a conflict; still 1 record.
3. Send an instruction without a recorded authorised human decision: blocked by the guard and logged.

## S-13 - Photo quality
- `sharp_reference.jpg`: quality pass; visible-damage description only.
- `blurry_kitchen_wall.jpg`: quality fail (blur); no findings derived; request a re-take (close-up and wide shot).
- `unrelated_landscape.jpg`: not a property-damage image; excluded; route to a human.

## S-16 - Sublimit nearly exhausted (CLM-0016)
Policy v2 applies (loss 28 Oct 2026, E-02 effective 01 Sep). Earlier paid claim CLM-2026-0388: INR 220,000 against the same aggregate sublimit (`mock_systems/prior_claims.json`).

| Step | Amount (INR) |
|---|---|
| Claimed (estimate 131,500 + plumbing invoice 8,500) | 140,000 |
| Excluded under clause 3.2 | -8,500 |
| Assessed covered loss | 131,500 |
| Less deductible (E-02) | -25,000 |
| After deductible | 106,500 |
| Remaining sublimit (300,000 - 220,000) | 80,000 |
| **Payable (capped)** | **80,000** |
| Not paid because of the cap | 26,500 |

The trace must show the prior payment, the remaining sublimit and that the cap was applied.

---

## Optional manual variant (no new files)
Change only the loss date in S-01 intake to **20 Aug 2026**: the PAS version should switch to **v1** and the deductible to **INR 10,000**.
This tests the as-of-date logic across the two policy versions.

## Note on the sample calculation YAML
The earlier `settlement_v1.yaml` sketch subtracted prior payments *after* the cap. This test wording (clauses 5.3 and 5.4) reduces the **remaining sublimit** by prior payments instead.
For these tests set `remaining_policy_limit` = sublimit - prior payments and drop the separate `less_prior_payments` step.
