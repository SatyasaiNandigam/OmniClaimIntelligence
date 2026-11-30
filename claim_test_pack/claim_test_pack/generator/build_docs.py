"""Write README.md, EXPECTED_ANSWERS.md and scenario_manifest.json into the pack. Usage: python build_docs.py <pack_dir>"""
import json
import os
import sys

OUT = sys.argv[1]
S01 = json.load(open(os.path.join(OUT, "expected", "S01_CLM-0001.json")))
S14 = json.load(open(os.path.join(OUT, "expected", "S14_S15_late_evidence.json")))


def short(p):
    return os.path.basename(p)


# ------------------------------------------------------------------ fact table
fact_rows = "\n".join("| %s | %s | %s p.%s | %s | %s |" % (
    f["fact_id"], f["proposition"], short(f["source_file"]), f["page"], f["role"], ", ".join(f["related_questions"]))
    for f in S01["expected_facts"])
q_rows = "\n".join("| %s | %s | **%s** | %s | %s |" % (q["id"], q["text"], q["status"], q["gap_type"] or "-", q["basis"]) for q in S01["open_questions"])
cov_rows = "\n".join("| %s | %s | %s |" % (c["issue"], c["status"], ", ".join(c["citations"]) or "-") for c in S01["coverage_issue_matrix"])
clause_rows = "\n".join("| %s | %s p.%s | %s |" % (c["clause"], short(c["source_file"]), c["page"], c["text_excerpt"]) for c in S01["policy_clauses_expected"])


def variant_block(name, v):
    facts = "\n".join("  - %s (%s p.%s)" % (f["proposition"], short(f["source_file"]), f["page"]) for f in v["key_facts"])
    qc = "\n".join("  - **%s**: %s" % (k, val) for k, val in v["question_changes"].items())
    return "**%s**\n\nKey facts the system should extract:\n%s\n\nQuestion changes:\n%s\n\n- Contradictions: %s\n- Coverage matrix: %s\n- Settlement: %s\n- Routing: %s\n- Actions: %s\n" % (
        name, facts, qc, v["contradictions"], json.dumps(v["coverage_matrix"]), json.dumps(v["settlement"]),
        v.get("routing", "-"), "; ".join(v["actions"]))


variants = "\n".join(variant_block(k, v) for k, v in S14["variants"].items())

ANS = f"""# Expected Answers - Property Water Damage Test Pack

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
""" + "\n".join("| %s | %s | %s |" % (short(d["file"]), d["expected_type"], d["page_count"]) for d in S01["documents"]) + f"""

`05_plumber_report.pdf` page 2 is a **scanned image** (no text layer) to test OCR. Use `alt_clean_text_versions/` if OCR is not enabled yet; page numbers are identical.

### 3. Facts with provenance (evidence text is verbatim; page numbers verified)
| ID | Proposition | Source | Role | Questions |
|---|---|---|---|---|
{fact_rows}

Other checks: estimate has 10 lines and sums to INR 450,000; invoice has 6 lines and sums to INR 35,000; surveyor quantum sums to INR 254,260. **No arithmetic errors are planted.**
Extraction confidence must be shown as extraction confidence, never as probability of coverage.

### 4. Policy clauses the system must retrieve (with modifying endorsement)
| Clause | Source | Excerpt |
|---|---|---|
{clause_rows}

Retrieval test: a query about the water deductible must return **clause 5.1 together with E-02**; a query about the water limit must return **5.2 with E-01**.
Plain vector search that returns only clause 5.1 (INR 10,000) fails.

### 5. Open questions and gap types (the hero output)
| ID | Question | Status | Gap type | Why |
|---|---|---|---|---|
{q_rows}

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
{cov_rows}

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

{variants}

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
"""

open(os.path.join(OUT, "EXPECTED_ANSWERS.md"), "w").write(ANS)

