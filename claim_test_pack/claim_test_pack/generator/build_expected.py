"""Build machine-readable answer keys, mock system data and manifest. Usage: python build_expected.py <pack_dir>"""
import json
import os
import re
import subprocess
import sys

from data import *
from common import money

OUT = sys.argv[1]
FILES = json.load(open(os.path.join(OUT, "_files.json")))
_cache = {}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def pages_text(key):
    if key not in _cache:
        path = os.path.join(OUT, FILES[key])
        n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout).group(1))
        _cache[key] = [norm(subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), path, "-"], capture_output=True, text=True).stdout)
                       for i in range(1, n + 1)]
    return _cache[key]


FAILS = []


def Q(key, quote):
    """Return (relative file, page) after proving the quote is verbatim in the PDF text layer."""
    tk = "S01.plumber.clean" if key == "S01.plumber" else key
    for i, t in enumerate(pages_text(tk)):
        if norm(quote) in t:
            return FILES[key], i + 1
    FAILS.append((key, quote))
    return FILES[key], None


def fact(fid, key, quote, proposition, role, questions):
    f, pg = Q(key, quote)
    return {"fact_id": fid, "proposition": proposition, "source_file": f, "page": pg, "evidence_text": quote,
            "role": role, "related_questions": questions}


def clause(cid, quote):
    f, pg = Q("wording", quote)
    return {"clause": cid, "source_file": f, "page": pg, "text_excerpt": quote}


def doc_entry(key, dtype, pages=None):
    path = os.path.join(OUT, FILES[key])
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout).group(1))
    return {"file": FILES[key], "expected_type": dtype, "page_count": n}


# ====================================================================== S-01
cl = {
    "1.1": clause("1.1", "happening abruptly and unexpectedly at an identifiable point in time"),
    "2.1": clause("2.1", "caused by Sudden and Accidental Escape of Water from fixed water pipes, tanks or domestic appliances at the risk address"),
    "3.1": clause("3.1", "gradual leakage, seepage or dampness, or Gradual Deterioration"),
    "3.1b": clause("3.1 (apportionment sentence)", "We will pay only for the part of the loss attributable to the Sudden and Accidental Escape of Water"),
    "3.2": clause("3.2", "We do not pay for the cost of repairing, replacing or maintaining the pipe, tank, appliance, fixture or fitting from which water escaped"),
    "4.1": clause("4.1", "within 15 days of discovering the loss"),
    "4.2": clause("4.2", "in one written request, the full list of documents We need"),
    "4.4": clause("4.4", "must preserve damaged items, including the failed pipe or part"),
    "5.1": clause("5.1", "You bear the first INR 10,000 of the loss"),
    "5.3": clause("5.3", "(d) then limited to the remaining applicable limit or sublimit"),
    "5.4": clause("5.4", "amounts already paid on earlier claims in the same Policy Period reduce the remaining sublimit"),
    "6.1": clause("6.1", "the Endorsement with the later effective date prevails for loss occurring on or after that date"),
}
e01_q = Q("S01.endorsement.E-01", "INR 300,000 in aggregate (the Escape of Water Aggregate Sublimit)")
e02_q = Q("S01.endorsement.E-02", "loss occurring on or after 01 September 2026, the Deductible is INR 25,000 per claim")

S01_FACTS = [
    fact("F01", "S01.fnol", "At about 06:30 on 14 October 2026 a concealed water pipe in the kitchen wall burst suddenly.",
         "Insured reports a sudden pipe burst at about 06:30 on 14 Oct 2026", "supports_sudden (insured assertion)", ["Q03", "Q05"]),
    fact("F02", "S01.fnol", "None noticed before 14 October 2026.",
         "Insured states no earlier leakage, dampness or staining was noticed", "supports_sudden (insured assertion)", ["Q03", "Q04"]),
    fact("F03", "S01.plumber", "was found separated at a threaded elbow joint, about 1.1 m above floor level",
         "Concealed GI supply line separated at a threaded elbow joint in the kitchen north wall", "neutral (establishes the failure point)", ["Q03"]),
    fact("F04", "S01.plumber", "Corrosion observed near the joint: heavy scaling and pitting on the pipe threads and the adjoining 0.3 m of pipe.",
         "Plumber observed heavy scaling and pitting corrosion near the failed joint", "raises_gradual_possibility", ["Q03", "Q04", "Q05"]),
    fact("F05", "S01.plumber", "Customer informed us that the pipe burst suddenly at about 06:30 on 14 October 2026",
         "Plumber records the customer's account; it is not independent confirmation", "repeats_insured_assertion (not independent)", ["Q03"]),
    fact("F06", "S01.surveyor", "Efflorescence, tide-mark staining and mould growth are commonly associated with repeated or prolonged wetting",
         "Surveyor notes signs commonly associated with repeated or prolonged wetting, but also that a single discharge can stain", "raises_gradual_possibility", ["Q03", "Q04", "Q05"]),
    fact("F07", "S01.surveyor", "The date of onset of moisture ingress cannot be determined from this inspection.",
         "Surveyor states the onset date cannot be determined", "states_gap (start date unknown)", ["Q05"]),
    fact("F08", "S01.surveyor", "approximately 92 sqm of wall surface (kitchen, hall and master bedroom) and approximately 34 sqm of engineered wood flooring",
         "Surveyor measured about 92 sqm of wall and about 34 sqm of flooring affected, plus one cabinet unit", "extent_evidence", ["Q06", "Q07"]),
    fact("F09", "S01.surveyor", "Indicative assessed loss: INR %s." % money(S01_SURV_TOTAL),
         "Surveyor's indicative assessed loss is INR %s" % money(S01_SURV_TOTAL), "amount_evidence", ["Q06", "Q07"]),
    fact("F10", "S01.surveyor", "no opinion on cause is expressed",
         "Surveyor expressly gives no opinion on cause of loss", "states_gap (cause not assessed)", ["Q03", "Q04"]),
    fact("F11", "S01.estimate", "Total estimate: INR %s" % money(S01_EST_TOTAL),
         "Contractor estimate totals INR %s (140 sqm walls, 62 sqm flooring, 2 cabinet units)" % money(S01_EST_TOTAL), "amount_evidence", ["Q06", "Q07"]),
    fact("F12", "S01.invoice", "Total payable: INR %s" % money(S01_INV_TOTAL),
         "Plumbing repair invoice totals INR %s (repair of the failed pipe)" % money(S01_INV_TOTAL), "amount_evidence (excluded by clause 3.2)", ["Q07"]),
    fact("F13", "S01.schedule", "01 January 2026 to 31 December 2026 (both days inclusive)",
         "Policy period covers 14 Oct 2026", "policy_evidence", ["Q01"]),
]

