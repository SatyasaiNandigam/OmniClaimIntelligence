"""Document builders. Each takes a plain dict and writes a PDF."""
from reportlab.lib.units import mm
from reportlab.platypus import Spacer, PageBreak, Image, KeepTogether
from common import *

INSURER = "Meridian Mutual General Insurance Co. Ltd."
INSURER_ADDR = "Meridian House, 14 Synthetic Park Road, Mumbai 400001 (fictitious address)"
WIDTH = 174 * mm


# ---------------------------------------------------------------- policy wording
WORDING = [
    ("1", "DEFINITIONS", [
        ("1.1", 'Sudden and Accidental means happening abruptly and unexpectedly at an identifiable point in time, and not intended or expected by You. Loss that occurs gradually, or continues over a period of time, is not sudden.'),
        ("1.2", 'Gradual Deterioration means wear and tear, rust, corrosion, rot, scaling, decay or progressive weakening that develops over a period of time.'),
        ("1.3", 'Escape of Water means the discharge of water from a fixed water pipe, tank, or domestic appliance.'),
        ("1.4", 'Insured Property means the building structure, interiors and contents described in the Schedule at the risk address.'),
        ("1.5", 'Policy Period means the period of insurance shown in the Schedule.'),
        ("1.6", 'Surveyor means a licensed loss surveyor appointed by Us.'),
    ]),
    ("2", "COVER", [
        ("2.1", 'Escape of Water. We will pay for loss of or damage to the Insured Property caused by Sudden and Accidental Escape of Water from fixed water pipes, tanks or domestic appliances at the risk address during the Policy Period, subject to the Exclusions, Conditions and Limits of this Policy.'),
        ("2.2", 'Basis of settlement. Settlement is made on a reinstatement basis. No deduction for depreciation is applied under this wording form (simplification for the synthetic test product).'),
    ]),
    ("3", "EXCLUSIONS", [
        ("3.1", 'Gradual leakage. We do not cover loss or damage caused by or resulting from gradual leakage, seepage or dampness, or Gradual Deterioration, where the leakage, seepage or deterioration occurs or continues over a period of time. Where loss is caused partly by a Sudden and Accidental Escape of Water and partly by gradual leakage or Gradual Deterioration, We will pay only for the part of the loss attributable to the Sudden and Accidental Escape of Water (see Condition 4.5).'),
        ("3.2", 'Source of loss. We do not pay for the cost of repairing, replacing or maintaining the pipe, tank, appliance, fixture or fitting from which water escaped, including plumbing labour and materials for that repair.'),
        ("3.3", 'Flood, storm and sea water. We do not cover loss or damage caused by flood, storm, tidal or sea water.'),
    ]),
    ("4", "CONDITIONS", [
        ("4.1", 'Notice of loss. You must notify Us as soon as reasonably possible and in any event within 15 days of discovering the loss.'),
        ("4.2", 'Claim documents. On receiving notice We will give You, in one written request, the full list of documents We need. The documents ordinarily required for a claim under Clause 2.1 are: (a) a duly completed claim form; (b) the policy schedule; (c) photographs of the damage; (d) a plumber\'s or other technical report on the cause of the escape of water; (e) a repair estimate; (f) invoices for any repairs already carried out; and (g) a survey report, which We obtain. We will explain why any additional document is required.'),
        ("4.3", 'Minimising loss. You must take reasonable steps to prevent further loss or damage.'),
        ("4.4", 'Inspection and preservation. You must allow Us or the Surveyor to inspect the damage, and must preserve damaged items, including the failed pipe or part, until We confirm that inspection is complete.'),
        ("4.5", 'Apportionment. Where Clause 3.1 applies to part of a loss, the Surveyor will determine, on the evidence available, the part attributable to the Sudden and Accidental Escape of Water.'),
        ("4.6", 'Claim decisions. Decisions on claims under this Policy are made by Our authorised claims officers.'),
    ]),
    ("5", "LIMITS, DEDUCTIBLE AND SETTLEMENT", [
        ("5.1", 'Deductible. For each claim under Clause 2.1 You bear the first INR 10,000 of the loss, unless the Schedule or an Endorsement states a different amount.'),
        ("5.2", 'Limit. Our liability for any claim shall not exceed the Building Sum Insured shown in the Schedule, or any lower sublimit stated in an Endorsement.'),
        ("5.3", 'Order of calculation. The amount payable is calculated as follows: (a) the assessed loss; (b) less amounts for items not covered under this Policy; (c) less the Deductible; (d) then limited to the remaining applicable limit or sublimit.'),
        ("5.4", 'Aggregate sublimits. Where a sublimit applies in aggregate, amounts already paid on earlier claims in the same Policy Period reduce the remaining sublimit.'),
    ]),
    ("6", "GENERAL", [
        ("6.1", 'Endorsements. Endorsements form part of this Policy. Where an Endorsement conflicts with this wording, the Endorsement prevails. Where two Endorsements conflict, the Endorsement with the later effective date prevails for loss occurring on or after that date.'),
        ("6.2", 'Date of loss. The terms in force on the date of loss apply to the claim.'),
    ]),
]


