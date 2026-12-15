# Blinkit Delivery SLA Diagnostic

Synthetic data only; not actual Blinkit performance. This project contains the completed Parts A–D decision pack, including data cleaning, SLA analysis, hypothesis testing, regression modelling, AI experiments and operational recommendations.

## Run from repository root

```bash
python -m pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

Results appear in `outputs/` and in the terminal. Written findings are available in `docs/`.

## Fingerprint

```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Cleaning rationale

- Drop exact duplicates to avoid counting an order twice.
- Count defects before repair to preserve an audit trail.
- Standardise text so spelling variants do not split groups.
- Compute valid-column medians before replacing impossible values.
- Drop blank delivery times because SLA status cannot be observed for those orders.
- Derive dates, bands and indicators consistently, including the inclusive 10-minute SLA boundary.

## Project structure

- `code/` — Python scripts for Parts A, B and C.
- `outputs/` — Generated analytical results and CSV tables.
- `docs/` — Data dictionary, KPI tree, analytical findings, chart specifications and executive memo.
- `agent/` — Agent specification, grounding pack, AI experiment responses and verification log.
- `generate_data.py` — Synthetic dataset generator.
- `helpers.py` — Shared helper functions.
- `requirements.txt` — Python dependencies.

## Part D — AI experiments and verification

Two separate Gemini chat experiments were conducted:

- `agent/baseline_run.md` — Baseline response without grounding.
- `agent/run_1.md` — Guided response using the agent specification and grounding pack.
- `agent/verification_log.md` — Claim verification, identified defects and baseline-versus-guided comparison.
- `agent/agent_spec.md` — Agent instructions, autonomy and guardrails.
- `agent/grounding_pack.md` — Supporting analytical evidence.
- `docs/chart_spec.md` — Chart and dashboard specifications.
- `docs/executive_memo.md` — Operational recommendations and proposed experiment.