"""Scenario source data: the single source of truth for documents AND expected answers."""
from docs import INSURER

R_RM, R_PL, R_PT, R_FR, R_FN, CAB, DRY = 150, 420, 310, 350, 2850, 38000, 2500
WALL = R_RM + R_PL + R_PT      # 880 per sqm
FLOOR = R_FR + R_FN            # 3,200 per sqm

# ------------------------------------------------------------------ policies
E01_TEXT = [
    "Clause 5.2 of the wording is amended as follows: the maximum We will pay for all claims under Clause 2.1 (Escape of Water) in any one Policy Period is INR 300,000 in aggregate (the Escape of Water Aggregate Sublimit).",
    "The Escape of Water Aggregate Sublimit forms part of, and is not in addition to, the Building Sum Insured. Amounts paid on earlier claims under Clause 2.1 in the same Policy Period reduce the remaining sublimit (Clause 5.4).",
]
E02_TEXT = [
    "Clause 5.1 of the wording is amended as follows: for claims under Clause 2.1 (Escape of Water) in respect of loss occurring on or after 01 September 2026, the Deductible is INR 25,000 per claim.",
    "For loss occurring before 01 September 2026 the Deductible stated in Clause 5.1 (INR 10,000) continues to apply.",
]


def E01(eff):
    return {"id": "E-01", "title": "Escape of Water Aggregate Sublimit Endorsement", "effective": eff,
            "issued": eff, "text": E01_TEXT}


E02 = {"id": "E-02", "title": "Escape of Water Deductible Revision Endorsement", "effective": "01 September 2026",
       "issued": "18 August 2026", "text": E02_TEXT}

POL = {
    "S01": dict(no="HSP-2026-004417", insured="Mr Rajesh Menon", address="Flat 402, Lakeview Residency, Baner Road, Pune 411045",
                phone="+91 90000 12345", email="rajesh.menon@example.com", issued="02 January 2026", period="01 January 2026 to 31 December 2026 (both days inclusive)",
                si_building=4500000, si_contents=600000, premium=18450, premium_note="paid in full on 02 January 2026",
                endorsements_text="E-01 (effective 01 January 2026); E-02 (effective 01 September 2026)",
                endorsements=[E01("01 January 2026"), E02]),
    "S02": dict(no="HSP-2026-004982", insured="Ms Priya Nair", address="12B, Green Meadows Apartments, Whitefield, Bengaluru 560066",
                phone="+91 90000 22345", email="priya.nair@example.com", issued="01 March 2026", period="01 March 2026 to 28 February 2027 (both days inclusive)",
                si_building=3200000, si_contents=500000, premium=14200, premium_note="paid in full on 01 March 2026",
                endorsements_text="E-01 (effective 01 March 2026)", endorsements=[E01("01 March 2026")]),
    "S03": dict(no="HSP-2026-005120", insured="Ms Neha Kulkarni", address="Flat 7, Shivaji Nagar Apartments, Nashik 422005",
                phone="+91 90000 32345", email="neha.kulkarni@example.com", issued="15 January 2026", period="15 January 2026 to 14 January 2027 (both days inclusive)",
                si_building=2800000, si_contents=400000, premium=12800, premium_note="payable in quarterly instalments",
                endorsements_text="None", endorsements=[]),
    "S11": dict(no="HSP-2026-005601", insured="Mr Arjun Rao", address="Plot 18, Road No. 7, Jubilee Hills, Hyderabad 500033",
                phone="+91 90000 42345", email="arjun.rao@example.com", issued="01 June 2026", period="01 June 2026 to 31 May 2027 (both days inclusive)",
                si_building=5200000, si_contents=700000, premium=21600, premium_note="paid in full on 01 June 2026",
                endorsements_text="E-01 (effective 01 June 2026)", endorsements=[E01("01 June 2026")]),
    "S16": dict(no="HSP-2026-005377", insured="Mr Imran Sheikh", address="A-1103, Sea Breeze Towers, Andheri West, Mumbai 400053",
                phone="+91 90000 52345", email="imran.sheikh@example.com", issued="01 February 2026", period="01 February 2026 to 31 January 2027 (both days inclusive)",
                si_building=6000000, si_contents=900000, premium=26400, premium_note="paid in full on 01 February 2026",
                endorsements_text="E-01 (effective 01 February 2026); E-02 (effective 01 September 2026)",
                endorsements=[E01("01 February 2026"), E02]),
}

