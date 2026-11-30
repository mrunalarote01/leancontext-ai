LeanContext AI — System Architecture

1. Project Overview

LeanContext AI is an experimental project that explores how context optimization can make AI-powered lead qualification more efficient.

The system compares a baseline approach with an optimized context approach while checking whether lead qualification results remain consistent.

2. System Workflow

1. Load sample lead data from `data/sample_leads.json`.
2. Process each lead using the baseline approach.
3. Select relevant fields using the context optimizer.
4. Qualify leads using predefined ICP criteria.
5. Estimate token usage with a tokenizer.
6. Compare baseline and optimized results.
7. Evaluate whether qualification quality is preserved.

3. Main Components

- `baseline_agent.py` — Processes lead information using the baseline approach.
- `context_optimizer.py` — Selects relevant information to reduce unnecessary context.
- `lead_qualifier.py` — Scores leads against predefined qualification criteria.
- `benchmark.py` — Compares token usage between the two approaches.
- `quality_evaluator.py` — Checks whether qualification results remain consistent.

4. Evaluation Metrics

- Estimated token usage
- Token reduction
- Qualification score consistency
- Matching qualification results

5. Current Development Status

The initial Python implementation and basic tests are complete. Further work will focus on broader datasets, more realistic AI-agent workflows, and integration with n8n.

6. Future Improvements

- Test with larger and more diverse lead datasets.
- Evaluate context optimization with real LLM requests.
- Compare response quality and token costs.
- Add an n8n integration.
- Document reproducible benchmark results.
