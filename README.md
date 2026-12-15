# Blinkit Delivery SLA Diagnostic
Synthetic data only; not actual Blinkit performance. Parts A–D decision pack. D.2 browser runs and verification remain pending; do not submit until completed.

## Run from repository root
```bash
python -m pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```
Results appear in `outputs/` and in the terminal. Written answers are in `docs/`.

## Fingerprint
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229

## Cleaning rationale
- Drop exact duplicates to avoid counting an order twice.
- Count defects before repair to preserve an audit trail.
- Standardise text so spelling variants do not split groups.
- Compute both valid-column medians before replacing any impossible values, using medians to reduce outlier sensitivity.
- Drop blank delivery times because SLA status cannot be observed for those orders.
- Derive dates, bands and indicators consistently to make comparisons reproducible, including the inclusive 10-minute boundary.

## AI assistance
ChatGPT drafted the analysis scripts and written answers and helped debug and execute them in its environment. Review the code and rerun locally before submission.

## Part D
Read agent/agent_spec.md and agent/grounding_pack.md. Run the exact messages in agent/baseline_run.md and agent/run_1.md in separate fresh free-tier browser chats. Replace pending reply placeholders with verbatim responses and complete agent/verification_log.md using actual claims. Chart specifications and executive memo are in docs/. No screenshots or external links are needed. ChatGPT also drafted the Part D specification, grounding, chart descriptions, memo and verification template; no browser replies were fabricated.