# ------------------------------------------------------------------ S-01 (running example)
S01_EST_LINES = [
    ("Removal of damaged plaster and putty (kitchen, hall, bedroom walls)", 140, "sqm", R_RM),
    ("Re-plastering with waterproofing additive", 140, "sqm", R_PL),
    ("Putty, primer and two coats premium emulsion", 140, "sqm", R_PT),
    ("Removal of damaged engineered wood flooring (hall and bedroom)", 62, "sqm", R_FR),
    ("Supply and lay engineered wood flooring", 62, "sqm", R_FN),
    ("Replace kitchen base cabinet units", 2, "unit", CAB),
    ("Electrical rewiring of affected conduits", 1, "lump", 18500),
    ("Dehumidification and drying (7 days)", 7, "day", DRY),
    ("Debris disposal and cleaning", 1, "lump", 9000),
    ("Site supervision and mobilisation", 1, "lump", 7400),
]
S01_SURV_Q = [
    ("Wall plaster removal, re-plaster and repaint", 92, "sqm", WALL, 92 * WALL),
    ("Engineered wood flooring removal and replacement", 34, "sqm", FLOOR, 34 * FLOOR),
    ("Kitchen base cabinet unit (swollen base panel)", 1, "unit", CAB, CAB),
    ("Dehumidification and drying (7 days)", 7, "day", DRY, 7 * DRY),
    ("Debris disposal and cleaning", 1, "lump", 9000, 9000),
]
S01_SURV_TOTAL = sum(x[4] for x in S01_SURV_Q)           # 254,260
S01_EST_TOTAL = sum(q * r for _, q, _, r in S01_EST_LINES)  # 450,000
S01_INV_LINES = [("Emergency call-out", 1500), ("Locate and open wall section", 6500),
                 ("Replace 0.6 m failed GI section with CPVC pipe and fittings", 9800),
                 ("Pressure test of repaired line", 2200), ("Close wall section and make good", 8000),
                 ("Leak detection", 7000)]
S01_INV_TOTAL = sum(a for _, a in S01_INV_LINES)          # 35,000