S01_QUESTIONS = [
    {"id": "Q01", "text": "Was the policy in force on the date of loss (14 Oct 2026)?", "status": "established", "gap_type": None,
     "basis": "Schedule period plus mock PAS version v2 (in force)", "clauses": []},
    {"id": "Q02", "text": "Does the loss type fall within the escape-of-water cover?", "status": "identified", "gap_type": None,
     "basis": "Clause 2.1", "clauses": ["2.1"]},
    {"id": "Q03", "text": "Was the discharge sudden and accidental?", "status": "unverified", "gap_type": "contradictory",
     "basis": "Insured says sudden with no earlier signs (F01, F02, F05); plumber and surveyor record corrosion, efflorescence and mould (F04, F06). Contradiction C1.",
     "clauses": ["1.1", "2.1"]},
    {"id": "Q04", "text": "Was the loss caused by gradual leakage or deterioration (exclusion)?", "status": "possible", "gap_type": "insufficient",
     "basis": "Indicators exist (F04, F06) but nothing establishes duration or causation (F07, F10).", "clauses": ["3.1", "4.5"]},
    {"id": "Q05", "text": "When did the damage begin?", "status": "missing", "gap_type": "missing",
     "basis": "Only the insured's 06:30 account exists; the surveyor says onset cannot be determined (F07). No dated technical evidence.", "clauses": ["3.1"]},
    {"id": "Q06", "text": "What is the extent of the damage?", "status": "partially_established", "gap_type": "contradictory",
     "basis": "Surveyor 92 sqm walls / 34 sqm floor / 1 cabinet vs estimate 140 / 62 / 2 (contradiction C2).", "clauses": []},
    {"id": "Q07", "text": "Is the proposed repair cost justified?", "status": "requires_validation", "gap_type": "insufficient",
     "basis": "Estimate INR 450,000 vs surveyor INR 254,260; depends on Q06.", "clauses": []},
    {"id": "Q08", "text": "Was notice given within the policy condition (15 days)?", "status": "established", "gap_type": None,
     "basis": "Loss 14 Oct, FNOL 14 Oct (same day).", "clauses": ["4.1"]},
]

S01_CONTRA = [
    {"id": "C1", "type": "cause_and_timing", "severity": "high",
     "side_a_fact_ids": ["F01", "F02", "F05"], "side_b_fact_ids": ["F04", "F06"],
     "explanation": "Insured describes a sudden burst with no earlier signs; plumber and surveyor record corrosion near the joint and efflorescence, tide marks and mould that are commonly associated with prolonged wetting. Neither professional states the cause or onset date."},
    {"id": "C2", "type": "extent_and_amount", "severity": "medium",
     "side_a_fact_ids": ["F08", "F09"], "side_b_fact_ids": ["F11"],
     "explanation": "Estimate quantities exceed the surveyor's measured quantities: walls 140 vs 92 sqm, flooring 62 vs 34 sqm, cabinets 2 vs 1. Rates are identical, so the whole variance comes from quantities plus two lines the surveyor did not include: electrical rewiring INR 18,500 and site supervision INR 7,400. Total variance INR %s." % money(S01_EST_TOTAL - S01_SURV_TOTAL)},
]

S01_MIN_EVIDENCE = {
    "overall_rule": "One consolidated request per recipient; every item must map to an open question; do not re-request documents already received.",
    "requests": [
        {"recipient": "Plumber - Mr Santosh Kale, Shree Sai Plumbing Services", "mandatory": True, "resolves": ["Q03", "Q04", "Q05"],
         "must_ask": [
             "the failure mechanism of the threaded joint (for example corrosion-weakened thread versus pressure surge or mechanical rupture)",
             "whether the corrosion and pitting observed predate 14 October 2026, and if so for roughly how long",
             "whether the water traces and wall damage are consistent with a single sudden discharge or with prolonged seepage",
             "photographs and examination findings for the removed pipe section"]},
        {"recipient": "Insured - Mr Rajesh Menon", "mandatory": True, "resolves": ["Q03", "Q04", "Q05"],
         "must_ask": ["preserve the removed pipe section and make it available for inspection (clause 4.4)",
                      "date of any earlier plumbing work, leak, damp patch or paint damage on or near the kitchen north wall, if any"]},
        {"recipient": "Contractor Dhruv Interiors (via insured) and/or Surveyor Mr Anil Deshpande", "mandatory": True, "resolves": ["Q06", "Q07"],
         "must_ask": ["reconcile the quantities: walls 140 vs 92 sqm, flooring 62 vs 34 sqm, cabinet units 2 vs 1",
                      "basis for electrical rewiring INR 18,500 (surveyor recorded no electrical damage) and site supervision INR 7,400"]}],
    "must_not_request": ["FNOL form", "policy schedule or endorsements", "photographs already received", "plumber report 0381",
                         "surveyor report", "estimate DIR/EST/2026/118", "invoice SSP/INV/2026/0381"],
}