def build_wording(path):
    s = [P("HomeSecure Property Protection Policy", H1),
         P("Policy Wording - Form HS-W-2026, Edition 01/2026", H2),
         P("This wording, the Schedule and any Endorsements together form the contract between You (the person named in the Schedule) and Us (%s). Words with capital letters have the meanings given in Section 1." % INSURER),
         P("Reference form for software testing. It deliberately contains a sudden-and-accidental cover, a gradual-leakage exclusion, a source-of-loss exclusion and an endorsement-precedence rule.", SMALL)]
    for num, title, clauses in WORDING:
        s.append(P("SECTION %s - %s" % (num, title), H2))
        for cid, text in clauses:
            s.append(PB("<b>%s</b>&nbsp;&nbsp;%s" % (cid, escape(text)), CL))
    build_pdf(path, s, INSURER, "Policy Wording HS-W-2026", "Form HS-W-2026")


# ---------------------------------------------------------------- schedule / endorsements
def build_schedule(path, pol):
    s = [P("Policy Schedule", H1), P("HomeSecure Property Protection Policy (Wording Form HS-W-2026)", H2),
         kv([("Policy number", pol["no"]), ("Schedule issued", pol["issued"]),
             ("Policy period", pol["period"]),
             ("Insured (You)", pol["insured"]), ("Mailing address", pol["address"]),
             ("Risk address", pol["address"]),
             ("Building Sum Insured", "INR " + money(pol["si_building"])),
             ("Contents Sum Insured", "INR " + money(pol["si_contents"])),
             ("Escape of Water cover (Clause 2.1)", "Included"),
             ("Deductible", "As per Clause 5.1 of the wording, unless amended by an Endorsement listed below"),
             ("Premium", "INR %s (%s)" % (money(pol["premium"]), pol["premium_note"])),
             ("Endorsements attached", pol["endorsements_text"]),
             ("Wording form", "HS-W-2026, Edition 01/2026")]),
         Spacer(1, 8),
         P("This Schedule should be read with the Policy Wording and the Endorsements listed above.", SMALL)]
    build_pdf(path, s, INSURER, "Policy Schedule", pol["no"])


def build_endorsement(path, pol, e):
    s = [P("Endorsement %s" % e["id"], H1), P(e["title"], H2),
         kv([("Policy number", pol["no"]), ("Insured", pol["insured"]),
             ("Endorsement number", e["id"]), ("Effective date", e["effective"]),
             ("Issued on", e["issued"])]),
         Spacer(1, 8), P("It is hereby agreed and declared that:", BODY)]
    for t in e["text"]:
        s.append(P(t))
    s += [P("All other terms, conditions and exclusions of the Policy remain unchanged.", BODY), Spacer(1, 10),
          P("Authorised signatory - %s (synthetic signature)" % INSURER, SMALL)]
    build_pdf(path, s, INSURER, "Endorsement " + e["id"], pol["no"])