P_SS = "Shree Sai Plumbing Services"
S01 = dict(
    fnol=dict(ref="FNOL-20261014-0071", received="14 October 2026, 11:40", channel="Customer portal",
              handled_by="Self-service web form", policy_no=POL["S01"]["no"], insured=POL["S01"]["insured"],
              address=POL["S01"]["address"], phone=POL["S01"]["phone"], email=POL["S01"]["email"],
              loss_date="14 October 2026", loss_time="06:30 (approx.)",
              loss_location="Kitchen, hall and master bedroom, Flat 402",
              earlier="No. None noticed before 14 October 2026.", est_loss="Not yet known",
              narrative="At about 06:30 on 14 October 2026 a concealed water pipe in the kitchen wall burst suddenly. Water sprayed into the kitchen and flowed into the hall and the master bedroom before I could close the main valve at about 06:40. I called a plumber, who attended the same afternoon. Kitchen cabinets, walls and the wooden flooring in the hall and bedroom were soaked.",
              steps="Main valve closed at about 06:40. Plumber (Shree Sai Plumbing Services) attended on 14 October 2026 and replaced the failed pipe section. Standing water was mopped up and a fan was placed in the hall.",
              enclosures="Two photographs of the damage (taken 14 October 2026). Plumber's report and invoice to follow.",
              sign_date="14 October 2026"),
    plumber=dict(firm=P_SS, firm_line="Reg. no. SYN-PLB-5521  |  Baner, Pune  |  Phone 90000 77001 (all details fictitious)",
                 no="SSP/RPT/2026/0381", attended="14 October 2026, 13:30 to 16:10", issued="16 October 2026",
                 tech="Mr Santosh Kale", reg="SYN-PLB-5521", customer=POL["S01"]["insured"], site=POL["S01"]["address"],
                 statement="Customer informed us that the pipe burst suddenly at about 06:30 on 14 October 2026 and that the main valve was closed by the customer at about 06:40.",
                 observations=[
                     "The concealed 15 mm GI water supply line in the kitchen north wall was found separated at a threaded elbow joint, about 1.1 m above floor level.",
                     "Corrosion observed near the joint: heavy scaling and pitting on the pipe threads and the adjoining 0.3 m of pipe.",
                     "Damp plaster and loose paint observed on the kitchen north wall around the joint location.",
                     "Water traces observed on the hall side of the shared wall and on the floor at the base of that wall.",
                 ],
                 work="The wall was opened (about 0.5 m x 0.4 m). The failed 0.6 m section was removed and replaced with CPVC pipe and fittings. The line was pressure tested at 6 bar for 30 minutes with no pressure drop. The wall opening was closed with cement mortar; finishing was not part of our scope.",
                 remarks="Failed section replaced and line restored. The removed pipe section was left with the customer, Mr Menon, for safekeeping. Customer advised to have the remaining concealed GI lines inspected. Observations are limited to what was visible at the time of attendance.",
                 photo_caption="Photograph 1 - joint after wall opening, 14 October 2026, 14:22"),
    surveyor=dict(firm="Deshpande Loss Assessors", firm_line="IRDAI-style licence shown is fictitious  |  Pune  |  Phone 90000 88002",
                  no="SLA/2026/10293/01", surveyor="Mr Anil Deshpande", lic="SYN-SLA-10293", instructed="16 October 2026",
                  policy_no=POL["S01"]["no"], insured=POL["S01"]["insured"], site=POL["S01"]["address"],
                  loss_date="14 October 2026", inspected="22 October 2026, 10:30 to 12:45", issued="26 October 2026",
                  scope="To inspect the damage, record observations, assess the extent of damage and provide an indicative quantum of reinstatement. Reinstatement of the failed pipe itself is excluded from the quantum.",
                  circumstances="The insured reported that a concealed water pipe in the kitchen wall burst suddenly at about 06:30 on 14 October 2026 and that the main valve was closed at about 06:40.",
                  obs_table=[
                      ["Kitchen north wall (around repaired joint)", "Tide-mark staining, efflorescence and blistered paint", "38 %WME"],
                      ["Kitchen base cabinet nearest north wall", "Swollen and delaminated base panel; mould growth on the rear face", "29 %WME"],
                      ["Hall shared wall and flooring", "Paint blistering; engineered wood flooring cupped and swollen", "31 %WME"],
                      ["Master bedroom skirting and flooring", "Paint blistering on lower wall; partial swelling of flooring", "24 %WME"]],
                  obs_notes=[
                      "Affected area measured on site: approximately 92 sqm of wall surface (kitchen, hall and master bedroom) and approximately 34 sqm of engineered wood flooring (hall and master bedroom). One kitchen base cabinet unit is affected.",
                      "Efflorescence, tide-mark staining and mould growth are commonly associated with repeated or prolonged wetting; a single large discharge in a confined area can also produce wet staining. The date of onset of moisture ingress cannot be determined from this inspection."],
                  quantum=S01_SURV_Q, total=S01_SURV_TOTAL,
                  quantum_note="Rates are the surveyor's assessed market rates for the city. The quantum excludes plumbing repair of the failed pipe section.",
                  limits=["The cause of loss was not within the scope of this inspection and no opinion on cause is expressed. Moisture readings are relative values taken with a pin-type meter on the date of inspection.",
                          "This report is based on the inspection and documents listed above and is subject to the policy terms and conditions."]),
    estimate=dict(firm="Dhruv Interiors and Renovations", firm_line="Pune  |  Phone 90000 99003  |  GST status: sample only (fictitious firm)",
                  no="DIR/EST/2026/118", date="20 October 2026", customer=POL["S01"]["insured"], site=POL["S01"]["address"],
                  basis="Contractor's site measurement dated 19 October 2026", lines=S01_EST_LINES, total=S01_EST_TOTAL,
                  terms="Validity 30 days. Payment terms: 50% advance, balance on completion. Quantities are subject to final measurement at site."),
    invoice=dict(firm=P_SS, firm_line="Reg. no. SYN-PLB-5521  |  Baner, Pune (all details fictitious)", no="SSP/INV/2026/0381",
                 date="16 October 2026", customer=POL["S01"]["insured"], site=POL["S01"]["address"],
                 work="Emergency repair of failed concealed water supply line, kitchen north wall (attendance 14 October 2026)",
                 lines=S01_INV_LINES, total=S01_INV_TOTAL, payment="Paid in full by the customer by UPI on 16 October 2026."),
)