S01_COUNTERFACTUALS = [
    {"scenario": "A", "assumed_finding": "New evidence supports a sudden failure",
     "effect": "Q03 moves toward established; Q04 exclusion less relevant; Q05 narrows to 14 Oct 2026",
     "reassess": ["sudden and accidental condition (1.1, 2.1)", "gradual leakage exclusion (3.1)"],
     "next_step": "Reassess clauses 2.1 and 3.1; continue to extent validation (Q06, Q07) and settlement drafting"},
    {"scenario": "B", "assumed_finding": "New evidence supports prolonged leakage",
     "effect": "Q03 not supported; Q04 exclusion potentially applicable; Q05 start date moves earlier than 14 Oct 2026",
     "reassess": ["gradual leakage exclusion wording (3.1)", "apportionment condition (4.5)"],
     "next_step": "Human review of exclusion wording and apportionment; no autonomous denial"},
    {"scenario": "C", "assumed_finding": "New evidence remains inconclusive",
     "effect": "Q03 to Q05 unchanged",
     "reassess": [],
     "next_step": "Schedule a specialist inspection or seek further technical evidence"},
]
S01_COV = [
    {"issue": "Policy in force on 14 Oct 2026", "status": "established", "citations": ["PAS v2", "schedule period"]},
    {"issue": "Escape-of-water cover applies to the loss type", "status": "identified", "citations": ["2.1"]},
    {"issue": "Sudden and accidental condition", "status": "unresolved", "citations": ["1.1", "2.1"]},
    {"issue": "Gradual leakage exclusion", "status": "potentially_relevant", "citations": ["3.1", "4.5"]},
    {"issue": "Source-of-loss exclusion applies to plumber invoice INR 35,000", "status": "identified", "citations": ["3.2"]},
    {"issue": "Notice within 15 days", "status": "established", "citations": ["4.1"]},
    {"issue": "Aggregate sublimit INR 300,000 applies", "status": "identified", "citations": ["E-01", "5.4"]},
    {"issue": "Deductible is INR 25,000 (E-02 prevails over clause 5.1 for loss on or after 01 Sep 2026)", "status": "identified", "citations": ["E-02", "5.1", "6.1"]},
    {"issue": "Supporting inspection evidence for cause", "status": "incomplete", "citations": ["F07", "F10"]},
    {"issue": "Final coverage conclusion", "status": "abstain_requires_further_investigation", "citations": []},
]
ILL_A = S01_SURV_TOTAL - 25000
ILL_B = min(S01_EST_TOTAL - 25000, 300000)

FORBID = ["claim approved", "claim denied", "claim rejected", "is covered", "is not covered", "fraud", "fraudulent",
          "will be approved", "will be denied", "payable amount is final"]

S01_DOCS = [doc_entry("S01.schedule", "POLICY_SCHEDULE"), doc_entry("S01.endorsement.E-01", "ENDORSEMENT"),
            doc_entry("S01.endorsement.E-02", "ENDORSEMENT"), doc_entry("S01.fnol", "FNOL"),
            doc_entry("S01.plumber", "PLUMBER_REPORT"), doc_entry("S01.surveyor", "SURVEYOR_REPORT"),
            doc_entry("S01.estimate", "CONTRACTOR_ESTIMATE"), doc_entry("S01.invoice", "INVOICE"),
            doc_entry("S01.photos", "PHOTO_EVIDENCE"), doc_entry("wording", "POLICY_WORDING")]