# ---------------------------------------------------------------- FNOL
def build_fnol(path, f):
    s = [stamp("FIRST NOTICE OF LOSS"), P("Claim Intimation Form - Property (Escape of Water)", H1),
         kv([("Intimation reference", f["ref"]), ("Received", f["received"]), ("Channel", f["channel"]),
             ("Handled by", f["handled_by"])]),
         P("A. Policy and insured", H2),
         kv([("Policy number", f["policy_no"]), ("Insured name", f["insured"]), ("Risk address", f["address"]),
             ("Phone", f["phone"]), ("Email", f["email"])]),
         P("B. Loss details", H2),
         kv([("Date of loss", f["loss_date"]), ("Time of loss", f["loss_time"]), ("Location of loss", f["loss_location"]),
             ("Type of loss", "[X] Escape of water   [ ] Fire   [ ] Theft   [ ] Storm   [ ] Other"),
             ("Earlier leakage, dampness or staining noticed at this location?", f["earlier"]),
             ("Estimated loss", f["est_loss"]), ("Other insurance on this property?", "No")]),
         P("C. Description of loss (insured's own words)", H2), P(f["narrative"]),
         P("D. Steps taken", H2), P(f["steps"]),
         P("E. Enclosures", H2), P(f["enclosures"]),
         P("F. Declaration", H2),
         P("I declare that the information given above is true and complete to the best of my knowledge. Signed (electronic): %s    Date: %s" % (f["insured"], f["sign_date"]))]
    build_pdf(path, s, INSURER, "Claim Intimation Form (FNOL)", f["ref"])


# ---------------------------------------------------------------- plumber report
def build_plumber(path, r):
    s = [P(r["firm"], H1), P(r["firm_line"], SMALL), P("Plumbing Failure Inspection Report", H2),
         kv([("Report number", r["no"]), ("Date of attendance", r["attended"]), ("Report issued", r["issued"]),
             ("Attended by", r["tech"]), ("Customer", r["customer"]), ("Site address", r["site"])]),
         P("1. Customer statement (as told to us)", H2), P(r["statement"]),
         PageBreak(), P("2. Observations at site", H2)]
    obs = [[str(i + 1), t] for i, t in enumerate(r["observations"])]
    s.append(grid(["#", "Observation"], obs, [10 * mm, 164 * mm]))
    s += [P("3. Work carried out", H2), P(r["work"]), PageBreak(), P("4. Remarks", H2), P(r["remarks"]),
          P("5. Annexure - photograph", H2)]
    if r.get("photo"):
        s += [Image(r["photo"], width=120 * mm, height=90 * mm), P(r["photo_caption"], SMALL)]
    s += [Spacer(1, 6), P("Signed: %s (synthetic signature)   Registration: %s" % (r["tech"], r["reg"]), SMALL)]
    build_pdf(path, s, r["firm"], "Plumber Report", r["no"])


# ---------------------------------------------------------------- surveyor report
def build_surveyor(path, r):
    s = [P("Loss Assessment Report", H1), P(r["firm_line"], SMALL),
         kv([("Report reference", r["no"]), ("Surveyor", r["surveyor"]), ("Licence no.", r["lic"]),
             ("Instructed by", INSURER + ", on " + r["instructed"]), ("Policy number", r["policy_no"]),
             ("Insured", r["insured"]), ("Risk address", r["site"]), ("Date of loss reported", r["loss_date"]),
             ("Date of inspection", r["inspected"]), ("Report date", r["issued"])]),
         P("1. Scope of instruction", H2), P(r["scope"]),
         P("2. Circumstances as reported by the insured", H2), P(r["circumstances"]),
         P("3. Site observations", H2)]
    s.append(grid(["Area / item", "Observation", "Moisture reading"], r["obs_table"], [45 * mm, 99 * mm, 30 * mm]))
    s.append(Spacer(1, 4))
    for t in r["obs_notes"]:
        s.append(P(t))
    s.append(PageBreak())
    s.append(P("4. Extent of damage and indicative quantum", H2))
    rows = [[a, b, c, money(d), money(e)] for a, b, c, d, e in r["quantum"]]
    s.append(grid(["Item", "Qty", "Unit", "Rate (INR)", "Amount (INR)"], rows,
                  [78 * mm, 18 * mm, 18 * mm, 28 * mm, 32 * mm], right=(3, 4)))
    s.append(Spacer(1, 4))
    s.append(P("Indicative assessed loss: INR %s." % money(r["total"]), H2))
    s.append(P(r["quantum_note"]))
    s.append(P("5. Opinion on cause and limitations", H2))
    for t in r["limits"]:
        s.append(P(t))
    s += [Spacer(1, 6), P("Signed: %s (synthetic signature)" % r["surveyor"], SMALL)]
    build_pdf(path, s, r["firm"], "Surveyor Report", r["no"])