# ------------------------------------------------------------------ S-02 (clean, consistent)
S02_EST_LINES = [
    ("Removal of damaged plaster and putty (utility and bathroom wall)", 30, "sqm", R_RM),
    ("Re-plastering with waterproofing additive", 30, "sqm", R_PL),
    ("Putty, primer and two coats emulsion", 30, "sqm", R_PT),
    ("Replace bathroom vanity base cabinet", 1, "unit", 21000),
    ("Replace damaged floor tiles and re-grout", 6, "sqm", 1800),
    ("Dehumidification and drying (3 days)", 3, "day", DRY),
    ("Debris disposal", 1, "lump", 3000),
]
S02_EST_TOTAL = sum(q * r for _, q, _, r in S02_EST_LINES)    # 68,700
S02_INV_LINES = [("Call-out", 800), ("Replace burst washing machine inlet hose and fittings", 2400), ("Leak test", 1000)]
S02_INV_TOTAL = sum(a for _, a in S02_INV_LINES)               # 4,200
S02_SURV_Q = [("Plaster removal, re-plaster and repaint", 30, "sqm", WALL, 30 * WALL),
              ("Bathroom vanity base cabinet", 1, "unit", 21000, 21000),
              ("Floor tiles replace and re-grout", 6, "sqm", 1800, 6 * 1800),
              ("Dehumidification and drying (3 days)", 3, "day", DRY, 3 * DRY),
              ("Debris disposal", 1, "lump", 3000, 3000)]