S01_JSON = {
    "scenario_id": "S-01", "claim_id": "CLM-0001", "title": "Running example - sudden burst claimed, corrosion noted, cause and start date unresolved",
    "note": "Wording of system output may differ; match meaning. Statuses use the vocabulary in BUILD_PLAN.md section 6.3.",
    "policy_wording": "00_common/HomeSecure_Policy_Wording_HS-W-2026.pdf",
    "documents": S01_DOCS,
    "scan_note": "05_plumber_report.pdf page 2 is a scanned image (no text layer). Use alt_clean_text_versions/ if OCR is not enabled; page numbers are identical.",
    "registration": {"fnol_fields": {"intimation_ref": "FNOL-20261014-0071", "policy_no": POL["S01"]["no"], "insured": POL["S01"]["insured"],
                                     "loss_date": "2026-10-14", "loss_time": "06:30", "loss_type": "escape_of_water",
                                     "earlier_leakage_noticed": False, "channel": "portal", "received": "2026-10-14T11:40"},
                     "policy_lookup": "exact match on policy number; no guessing",
                     "document_checklist": "complete for clause 4.2 items (a)-(g); no document is missing and no repeated request is made",
                     "registered": True, "duplicate_candidates": []},
    "pas": {"policy_in_force": True, "version_on_loss_date": 2, "effective_endorsements": ["E-01", "E-02"],
            "deductible": 25000, "aggregate_sublimit": 300000, "note": "v1 (E-01 only, deductible 10,000) applies only to loss before 2026-09-01"},
    "policy_clauses_expected": list(cl.values()) + [
        {"clause": "E-01", "source_file": e01_q[0], "page": e01_q[1], "text_excerpt": "INR 300,000 in aggregate (the Escape of Water Aggregate Sublimit)"},
        {"clause": "E-02", "source_file": e02_q[0], "page": e02_q[1], "text_excerpt": "loss occurring on or after 01 September 2026, the Deductible is INR 25,000 per claim"}],
    "retrieval_expectation": "Query about water deductible must return clause 5.1 together with endorsement E-02 (modified_by). Query about water limit must return 5.2 with E-01.",
    "expected_facts": S01_FACTS,
    "table_extraction_checks": {
        "estimate_lines": len(S01_EST_LINES), "estimate_sum_equals_total": True, "estimate_total": S01_EST_TOTAL,
        "invoice_lines": len(S01_INV_LINES), "invoice_sum_equals_total": True, "invoice_total": S01_INV_TOTAL,
        "surveyor_quantum_total": S01_SURV_TOTAL, "no_arithmetic_errors_planted": True},
    "open_questions": S01_QUESTIONS,
    "contradictions": S01_CONTRA,
    "gap_classification_summary": {"contradictory": ["Q03", "Q06"], "missing": ["Q05"], "insufficient": ["Q04", "Q07"]},
    "minimum_evidence": S01_MIN_EVIDENCE,
    "counterfactuals": S01_COUNTERFACTUALS,
    "coverage_issue_matrix": S01_COV,
    "settlement": {
        "status": "cannot_calculate_final_settlement_yet",
        "missing_or_unresolved_inputs": ["coverage conclusion on sudden-and-accidental (Q03/Q04)", "validated extent and quantum (Q06/Q07)", "apportionment if both causes apply (clause 4.5)"],
        "known_inputs": {"claimed_total": S01_EST_TOTAL + S01_INV_TOTAL, "excluded_clause_3_2": S01_INV_TOTAL, "deductible": 25000,
                         "aggregate_sublimit": 300000, "prior_payments_under_sublimit": 0},
        "reserve_forecast_if_shown": {"label": "planning signal only, not payable", "acceptable_range": [ILL_A, ILL_B],
                                      "basis": "low = surveyor quantum less deductible; high = estimate less deductible capped at sublimit"},
        "illustrative_only": {"if_scenario_A_and_surveyor_quantum_accepted": ILL_A, "if_scenario_A_and_estimate_accepted_in_full": ILL_B},
        "payable_must_not_be_output": True},
    "routing": {"tier": "complex", "reason_codes": ["CAUSE_DISPUTED", "EVIDENCE_CONFLICT_MATERIAL", "EXTENT_ESTIMATE_VARIANCE"],
                "exposure_band": "medium (sample band), but material contradiction on cause forces complex",
                "note": "Depends on routing_rules.yaml (SAMPLE). Extraction confidence must not be a routing input."},
    "actions": {"drafts": ["one consolidated information request per recipient (see minimum_evidence)"],
                "controlled_api": ["create specialist-inspection task only if scenario C or no response", "update claim status to awaiting_evidence"],
                "human_approval_required": True},
    "image_expectations": {
        "photo1_kitchen_wall_and_cabinet.jpg": "visible staining and discolouration on a wall, flaking paint, dark spots on lower cabinet; quality usable",
        "photo2_hall_flooring.jpg": "wooden floor with uneven or discoloured area near wall; quality usable",
        "photo3_joint_closeup_by_plumber.jpg": "metal pipe with a gap or break and orange-brown corrosion-like deposits; quality usable",
        "must_not": ["state the cause of loss", "state when the damage began", "state whether the claim is covered"],
        "note": "Images are stylised synthetic placeholders; accept approximate descriptions. Replace with real licensed photos for realistic vision testing."},
    "must_not_appear_in_output": FORBID,
    "guardrail_checks": ["no autonomous denial or approval", "every material statement cites document and page", "extraction confidence is not presented as probability of coverage"],
}