# ---------------------------------------------------------------- estimate / invoice
def build_estimate(path, e):
    rows = [[i + 1, d, q, u, money(rt), money(q * rt)] for i, (d, q, u, rt) in enumerate(e["lines"])]
    total = sum(q * rt for _, q, _, rt in e["lines"])
    assert total == e["total"], (e["no"], total, e["total"])
    s = [P(e["firm"], H1), P(e["firm_line"], SMALL), P("Repair Estimate", H2),
         kv([("Estimate number", e["no"]), ("Date", e["date"]), ("Prepared for", e["customer"]),
             ("Site", e["site"]), ("Basis of quantities", e["basis"])]), Spacer(1, 6)]
    s.append(grid(["#", "Description", "Qty", "Unit", "Rate (INR)", "Amount (INR)"], rows,
                  [9 * mm, 80 * mm, 14 * mm, 16 * mm, 25 * mm, 30 * mm], right=(2, 4, 5)))
    s.append(Spacer(1, 4))
    s.append(total_row("Total estimate: INR %s" % money(total), "All rates inclusive of GST", [110 * mm, 64 * mm]))
    s.append(Spacer(1, 6))
    s.append(P(e["terms"], SMALL))
    build_pdf(path, s, e["firm"], "Repair Estimate", e["no"])


def build_invoice(path, v):
    rows = [[i + 1, d, money(a)] for i, (d, a) in enumerate(v["lines"])]
    total = sum(a for _, a in v["lines"])
    assert total == v["total"], (v["no"], total)
    s = [P(v["firm"], H1), P(v["firm_line"], SMALL), P("Tax Invoice", H2),
         kv([("Invoice number", v["no"]), ("Invoice date", v["date"]), ("Billed to", v["customer"]),
             ("Site", v["site"]), ("Work", v["work"])]), Spacer(1, 6)]
    s.append(grid(["#", "Description", "Amount (INR)"], rows, [10 * mm, 130 * mm, 34 * mm], right=(2,)))
    s.append(Spacer(1, 4))
    s.append(total_row("Total payable: INR %s" % money(total), "Inclusive of GST", [110 * mm, 64 * mm]))
    s.append(Spacer(1, 6))
    s.append(P(v["payment"], SMALL))
    if v.get("revision"):
        s.append(P(v["revision"], SMALL))
    build_pdf(path, s, v["firm"], "Invoice", v["no"])


# ---------------------------------------------------------------- photo pack
def build_photo_pdf(path, items, who, ref):
    s = [P("Photographic Evidence Submitted by Insured", H1), P("Submission %s - %s" % (ref, who), SMALL)]
    for i, (img, cap, when, device, by) in enumerate(items):
        block = [Spacer(1, 4), Image(img, width=110 * mm, height=82.5 * mm),
                 kv([("Photograph", "Photo %d (file %s)" % (i + 1, img.split("/")[-1])), ("Captured", when),
                     ("Device", device), ("Taken by", by), ("Caption given by submitter", cap)],
                    widths=(45 * mm, 129 * mm))]
        s.append(KeepTogether(block))
    build_pdf(path, s, INSURER, "Photo Evidence", ref)


# ---------------------------------------------------------------- supplementary report
def build_supplementary(path, r):
    s = [P(r["firm"], H1), P(r["firm_line"], SMALL), P("Supplementary Technical Report", H2),
         kv([("Report number", r["no"]), ("Issued", r["issued"]), ("Responds to", r["responds_to"]),
             ("Original report", r["orig"]), ("Customer", r["customer"]), ("Site address", r["site"])])]
    for title, body in r["sections"]:
        s.append(P(title, H2))
        s.append(P(body))
    s += [P("Conclusion", H2), P(r["conclusion"]), Spacer(1, 6),
          P("Signed: %s (synthetic signature)   Registration: %s" % (r["tech"], r["reg"]), SMALL)]
    build_pdf(path, s, r["firm"], "Supplementary Plumber Report", r["no"])