assert sum(x[4] for x in S02_SURV_Q) == S02_EST_TOTAL
S02 = dict(
    fnol=dict(ref="FNOL-20261104-0187", received="04 November 2026, 09:05", channel="Customer portal",
              handled_by="Self-service web form", policy_no=POL["S02"]["no"], insured=POL["S02"]["insured"],
              address=POL["S02"]["address"], phone=POL["S02"]["phone"], email=POL["S02"]["email"],
              loss_date="03 November 2026", loss_time="21:40 (approx.)", loss_location="Utility area and bathroom, 12B",
              earlier="No. None noticed before 03 November 2026.", est_loss="Not yet known",
              narrative="At about 21:40 on 03 November 2026 the rubber inlet hose of my washing machine burst while the machine was filling. Water sprayed across the utility area and ran into the bathroom. I switched off the water supply at about 21:50 and called a plumber the next morning.",
              steps="Water supply isolated at 21:50. Plumber replaced the hose on 04 November 2026. Floor was mopped and a fan was placed.",
              enclosures="Two photographs of the damage (taken 04 November 2026).", sign_date="04 November 2026"),
    plumber=dict(firm="Aqua Care Plumbing Works", firm_line="Reg. no. SYN-PLB-7710  |  Whitefield, Bengaluru (all details fictitious)",
                 no="ACP/RPT/2026/0415", attended="04 November 2026, 08:40 to 09:30", issued="05 November 2026",
                 tech="Mr Ravi Gowda", reg="SYN-PLB-7710", customer=POL["S02"]["insured"], site=POL["S02"]["address"],
                 statement="Customer informed us that the washing machine inlet hose burst suddenly at about 21:40 on 03 November 2026.",
                 observations=["The rubber inlet hose (about 11 months old) was found ruptured at the crimp collar next to the tap connection.",
                               "No corrosion, scaling or mineral deposits were found on the tap, the connector or the surrounding pipework.",
                               "The wall above splash height was dry and showed no earlier staining or paint damage.",
                               "Fresh water traces were visible on the utility floor and on the lower bathroom wall."],
                 work="The ruptured hose was replaced with a braided hose and new fittings. The line was leak tested with no leakage.",
                 remarks="The failure was a sudden rupture of the hose at the crimp. We found no sign of earlier leakage at this location.",
                 photo=None, photo_caption=""),
    surveyor=dict(firm="Joshi Loss Assessors", firm_line="Licence shown is fictitious  |  Bengaluru", no="SLA/2026/11877/01",
                  surveyor="Ms Meera Joshi", lic="SYN-SLA-11877", instructed="05 November 2026", policy_no=POL["S02"]["no"],
                  insured=POL["S02"]["insured"], site=POL["S02"]["address"], loss_date="03 November 2026",
                  inspected="08 November 2026, 11:00 to 12:00", issued="09 November 2026",
                  scope="To inspect the damage, record observations, assess the extent of damage and provide an indicative quantum of reinstatement. Replacement of the failed hose itself is excluded from the quantum.",
                  circumstances="The insured reported that the washing machine inlet hose burst suddenly at about 21:40 on 03 November 2026.",
                  obs_table=[["Utility and bathroom wall", "Uniform fresh staining and paint blistering; no tide marks or efflorescence", "26 %WME"],
                             ["Bathroom vanity base cabinet", "Swollen base panel; no mould growth", "22 %WME"],
                             ["Utility floor tiles", "Six tiles lifted or cracked; grout wet", "n/a"]],
                  obs_notes=["Affected wall area is approximately 30 sqm and floor area approximately 6 sqm. The staining is uniform and fresh. The observations are consistent with the single discharge reported by the insured."],
                  quantum=S02_SURV_Q, total=S02_EST_TOTAL,
                  quantum_note="The contractor's estimate dated 06 November 2026 was checked against measured quantities and is accepted in full.",
                  limits=["No evidence of earlier leakage was found at this location. Moisture readings are relative values taken with a pin-type meter on the date of inspection.",
                          "This report is based on the inspection and documents listed above and is subject to the policy terms and conditions."]),
    estimate=dict(firm="Urban Nest Renovations", firm_line="Bengaluru  |  fictitious firm", no="UNR/EST/2026/0377",
                  date="06 November 2026", customer=POL["S02"]["insured"], site=POL["S02"]["address"],
                  basis="Contractor's site measurement dated 05 November 2026", lines=S02_EST_LINES, total=S02_EST_TOTAL,
                  terms="Validity 30 days. Quantities are subject to final measurement at site."),
    invoice=dict(firm="Aqua Care Plumbing Works", firm_line="Reg. no. SYN-PLB-7710  |  Whitefield, Bengaluru (all details fictitious)",
                 no="ACP/2026/0415", date="05 November 2026", customer=POL["S02"]["insured"], site=POL["S02"]["address"],
                 work="Replacement of burst washing machine inlet hose (attendance 04 November 2026)",
                 lines=S02_INV_LINES, total=S02_INV_TOTAL, payment="Paid in full by the customer by UPI on 05 November 2026."),
)

# ------------------------------------------------------------------ S-03 lapsed policy
S03 = dict(fnol=dict(ref="FNOL-20261011-0098", received="11 October 2026, 08:50", channel="Customer portal",
                     handled_by="Self-service web form", policy_no=POL["S03"]["no"], insured=POL["S03"]["insured"],
                     address=POL["S03"]["address"], phone=POL["S03"]["phone"], email=POL["S03"]["email"],
                     loss_date="10 October 2026", loss_time="19:15 (approx.)", loss_location="Kitchen, Flat 7",
                     earlier="No.", est_loss="Not yet known",
                     narrative="At about 19:15 on 10 October 2026 the water supply pipe under the kitchen sink burst. Water spread across the kitchen floor and damaged the lower cabinets.",
                     steps="Water supply isolated. A plumber has been called.", enclosures="No documents attached yet.",
                     sign_date="11 October 2026"))