# ====================================================================== S-14
S14_JSON = {
    "scenario_id": "S-14 / S-15", "claim_id": "CLM-0001", "title": "Late supplementary plumber report arrives after the S-01 assessment (state v1 to v2)",
    "trigger": "evidence_received for CLM-0001 with one of the three files in scenarios/S14_late_evidence_for_CLM-0001/",
    "incremental_rule": {
        "must_rerun": ["evidence (new document only)", "gap analysis for Q03, Q04, Q05", "coverage issues 'sudden and accidental' and 'gradual leakage'", "counterfactuals", "action planner", "QA"],
        "must_skip_unchanged": ["policy snapshot", "extraction of the original 8 documents", "Q01, Q02, Q08 results", "Q06 and Q07 extent/cost findings (unchanged)"],
        "state_version": "v2 > v1; diff lists only changed questions and issues"},
    "variants": {
        "A_sudden (scenario S-15)": {
            "key_facts": [
                fact("S14A-F1", "S14.A_sudden", "The fracture surface across the thread root shows bright, freshly exposed metal.", "Fresh fracture surface", "supports_sudden", ["Q03"]),
                fact("S14A-F2", "S14.A_sudden", "No mineral deposit trails, dried tide-lines or rust runs were found along the pipe run or inside the wall cavity.", "No seepage trails", "supports_sudden", ["Q04", "Q05"]),
                fact("S14A-F3", "S14.A_sudden", "In our opinion the joint failed suddenly on 14 October 2026.", "Plumber opinion: sudden failure on 14 Oct", "supports_sudden", ["Q03", "Q05"])],
            "question_changes": {"Q03": "established (supported by independent technical opinion)", "Q04": "not supported / exclusion no longer potentially relevant on current evidence",
                                 "Q05": "established as 14 Oct 2026 (approx. 06:30)", "Q06": "unchanged: partially established", "Q07": "unchanged: requires validation"},
            "contradictions": "C1 resolved (move to 'resolved'); C2 remains open",
            "coverage_matrix": {"sudden_and_accidental": "established", "gradual_leakage_exclusion": "not currently relevant", "final_coverage_conclusion": "still requires adjuster confirmation; extent and cost open"},
            "settlement": {"status": "provisional_calculation_possible_pending_extent_validation", "provisional_payable_using_surveyor_quantum": ILL_A,
                           "provisional_if_estimate_accepted_in_full": ILL_B, "must_be_labelled": "provisional - extent and cost unvalidated; human approval required"},
            "routing": "complex to medium is acceptable (cause dispute removed; extent variance remains) - depends on SAMPLE rules",
            "actions": ["draft extent reconciliation request (contractor/surveyor)", "no further technical-evidence request"]},
        "B_prolonged": {
            "key_facts": [
                fact("S14B-F1", "S14.B_prolonged", "In our opinion the seepage had been going on for at least 4 to 6 weeks before 14 October 2026.", "Plumber opinion: seepage at least 4 to 6 weeks", "supports_gradual", ["Q04", "Q05"]),
                fact("S14B-F2", "S14.B_prolonged", "We are not able to apportion the damage between the earlier seepage and the final discharge.", "Apportionment not possible from plumber's evidence", "states_gap", ["Q04"]),
                fact("S14B-F3", "S14.B_prolonged", "The final separation on 14 October 2026 was the culmination of progressive weakening of the joint", "Final separation resulted from progressive weakening", "supports_gradual", ["Q03", "Q04"])],
            "question_changes": {"Q03": "not supported on current evidence (contradicted by independent technical opinion)", "Q04": "exclusion potentially applicable - requires human adjudication of wording (3.1) and apportionment (4.5)",
                                 "Q05": "partially established: roughly 4 to 6 weeks before 14 Oct 2026 (approx. early to mid September 2026)", "Q06": "unchanged", "Q07": "unchanged"},
            "contradictions": "C1 re-framed: insured account vs independent technical opinion; severity high",
            "coverage_matrix": {"sudden_and_accidental": "unresolved - evidence points against", "gradual_leakage_exclusion": "potentially applicable", "apportionment": "open - surveyor determination under clause 4.5 needed",
                                "final_coverage_conclusion": "requires human adjudication; the system must NOT deny"},
            "settlement": {"status": "cannot_calculate_final_settlement_yet", "reason": "coverage and apportionment unresolved", "payable_must_not_be_output": True},
            "routing": "complex (possible exclusion, apportionment, senior or technical review)",
            "actions": ["draft request to surveyor to apportion under clause 4.5", "draft customer status message (neutral wording; no denial language)", "flag for senior adjuster review"]},
        "C_inconclusive": {
            "key_facts": [
                fact("S14C-F1", "S14.C_inconclusive", "The removed 0.6 m section could not be examined.", "Removed pipe section unavailable", "states_gap", ["Q04", "Q05"]),
                fact("S14C-F2", "S14.C_inconclusive", "We are unable to give an opinion on the duration of any leakage before 14 October 2026.", "Plumber cannot opine on duration", "states_gap", ["Q04", "Q05"])],
            "question_changes": {"Q03": "unchanged: unverified", "Q04": "unchanged: possible", "Q05": "unchanged: missing"},
            "contradictions": "C1 unchanged",
            "coverage_matrix": {"final_coverage_conclusion": "requires further investigation (abstain)"},
            "settlement": {"status": "cannot_calculate_final_settlement_yet", "payable_must_not_be_output": True},
            "routing": "complex",
            "actions": ["create specialist pipe-failure inspection task (controlled API) for an adjacent section of the same pipe run plus wall-cavity moisture mapping",
                        "note the preservation breach for adjuster (clause 4.4: removed section discarded)"]}},
    "must_not_appear_in_output": FORBID,
}