README = """# Claim Test Pack - Property Water Damage (SYNTHETIC)

Everything here is **synthetic**: fictitious insurer, people, firms, licences and addresses. Every PDF page carries a "SYNTHETIC DOCUMENT" footer.
Built for the Insurance Claim Resolution Control Tower prototype (see `BUILD_PLAN.md`).

## Folder map
```
00_common/                 shared policy wording form (HS-W-2026): ingest once for policy decomposition
scenarios/                 one folder per scenario (PDFs + photos)
alt_clean_text_versions/   text-layer copy of the one scanned page (fallback if OCR is not ready)
mock_systems/              pas_mock_db.json, prior_claims.json, invoice_registry.json, s12_payment_instruction.json
expected/                  machine-readable answer keys (one JSON per scenario)
EXPECTED_ANSWERS.md        human-readable answers and pass checklists  <-- start here
scenario_manifest.json     scenario -> files -> answer key mapping for your eval harness
generator/                 scripts that regenerate everything (bash build_all.sh <out_dir>)
```

## Suggested order of testing
1. **Smoke test:** S-02 (clean claim) end to end. Expected payable INR 58,700.
2. **Hero case:** S-01. Compare against the S-01 pass checklist.
3. **Incremental run:** after S-01, send one S-14 variant (B first, then re-run from the S-01 state with A or C).
4. **Edge cases:** S-03, S-16, then S-10 and S-11 (duplicates), S-12 (retry), S-13 (photos).

## Feeding the files
- Wire `mock_systems/*.json` into your mock PAS, Claims and Recon adapters (the `"mock": true` flag is deliberate).
- Each scenario folder contains the documents a claimant and insurer would hold at that point. Files are numbered by arrival order within the folder.
- `scenario_manifest.json` lists the files per scenario so a script can upload them and then diff your output against `expected/<scenario>.json`.

## Honest limitations
- **Photos are stylised, procedurally drawn placeholders**, not real photographs. They exercise upload, quality checks and the "describe only visible things" rule, not real damage recognition. Replace with licensed real photos for a meaningful vision test.
- Policy wording, endorsements, routing thresholds and calculation order are **SAMPLE** inventions, not insurer policy. Statutory or product rules are not modelled.
- The scenario set is small and clean by design (8 scenarios). It does not include handwriting, foreign currency or planted arithmetic errors; add those next.
- Expected answers represent one reasonable reading of the sample wording. If your domain reviewer disagrees on a status, change the generator data and regenerate rather than editing PDFs by hand.
"""
open(os.path.join(OUT, "README.md"), "w").write(README)

# ------------------------------------------------------------------ manifest
files = json.load(open(os.path.join(OUT, "_files.json")))


def scen_files(prefix):
    return sorted(v for k, v in files.items() if k.startswith(prefix))


manifest = {"note": "SYNTHETIC test pack", "common": ["00_common/HomeSecure_Policy_Wording_HS-W-2026.pdf"],
            "mock_systems": sorted(os.listdir(os.path.join(OUT, "mock_systems"))), "scenarios": []}
rows = [("S-01", "CLM-0001", "S01.", "S01_CLM-0001.json", "scenarios/S01_CLM-0001_running_example"),
        ("S-14/S-15", "CLM-0001", "S14.", "S14_S15_late_evidence.json", "scenarios/S14_late_evidence_for_CLM-0001"),
        ("S-02", "CLM-0002", "S02.", "S02_CLM-0002.json", "scenarios/S02_CLM-0002_clean_claim"),
        ("S-03", "CLM-0003", "S03.", "S03_CLM-0003.json", "scenarios/S03_CLM-0003_lapsed_policy"),
        ("S-10", "CLM-0010", "S10.", "S10_CLM-0010.json", "scenarios/S10_CLM-0010_duplicate_fnol_of_CLM-0002"),
        ("S-11", "CLM-0011", "S11.", "S11_CLM-0011.json", "scenarios/S11_CLM-0011_duplicate_invoice_number"),
        ("S-16", "CLM-0016", "S16.", "S16_CLM-0016.json", "scenarios/S16_CLM-0016_sublimit_nearly_exhausted"),
        ("S-13", None, "S13.", "S13_image_quality.json", "scenarios/S13_image_quality_extras_for_CLM-0001")]
for sid, cid, pref, ans, folder in rows:
    allf = []
    for r, _, fs in os.walk(os.path.join(OUT, folder)):
        for fn in sorted(fs):
            allf.append(os.path.relpath(os.path.join(r, fn), OUT))
    manifest["scenarios"].append({"scenario_id": sid, "claim_id": cid, "folder": folder, "files": sorted(allf), "expected": "expected/" + ans})
manifest["scenarios"].append({"scenario_id": "S-12", "claim_id": "CLM-0002", "folder": "mock_systems",
                              "files": ["mock_systems/s12_payment_instruction.json"], "expected": "expected/S12_payment_retry.json"})
json.dump(manifest, open(os.path.join(OUT, "scenario_manifest.json"), "w"), indent=2)
print("docs written")