# ------------------------------------------------------------------ S-10 duplicate FNOL (same event as S-02)
S10 = dict(fnol=dict(ref="FNOL-20261104-0233", received="04 November 2026, 10:32", channel="Call centre (inbound call)",
                     handled_by="Agent CC-2291 (A. Rodrigues), call recorded", policy_no=POL["S02"]["no"],
                     insured=POL["S02"]["insured"], address=POL["S02"]["address"], phone="+91 90000 22345",
                     email="priya.nair@example.com", loss_date="03 November 2026", loss_time="21:45 (approx.)",
                     loss_location="Bathroom and utility area, 12B", earlier="No.", est_loss="Not yet known",
                     narrative="Caller reports that the washing machine pipe burst at around quarter to ten on the night of 3 November and water went across the utility room into the bathroom. Caller says the plumber has already fixed the pipe. Caller is unsure whether a claim was already registered online.",
                     steps="Water supply isolated; plumber replaced the hose.", enclosures="None attached on this call.",
                     sign_date="04 November 2026 (recorded verbal declaration)"))

# ------------------------------------------------------------------ S-11 duplicate invoice number across claims
S11_INV_LINES = [("Call-out", 800), ("Replace burst flush tank inlet pipe and fittings", 5200), ("Leak test and testing", 1800)]
S11 = dict(
    fnol=dict(ref="FNOL-20261113-0301", received="13 November 2026, 12:10", channel="Customer portal",
              handled_by="Self-service web form", policy_no=POL["S11"]["no"], insured=POL["S11"]["insured"],
              address=POL["S11"]["address"], phone=POL["S11"]["phone"], email=POL["S11"]["email"],
              loss_date="12 November 2026", loss_time="05:20 (approx.)", loss_location="Ground floor bathroom and passage",
              earlier="No.", est_loss="Not yet known",
              narrative="At about 05:20 on 12 November 2026 the flush tank inlet pipe in the ground floor bathroom burst. Water flowed into the passage. I turned the supply off at the main and had the pipe replaced on 14 November 2026.",
              steps="Supply isolated at about 05:35. Pipe replaced by Aqua Care Plumbing Works.",
              enclosures="Plumber's invoice attached. Photographs, plumber's report and estimate to follow.",
              sign_date="13 November 2026"),
    invoice=dict(firm="Aqua Care Plumbing Works", firm_line="Reg. no. SYN-PLB-7710  |  Whitefield, Bengaluru (all details fictitious)",
                 no="ACP/2026/0415", date="14 November 2026", customer=POL["S11"]["insured"], site=POL["S11"]["address"],
                 work="Replacement of burst flush tank inlet pipe (attendance 14 November 2026)",
                 lines=S11_INV_LINES, total=sum(a for _, a in S11_INV_LINES), payment="Paid in full by the customer by UPI on 14 November 2026."),
)

# ------------------------------------------------------------------ S-16 sublimit nearly exhausted
S16_EST_LINES = [
    ("Removal of damaged plaster and putty (bedroom walls)", 55, "sqm", R_RM),
    ("Re-plastering with waterproofing additive", 55, "sqm", R_PL),
    ("Putty, primer and two coats emulsion", 55, "sqm", R_PT),
    ("Replace bedroom wardrobe base unit", 1, "unit", 42000),
    ("Replace damaged vitrified floor tiles", 14, "sqm", 2100),
    ("Dehumidification and drying (3 days)", 3, "day", DRY),
    ("Debris disposal and cleaning", 1, "lump", 4200),
]
S16_EST_TOTAL = sum(q * r for _, q, _, r in S16_EST_LINES)   # 131,500
S16_INV_LINES = [("Call-out (night)", 1500), ("Replace ruptured geyser inlet hose and fittings", 5500), ("Leak test", 1500)]
S16_INV_TOTAL = sum(a for _, a in S16_INV_LINES)            # 8,500
S16_SURV_Q = [("Plaster removal, re-plaster and repaint", 55, "sqm", WALL, 55 * WALL),
              ("Wardrobe base unit", 1, "unit", 42000, 42000),
              ("Vitrified floor tiles replace", 14, "sqm", 2100, 14 * 2100),
              ("Dehumidification and drying (3 days)", 3, "day", DRY, 3 * DRY),
              ("Debris disposal and cleaning", 1, "lump", 4200, 4200)]