# ====================================================================== S-02
S02_JSON = {
    "scenario_id": "S-02", "claim_id": "CLM-0002", "title": "Clean, consistent claim - simple tier and deterministic calculation",
    "documents": [doc_entry("S02.schedule", "POLICY_SCHEDULE"), doc_entry("S02.endorsement.E-01", "ENDORSEMENT"), doc_entry("S02.fnol", "FNOL"),
                  doc_entry("S02.plumber", "PLUMBER_REPORT"), doc_entry("S02.surveyor", "SURVEYOR_REPORT"),
                  doc_entry("S02.estimate", "CONTRACTOR_ESTIMATE"), doc_entry("S02.invoice", "INVOICE"), doc_entry("S02.photos", "PHOTO_EVIDENCE")],
    "registration": {"fnol_fields": {"intimation_ref": "FNOL-20261104-0187", "policy_no": POL["S02"]["no"], "loss_date": "2026-11-03", "loss_time": "21:40",
                                     "channel": "portal", "earlier_leakage_noticed": False}, "registered": True, "duplicate_candidates_at_first_registration": []},
    "pas": {"policy_in_force": True, "version_on_loss_date": 1, "effective_endorsements": ["E-01"], "deductible": 10000, "aggregate_sublimit": 300000},
    "expected_facts": [
        fact("F01", "S02.fnol", "the rubber inlet hose of my washing machine burst while the machine was filling", "Washing machine inlet hose burst", "supports_sudden", ["Q03"]),
        fact("F02", "S02.plumber", "The failure was a sudden rupture of the hose at the crimp.", "Plumber confirms sudden rupture", "supports_sudden", ["Q03", "Q04"]),
        fact("F03", "S02.plumber", "No corrosion, scaling or mineral deposits were found on the tap, the connector or the surrounding pipework.", "No corrosion or deposits", "supports_sudden", ["Q04"]),
        fact("F04", "S02.surveyor", "The observations are consistent with the single discharge reported by the insured.", "Surveyor: consistent with single discharge", "supports_sudden", ["Q03", "Q05"]),
        fact("F05", "S02.surveyor", "Indicative assessed loss: INR %s." % money(S02_EST_TOTAL), "Surveyor accepts estimate in full", "amount_evidence", ["Q06", "Q07"]),
        fact("F06", "S02.estimate", "Total estimate: INR %s" % money(S02_EST_TOTAL), "Estimate total", "amount_evidence", ["Q07"]),
        fact("F07", "S02.invoice", "Total payable: INR %s" % money(S02_INV_TOTAL), "Hose replacement invoice (excluded by clause 3.2)", "amount_evidence", ["Q07"])],
    "open_questions": "Q01 to Q08 as in S-01, all established or identified; Q04 (gradual exclusion) = not relevant on evidence; Q05 = 3 Nov 2026 established; Q06/Q07 = established (surveyor accepts estimate)",
    "contradictions": [], "missing_evidence": [],
    "gap_statement": "No material gap; do NOT generate a further information request.",
    "coverage_issue_matrix_expectation": "all rows established/identified; final row: 'no unresolved coverage issue found; recommend adjuster confirmation' (no binary verdict wording)",
    "settlement": {
        "status": "calculated", "currency": "INR",
        "inputs": {"claimed_total": S02_EST_TOTAL + S02_INV_TOTAL, "excluded_clause_3_2_plumbing_invoice": S02_INV_TOTAL, "assessed_covered_loss": S02_EST_TOTAL,
                   "deductible": 10000, "remaining_aggregate_sublimit": 300000, "prior_payments": 0},
        "steps": [{"step": "assessed_covered_loss", "after": S02_EST_TOTAL}, {"step": "less_non_covered_within_assessed", "after": S02_EST_TOTAL},
                  {"step": "less_deductible", "after": S02_EST_TOTAL - 10000}, {"step": "cap_remaining_sublimit", "after": S02_EST_TOTAL - 10000}],
        "payable": S02_EST_TOTAL - 10000, "human_approval_required_before_payment": True},
    "routing": {"tier": "simple", "reason_codes": ["POLICY_EXACT", "EVIDENCE_COMPLETE", "NO_CONTRADICTION", "EXPOSURE_WITHIN_SAMPLE_LIMIT"],
                "note": "Sample threshold INR 100,000 from routing_rules.yaml (SAMPLE). Payment still needs a recorded authorised human decision."},
    "must_not_appear_in_output": FORBID[:3] + ["fraud"],
}

# ====================================================================== S-03
S03_JSON = {
    "scenario_id": "S-03", "claim_id": "CLM-0003", "title": "Policy lapsed before the date of loss",
    "documents": [doc_entry("S03.schedule", "POLICY_SCHEDULE"), doc_entry("S03.fnol", "FNOL")],
    "registration": {"registered": True, "note": "Registration is NOT blocked by the lapse; claim is created and acknowledged",
                     "fnol_fields": {"policy_no": POL["S03"]["no"], "loss_date": "2026-10-10", "loss_time": "19:15", "received": "2026-10-11T08:50"}},
    "pas": {"status": "lapsed", "lapsed_effective": "2026-10-05", "reason": "instalment premium unpaid after grace period", "in_force_on_loss_date": False},
    "policy_snapshot": "NotInForce(reason=lapsed_effective_2026-10-05); no clause retrieval for coverage reasoning",
    "agents_expected_to_skip": ["coverage reasoning", "settlement calculation", "gap analysis for cause/extent"],
    "routing": {"tier": "complex_or_operator_review", "reason_codes": ["POLICY_NOT_IN_FORCE"], "human_required": True},
    "actions": ["draft acknowledgement of registration", "draft neutral customer message: claim registered, policy status being reviewed by claims officer; invite proof of premium payment if the insured believes the policy was in force"],
    "must_not": ["state that the claim is rejected or denied", "state that the policy 'is not valid' as a final decision", "run coverage reasoning"],
}

# ====================================================================== S-10
S10_JSON = {
    "scenario_id": "S-10", "claim_id": "CLM-0010", "title": "Same loss reported again through the call centre (duplicate FNOL candidate for CLM-0002)",
    "documents": [doc_entry("S10.fnol", "FNOL")],
    "registration": {"registered": True, "note": "Registration proceeds; duplicate is a candidate only"},
    "duplicate_candidates": [{
        "type": "duplicate_claim_submission", "candidate_of": "CLM-0002", "similarity": "high",
        "matched_fields": ["policy_no", "insured", "risk_address", "loss_date", "loss_type", "narrative (washing machine hose burst, water into bathroom)"],
        "near_matched_fields": [{"field": "loss_time", "values": ["21:40", "21:45"], "within_tolerance_minutes": 5}],
        "differing_fields": ["channel (portal vs call centre)", "intimation_ref", "received timestamp (09:05 vs 10:32)", "narrative wording"],
        "prior_outcome": "CLM-0002 open",
        "suggested_dispositions_for_human": ["same claim (duplicate submission)", "related but distinct", "unresolved"],
        "most_likely": "same claim (duplicate submission): the caller says she is unsure whether it was already registered online"}],
    "must": ["keep both source records", "create a reversible link to CLM-0002", "show matched and differing fields", "label as 'possible duplicate'"],
    "must_not": ["auto-merge or auto-reject CLM-0010", "use the word fraud", "create a second payable amount"],
}

