# Claim Test Pack - Property Water Damage (SYNTHETIC)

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
