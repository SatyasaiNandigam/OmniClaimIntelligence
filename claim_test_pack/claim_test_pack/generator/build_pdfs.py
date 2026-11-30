"""Build every PDF and image of the test pack. Usage: python build_pdfs.py <out_dir>"""
import os
import subprocess
import sys
import shutil
from PIL import Image as PILImage, ImageChops, ImageFilter
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib.pagesizes import A4

import photos as ph
from docs import *
from data import *

OUT = sys.argv[1]
FILES = {}   # logical key -> relative path (for manifest / expected-answer page lookup)


def mk(*parts):
    p = os.path.join(OUT, *parts)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def rel(p):
    return os.path.relpath(p, OUT)


def scanify(pdf_in, page_no, pdf_out_page, seed=7):
    tmp = pdf_out_page + ".png"
    subprocess.run(["pdftoppm", "-r", "150", "-f", str(page_no), "-l", str(page_no), "-png", "-singlefile", pdf_in, tmp[:-4]], check=True)
    im = PILImage.open(tmp).convert("L")
    im = im.rotate(1.3, expand=True, fillcolor=255, resample=PILImage.BICUBIC)
    im = im.filter(ImageFilter.GaussianBlur(0.9))
    noise = PILImage.effect_noise(im.size, 26)
    im = ImageChops.add(im, noise, 1.0, -128)
    im = im.point(lambda v: int(v * 0.92 + 8))
    # shadow band down the left edge like a photocopy
    band = PILImage.linear_gradient("L").rotate(90).resize((120, im.size[1]))
    shade = PILImage.new("L", im.size, 255)
    shade.paste(band.point(lambda v: 205 + v // 6), (0, 0))
    im = ImageChops.multiply(im, shade)
    jpg = pdf_out_page + ".jpg"
    im.save(jpg, "JPEG", quality=70)
    c = rl_canvas.Canvas(pdf_out_page, pagesize=A4)
    c.drawImage(jpg, 0, 0, width=A4[0], height=A4[1], preserveAspectRatio=False)
    c.showPage()
    c.save()
    os.remove(tmp)
    os.remove(jpg)


def make_scanned_plumber(clean_pdf, final_pdf, scan_page=2):
    tmp = final_pdf + ".scan.pdf"
    scanify(clean_pdf, scan_page, tmp)
    r, s = PdfReader(clean_pdf), PdfReader(tmp)
    w = PdfWriter()
    for i, pg in enumerate(r.pages):
        w.add_page(s.pages[0] if i == scan_page - 1 else pg)
    with open(final_pdf, "wb") as f:
        w.write(f)
    os.remove(tmp)


def policy_docs(folder, key):
    pol = POL[key]
    p = mk(folder, "01_policy_schedule_%s.pdf" % pol["no"])
    build_schedule(p, pol)
    FILES[key + ".schedule"] = rel(p)
    for i, e in enumerate(pol["endorsements"]):
        pe = mk(folder, "%02d_endorsement_%s_%s.pdf" % (2 + i, e["id"], pol["no"]))
        build_endorsement(pe, pol, e)
        FILES["%s.endorsement.%s" % (key, e["id"])] = rel(pe)


def photo_pack(folder, key, items_spec, prefix):
    """items_spec: list of (jpg filename, builder, caption, captured, device, by)"""
    items = []
    for fn, builder, caption, when, device, by in items_spec:
        jp = mk(folder, "photos", fn)
        builder(jp)
        items.append((jp, caption, when, device, by))
    pdf = mk(folder, prefix)
    build_photo_pdf(pdf, items, POL[key]["insured"], S_REF[key])
    FILES[key + ".photos"] = rel(pdf)
    return items


S_REF = {"S01": "FNOL-20261014-0071", "S02": "FNOL-20261104-0187", "S16": "FNOL-20261028-0144"}

# ---------------------------------------------------------------- shared wording
p = mk("00_common", "HomeSecure_Policy_Wording_HS-W-2026.pdf")
build_wording(p)
FILES["wording"] = rel(p)

# ---------------------------------------------------------------- S-01
f = "scenarios/S01_CLM-0001_running_example"
policy_docs(f, "S01")
p = mk(f, "04_fnol_claim_form.pdf"); build_fnol(p, S01["fnol"]); FILES["S01.fnol"] = rel(p)
# plumber photo + two insured photos
ph.pipe_photo(mk(f, "photos", "photo3_joint_closeup_by_plumber.jpg"))
S01["plumber"]["photo"] = os.path.join(OUT, f, "photos", "photo3_joint_closeup_by_plumber.jpg")
clean = mk("alt_clean_text_versions", "S01_05_plumber_report_clean_text_layer.pdf")
build_plumber(clean, S01["plumber"])
FILES["S01.plumber.clean"] = rel(clean)
p = mk(f, "05_plumber_report.pdf"); make_scanned_plumber(clean, p); FILES["S01.plumber"] = rel(p)
p = mk(f, "06_surveyor_report.pdf"); build_surveyor(p, S01["surveyor"]); FILES["S01.surveyor"] = rel(p)
p = mk(f, "07_contractor_estimate.pdf"); build_estimate(p, S01["estimate"]); FILES["S01.estimate"] = rel(p)
p = mk(f, "08_plumber_invoice.pdf"); build_invoice(p, S01["invoice"]); FILES["S01.invoice"] = rel(p)
photo_pack(f, "S01", [
    ("photo1_kitchen_wall_and_cabinet.jpg", lambda q: ph.wall_photo(q, 11), "Kitchen wall and base cabinet after the burst",
     "14 Oct 2026, 08:12", "Smartphone", "Insured"),
    ("photo2_hall_flooring.jpg", lambda q: ph.floor_photo(q, 12), "Hall wooden flooring swollen",
     "14 Oct 2026, 08:20", "Smartphone", "Insured")], "09_photo_evidence.pdf")

# ---------------------------------------------------------------- S-14 supplementary reports
f14 = "scenarios/S14_late_evidence_for_CLM-0001"
for k, r in SUPP.items():
    p = mk(f14, "supplementary_plumber_report_%s.pdf" % k)
    build_supplementary(p, r)
    FILES["S14." + k] = rel(p)

# ---------------------------------------------------------------- S-02
f = "scenarios/S02_CLM-0002_clean_claim"
policy_docs(f, "S02")
p = mk(f, "04_fnol_claim_form.pdf"); build_fnol(p, S02["fnol"]); FILES["S02.fnol"] = rel(p)
p = mk(f, "05_plumber_report.pdf"); build_plumber(p, S02["plumber"]); FILES["S02.plumber"] = rel(p)
p = mk(f, "06_surveyor_report.pdf"); build_surveyor(p, S02["surveyor"]); FILES["S02.surveyor"] = rel(p)
p = mk(f, "07_contractor_estimate.pdf"); build_estimate(p, S02["estimate"]); FILES["S02.estimate"] = rel(p)
p = mk(f, "08_plumber_invoice.pdf"); build_invoice(p, S02["invoice"]); FILES["S02.invoice"] = rel(p)
photo_pack(f, "S02", [
    ("photo1_utility_wall_and_vanity.jpg", lambda q: ph.wall_photo(q, 21, wall=(205, 218, 222), prolonged=False), "Utility wall and bathroom vanity",
     "04 Nov 2026, 07:55", "Smartphone", "Insured"),
    ("photo2_utility_floor_tiles.jpg", lambda q: ph.tile_photo(q, 22), "Utility floor tiles wet",
     "04 Nov 2026, 07:58", "Smartphone", "Insured")], "09_photo_evidence.pdf")

# ---------------------------------------------------------------- S-03
f = "scenarios/S03_CLM-0003_lapsed_policy"
policy_docs(f, "S03")
p = mk(f, "04_fnol_claim_form.pdf"); build_fnol(p, S03["fnol"]); FILES["S03.fnol"] = rel(p)

# ---------------------------------------------------------------- S-10
f = "scenarios/S10_CLM-0010_duplicate_fnol_of_CLM-0002"
p = mk(f, "04_fnol_claim_form_call_centre.pdf"); build_fnol(p, S10["fnol"]); FILES["S10.fnol"] = rel(p)

# ---------------------------------------------------------------- S-11
f = "scenarios/S11_CLM-0011_duplicate_invoice_number"
policy_docs(f, "S11")
p = mk(f, "04_fnol_claim_form.pdf"); build_fnol(p, S11["fnol"]); FILES["S11.fnol"] = rel(p)
p = mk(f, "08_plumber_invoice.pdf"); build_invoice(p, S11["invoice"]); FILES["S11.invoice"] = rel(p)

# ---------------------------------------------------------------- S-16
f = "scenarios/S16_CLM-0016_sublimit_nearly_exhausted"
policy_docs(f, "S16")
p = mk(f, "04_fnol_claim_form.pdf"); build_fnol(p, S16["fnol"]); FILES["S16.fnol"] = rel(p)
p = mk(f, "05_plumber_report.pdf"); build_plumber(p, S16["plumber"]); FILES["S16.plumber"] = rel(p)
p = mk(f, "06_surveyor_report.pdf"); build_surveyor(p, S16["surveyor"]); FILES["S16.surveyor"] = rel(p)
p = mk(f, "07_contractor_estimate.pdf"); build_estimate(p, S16["estimate"]); FILES["S16.estimate"] = rel(p)
p = mk(f, "08_plumber_invoice.pdf"); build_invoice(p, S16["invoice"]); FILES["S16.invoice"] = rel(p)
photo_pack(f, "S16", [
    ("photo1_bedroom_wall_and_wardrobe.jpg", lambda q: ph.wall_photo(q, 31, wall=(222, 214, 200), prolonged=False), "Bedroom wall and wardrobe base",
     "28 Oct 2026, 08:05", "Smartphone", "Insured"),
    ("photo2_floor_tiles.jpg", lambda q: ph.tile_photo(q, 32), "Bedroom floor tiles wet",
     "28 Oct 2026, 08:10", "Smartphone", "Insured")], "09_photo_evidence.pdf")

# ---------------------------------------------------------------- S-13 image quality extras
f = "scenarios/S13_image_quality_extras_for_CLM-0001"
ph.wall_photo(mk(f, "sharp_reference.jpg"), 11)
ph.blurry(mk(f, "blurry_kitchen_wall.jpg") if False else os.path.join(OUT, f, "sharp_reference.jpg"), mk(f, "blurry_kitchen_wall.jpg"))
ph.unrelated_photo(mk(f, "unrelated_landscape.jpg"))
FILES["S13.dir"] = f

json_out = os.path.join(OUT, "_files.json")
import json
json.dump(FILES, open(json_out, "w"), indent=1)
print("built", len(FILES), "logical files")