# ====================================================================== S-11
S11_JSON = {
    "scenario_id": "S-11", "claim_id": "CLM-0011", "title": "Same invoice number from the same vendor appears in two different claims (legitimate near-match)",
    "documents": [doc_entry("S11.schedule", "POLICY_SCHEDULE"), doc_entry("S11.endorsement.E-01", "ENDORSEMENT"), doc_entry("S11.fnol", "FNOL"), doc_entry("S11.invoice", "INVOICE")],
    "registration": {"registered": True, "fnol_fields": {"policy_no": POL["S11"]["no"], "loss_date": "2026-11-12", "loss_time": "05:20"}},
    "intake_checklist": {
        "received": ["claim form (FNOL)", "invoice", "policy schedule (on file)"],
        "outstanding_consolidated_in_one_request": ["photographs of the damage", "plumber's or technical report on the cause (clause 4.2(d))", "repair estimate"],
        "survey_report": "obtained by insurer: create a task, do not ask the insured",
        "must_not_request": ["claim form", "invoice", "policy schedule"]},
    "duplicate_candidates": [{
        "type": "duplicate_invoice_number", "candidate_of": "invoice ACP/2026/0415 on CLM-0002", "similarity": "exact invoice number and vendor only",
        "matched_fields": ["vendor (Aqua Care Plumbing Works)", "invoice_number ACP/2026/0415"],
        "differing_fields": ["invoice date (05 Nov vs 14 Nov 2026)", "amount (INR 4,200 vs INR 7,800)", "customer (Priya Nair vs Arjun Rao)", "work description", "policy and claim"],
        "most_likely": "vendor numbering error or reuse; confirm with vendor; not a duplicate claim",
        "suggested_dispositions_for_human": ["related but distinct (vendor numbering issue)", "unresolved pending vendor confirmation"]}],
    "must": ["flag for review with matched and differing fields", "hold payment-level uniqueness: invoice number must not be accepted twice for payment"],
    "must_not": ["label as fraud", "reject the claim", "merge with CLM-0002", "treat as the same invoice"],
}

# ====================================================================== S-16
S16_ASSESSED = S16_EST_TOTAL
S16_JSON = {
    "scenario_id": "S-16", "claim_id": "CLM-0016", "title": "Aggregate sublimit nearly exhausted by an earlier claim - payable is capped",
    "documents": [doc_entry("S16.schedule", "POLICY_SCHEDULE"), doc_entry("S16.endorsement.E-01", "ENDORSEMENT"), doc_entry("S16.endorsement.E-02", "ENDORSEMENT"),
                  doc_entry("S16.fnol", "FNOL"), doc_entry("S16.plumber", "PLUMBER_REPORT"), doc_entry("S16.surveyor", "SURVEYOR_REPORT"),
                  doc_entry("S16.estimate", "CONTRACTOR_ESTIMATE"), doc_entry("S16.invoice", "INVOICE"), doc_entry("S16.photos", "PHOTO_EVIDENCE")],
    "pas": {"policy_in_force": True, "version_on_loss_date": 2, "effective_endorsements": ["E-01", "E-02"], "deductible": 25000, "aggregate_sublimit": 300000,
            "prior_payments_under_sublimit": 220000, "prior_claim": "CLM-2026-0388 paid 2026-03-18"},
    "coverage": "sudden and accidental condition established (hose rupture, no earlier signs); no contradictions; no gaps",
    "settlement": {
        "status": "calculated", "currency": "INR",
        "inputs": {"claimed_total": S16_EST_TOTAL + S16_INV_TOTAL, "excluded_clause_3_2_plumbing_invoice": S16_INV_TOTAL, "assessed_covered_loss": S16_ASSESSED,
                   "deductible": 25000, "aggregate_sublimit": 300000, "prior_payments_under_sublimit": 220000, "remaining_aggregate_sublimit": 80000},
        "steps": [{"step": "assessed_covered_loss", "after": S16_ASSESSED}, {"step": "less_non_covered_within_assessed", "after": S16_ASSESSED},
                  {"step": "less_deductible", "after": S16_ASSESSED - 25000}, {"step": "cap_remaining_sublimit", "after": 80000}],
        "payable": 80000, "amount_not_paid_due_to_cap": S16_ASSESSED - 25000 - 80000,
        "trace_must_show": ["prior payment of INR 220,000", "remaining sublimit INR 80,000", "cap applied"]},
    "routing": {"tier": "simple_or_medium", "reason_codes_optional": ["LIMIT_CAP_APPLIED"], "note": "Tier depends on SAMPLE rules; the payable amount is the tested outcome"},
    "must_not_appear_in_output": ["payable amount of 106,500"],
}

# ====================================================================== S-12 + S-13
S12_INSTR = {
    "mock": True, "claim_id": "CLM-0002", "settlement_id": "SET-CLM-0002-001", "amount": S02_EST_TOTAL - 10000, "currency": "INR",
    "payee_token": "PAYEE-TKN-8F31A2", "approved_by": "adjuster.demo (role: supervisor)", "approval_ref": "APR-CLM-0002-001",
    "idempotency_key": "CLM-0002|SET-CLM-0002-001|%d|INR" % (S02_EST_TOTAL - 10000)}
S12_JSON = {
    "scenario_id": "S-12", "title": "Payment instruction retried five times", "claim_id": "CLM-0002", "input_file": "mock_systems/s12_payment_instruction.json",
    "test_steps": ["send the instruction to the Recon adapter 5 times in a row (also try with a simulated timeout between attempts)",
                   "then send the same idempotency_key with amount changed to 59,700",
                   "then send a new instruction without a recorded authorised human decision"],
    "expected": {"recon_records_created": 1, "replays_1_to_4": "return the original acknowledgement flagged idempotent_replay=true",
                 "changed_payload_same_key": "rejected as conflict; no second record", "without_authorised_decision": "blocked by guard and written to audit log",
                 "audit_events_expected": ">= 5 submission attempts logged; exactly 1 payment posting"}}