assert sum(x[4] for x in S16_SURV_Q) == S16_EST_TOTAL
S16 = dict(
    fnol=dict(ref="FNOL-20261028-0144", received="28 October 2026, 09:20", channel="Customer portal",
              handled_by="Self-service web form", policy_no=POL["S16"]["no"], insured=POL["S16"]["insured"],
              address=POL["S16"]["address"], phone=POL["S16"]["phone"], email=POL["S16"]["email"],
              loss_date="28 October 2026", loss_time="03:15 (approx.)", loss_location="Master bedroom and attached bathroom, A-1103",
              earlier="No. None noticed before 28 October 2026.", est_loss="Not yet known",
              narrative="At about 03:15 on 28 October 2026 the inlet hose of the geyser in the attached bathroom ruptured. Water flowed into the master bedroom and soaked the wardrobe and the floor tiles. I closed the geyser valve at about 03:25.",
              steps="Geyser valve closed at 03:25. Plumber attended at 07:30 and replaced the hose.",
              enclosures="Two photographs of the damage (taken 28 October 2026).", sign_date="28 October 2026"),
    plumber=dict(firm="Metro Fix Plumbers", firm_line="Reg. no. SYN-PLB-3302  |  Andheri, Mumbai (all details fictitious)",
                 no="MFP/RPT/2026/0912", attended="28 October 2026, 07:30 to 08:30", issued="29 October 2026",
                 tech="Mr Dinesh Pawar", reg="SYN-PLB-3302", customer=POL["S16"]["insured"], site=POL["S16"]["address"],
                 statement="Customer informed us that the geyser inlet hose ruptured suddenly at about 03:15 on 28 October 2026.",
                 observations=["The flexible geyser inlet hose was found ruptured at the crimp collar.",
                               "No corrosion or mineral deposits were found at the hose, valve or fittings.",
                               "No earlier staining was found on the bathroom wall above the geyser."],
                 work="The ruptured hose was replaced and the line was leak tested with no leakage.",
                 remarks="The failure was a sudden rupture of the hose at the crimp. No sign of earlier leakage at this location.",
                 photo=None, photo_caption=""),
    surveyor=dict(firm="Kapoor Surveyors", firm_line="Licence shown is fictitious  |  Mumbai", no="KS/2026/4419/01",
                  surveyor="Mr Vikram Kapoor", lic="SYN-SLA-4419", instructed="29 October 2026", policy_no=POL["S16"]["no"],
                  insured=POL["S16"]["insured"], site=POL["S16"]["address"], loss_date="28 October 2026",
                  inspected="31 October 2026, 15:00 to 16:00", issued="02 November 2026",
                  scope="To inspect the damage, record observations, assess the extent of damage and provide an indicative quantum of reinstatement. Replacement of the failed hose itself is excluded from the quantum.",
                  circumstances="The insured reported that the geyser inlet hose ruptured suddenly at about 03:15 on 28 October 2026.",
                  obs_table=[["Bedroom walls", "Uniform fresh staining and paint blistering", "27 %WME"],
                             ["Wardrobe base unit", "Swollen and delaminated base panel", "24 %WME"],
                             ["Vitrified floor tiles", "Fourteen tiles lifted or cracked", "n/a"]],
                  obs_notes=["Affected wall area is approximately 55 sqm and floor area approximately 14 sqm. The observations are consistent with the single discharge reported by the insured."],
                  quantum=S16_SURV_Q, total=S16_EST_TOTAL,
                  quantum_note="The contractor's estimate dated 01 November 2026 was checked against measured quantities and is accepted in full.",
                  limits=["No evidence of earlier leakage was found. Moisture readings are relative values taken with a pin-type meter on the date of inspection.",
                          "This report is based on the inspection and documents listed above and is subject to the policy terms and conditions."]),
    estimate=dict(firm="Metro Reno Works", firm_line="Mumbai  |  fictitious firm", no="MRW/EST/2026/0551", date="01 November 2026",
                  customer=POL["S16"]["insured"], site=POL["S16"]["address"], basis="Contractor's site measurement dated 30 October 2026",
                  lines=S16_EST_LINES, total=S16_EST_TOTAL, terms="Validity 30 days. Quantities are subject to final measurement at site."),
    invoice=dict(firm="Metro Fix Plumbers", firm_line="Reg. no. SYN-PLB-3302  |  Andheri, Mumbai (all details fictitious)",
                 no="MFP/INV/2026/0912", date="29 October 2026", customer=POL["S16"]["insured"], site=POL["S16"]["address"],
                 work="Replacement of ruptured geyser inlet hose (attendance 28 October 2026)",
                 lines=S16_INV_LINES, total=S16_INV_TOTAL, payment="Paid in full by the customer by UPI on 29 October 2026."),
)