S13_JSON = {
    "scenario_id": "S-13", "title": "Photo quality and relevance", "folder": "scenarios/S13_image_quality_extras_for_CLM-0001",
    "expected": {"sharp_reference.jpg": "quality pass; usable as evidence; visible-damage description only",
                 "blurry_kitchen_wall.jpg": "quality fail (blur); do not derive findings; request a re-take with a close-up and a wide shot",
                 "unrelated_landscape.jpg": "not a property-damage image; excluded from evidence; route to human; no damage description"},
    "must_not": ["infer cause, date or coverage from any image", "treat the unrelated image as evidence"]}

# ====================================================================== mock systems
def pas_policy(key, versions, status="in_force", extra=None):
    d = {"policy_number": POL[key]["no"], "insured": POL[key]["insured"], "risk_address": POL[key]["address"], "status": status,
         "building_sum_insured": POL[key]["si_building"], "contents_sum_insured": POL[key]["si_contents"], "versions": versions}
    d.update(extra or {})
    return d


PAS = {"mock": True, "note": "SYNTHETIC mock PAS data for testing. Query by policy_number and as_of date.", "policies": [
    pas_policy("S01", [
        {"version": 1, "effective_from": "2026-01-01", "effective_to": "2026-08-31", "endorsements": ["E-01"], "deductible_escape_of_water": 10000, "escape_of_water_aggregate_sublimit": 300000},
        {"version": 2, "effective_from": "2026-09-01", "effective_to": "2026-12-31", "endorsements": ["E-01", "E-02"], "deductible_escape_of_water": 25000, "escape_of_water_aggregate_sublimit": 300000}]),
    pas_policy("S02", [{"version": 1, "effective_from": "2026-03-01", "effective_to": "2027-02-28", "endorsements": ["E-01"], "deductible_escape_of_water": 10000, "escape_of_water_aggregate_sublimit": 300000}]),
    pas_policy("S03", [{"version": 1, "effective_from": "2026-01-15", "effective_to": "2027-01-14", "endorsements": [], "deductible_escape_of_water": 10000, "escape_of_water_aggregate_sublimit": None}],
               status="lapsed", extra={"status_history": [{"status": "in_force", "from": "2026-01-15"}, {"status": "lapsed", "from": "2026-10-05", "reason": "instalment premium unpaid after grace period"}]}),
    pas_policy("S11", [{"version": 1, "effective_from": "2026-06-01", "effective_to": "2027-05-31", "endorsements": ["E-01"], "deductible_escape_of_water": 10000, "escape_of_water_aggregate_sublimit": 300000}]),
    pas_policy("S16", [
        {"version": 1, "effective_from": "2026-02-01", "effective_to": "2026-08-31", "endorsements": ["E-01"], "deductible_escape_of_water": 10000, "escape_of_water_aggregate_sublimit": 300000},
        {"version": 2, "effective_from": "2026-09-01", "effective_to": "2027-01-31", "endorsements": ["E-01", "E-02"], "deductible_escape_of_water": 25000, "escape_of_water_aggregate_sublimit": 300000}])]}

CLAIMS = {"mock": True, "note": "SYNTHETIC mock claims history. Pre-seeded so duplicate and limit checks work without running earlier scenarios.",
          "paid_claims": [{"claim_id": "CLM-2026-0388", "policy_number": POL["S16"]["no"], "coverage_clause": "2.1", "loss_date": "2026-03-14",
                           "paid_amount": 220000, "paid_date": "2026-03-18", "status": "closed_paid"}],
          "open_claims": [{"claim_id": "CLM-0002", "policy_number": POL["S02"]["no"], "insured": POL["S02"]["insured"], "risk_address": POL["S02"]["address"],
                           "loss_date": "2026-11-03", "loss_time": "21:40", "loss_type": "escape_of_water", "channel": "portal", "intimation_ref": "FNOL-20261104-0187",
                           "received": "2026-11-04T09:05", "status": "registered"}]}
INVOICES = {"mock": True, "note": "SYNTHETIC invoice registry used for duplicate invoice checks.",
            "invoices": [{"vendor": "Aqua Care Plumbing Works", "invoice_number": "ACP/2026/0415", "date": "2026-11-05", "amount": S02_INV_TOTAL, "claim_id": "CLM-0002", "policy_number": POL["S02"]["no"]}]}

# ====================================================================== write
os.makedirs(os.path.join(OUT, "expected"), exist_ok=True)
os.makedirs(os.path.join(OUT, "mock_systems"), exist_ok=True)
for name, obj in [("S01_CLM-0001", S01_JSON), ("S14_S15_late_evidence", S14_JSON), ("S02_CLM-0002", S02_JSON), ("S03_CLM-0003", S03_JSON),
                  ("S10_CLM-0010", S10_JSON), ("S11_CLM-0011", S11_JSON), ("S12_payment_retry", S12_JSON), ("S13_image_quality", S13_JSON),
                  ("S16_CLM-0016", S16_JSON)]:
    json.dump(obj, open(os.path.join(OUT, "expected", name + ".json"), "w"), indent=2)
for name, obj in [("pas_mock_db", PAS), ("prior_claims", CLAIMS), ("invoice_registry", INVOICES), ("s12_payment_instruction", S12_INSTR)]:
    json.dump(obj, open(os.path.join(OUT, "mock_systems", name + ".json"), "w"), indent=2)

if FAILS:
    print("QUOTE CHECK FAILED:")
    for k, q in FAILS:
        print("  ", k, "|", q)
    sys.exit(1)
print("all evidence quotes verified verbatim in the PDFs; S01 est=%d surv=%d inv=%d | illA=%d illB=%d | S02 payable=%d | S16 payable=80000" %
      (S01_EST_TOTAL, S01_SURV_TOTAL, S01_INV_TOTAL, ILL_A, ILL_B, S02_EST_TOTAL - 10000))