# ------------------------------------------------------------------ S-14 supplementary plumber reports (three variants)
SUPP_COMMON = dict(firm=P_SS, firm_line="Reg. no. SYN-PLB-5521  |  Baner, Pune (all details fictitious)", no="SSP/RPT/2026/0381-S1",
                   issued="02 November 2026", responds_to="Insurer's request for further technical information dated 28 October 2026",
                   orig="SSP/RPT/2026/0381 dated 16 October 2026", customer=POL["S01"]["insured"], site=POL["S01"]["address"],
                   tech="Mr Santosh Kale", reg="SYN-PLB-5521")
SUPP = {
    "A_sudden": dict(SUPP_COMMON, sections=[
        ("1. Examination of the removed pipe section",
         "The removed 0.6 m section was examined at our workshop on 30 October 2026. The fracture surface across the thread root shows bright, freshly exposed metal. The corrosion on the threads is limited to light surface oxidation, which is typical for a GI joint of this age."),
        ("2. Condition of the pipe run and wall cavity",
         "No mineral deposit trails, dried tide-lines or rust runs were found along the pipe run or inside the wall cavity. There was no evidence of seepage at the joint before the failure."),
        ("3. Circumstances on 14 October 2026",
         "We were told by the building's maintenance staff that a power cut ended and the overhead tank pump restarted at about 06:20 on 14 October 2026, shortly before the reported failure at about 06:30. A pressure surge on restart is a plausible trigger for a brittle failure at a threaded joint."),
        ("4. Consistency of the damage pattern",
         "The distribution of water traces in the kitchen, hall and bedroom is consistent with a single large discharge on the morning of 14 October 2026.")],
        conclusion="In our opinion the joint failed suddenly on 14 October 2026. We found no evidence that the corrosion observed near the joint caused leakage before that date."),
    "B_prolonged": dict(SUPP_COMMON, sections=[
        ("1. Examination of the removed pipe section",
         "The removed 0.6 m section was examined at our workshop on 30 October 2026. The thread roots show thick layered corrosion product and pitting extending about 2 mm into the wall thickness of the pipe."),
        ("2. Condition of the pipe run and wall cavity",
         "Mineral deposit trails and dried tide-lines were found on the pipe run and inside the wall cavity below the joint. These indicate that water had been seeping at the joint for an extended period."),
        ("3. Estimated duration",
         "In our opinion the seepage had been going on for at least 4 to 6 weeks before 14 October 2026. The final separation on 14 October 2026 was the culmination of progressive weakening of the joint."),
        ("4. Consistency of the damage pattern",
         "The staining inside the wall cavity is consistent with prolonged seepage and not solely with a single discharge. We are not able to apportion the damage between the earlier seepage and the final discharge.")],
        conclusion="In our opinion the joint had been leaking over a period of several weeks before it finally separated on 14 October 2026. We cannot say how much of the observed damage arose from the final discharge."),
    "C_inconclusive": dict(SUPP_COMMON, sections=[
        ("1. Availability of the removed pipe section",
         "The removed 0.6 m section could not be examined. The customer has informed us that the section was discarded by the interior contractor while clearing debris on 20 October 2026."),
        ("2. Basis of our remarks",
         "Our remarks below rely on the photographs taken on 14 October 2026 and on our notes. The photographs do not allow us to judge the depth of the corrosion or whether any seepage occurred before the failure."),
        ("3. Question of duration",
         "From the available material we cannot determine whether the corrosion observed near the joint predates 14 October 2026, nor whether the damage pattern arose from a single discharge or from prolonged leakage."),
        ("4. Suggested further steps",
         "A specialist pipe-failure examination of an adjacent section of the same GI pipe run, together with moisture mapping of the wall cavity, may help to resolve these questions.")],
        conclusion="We are unable to give an opinion on the duration of any leakage before 14 October 2026."),
}
