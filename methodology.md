LeanContext AI — Benchmark Methodology

1. Objective

The objective is to compare a baseline lead-processing approach with a context-optimized approach.

The experiment evaluates whether unnecessary context can be reduced while preserving lead qualification results.

2. Dataset

The initial experiment uses synthetic lead records stored in:

`data/sample_leads.json`

Each record contains company information such as:

- Company name
- Industry
- Number of employees
- Company description
- Target customers

3. Baseline Approach

The baseline approach processes the lead using the available company information.

It acts as the reference point for comparison.

4. Context Optimization

The optimized approach selects only the fields required for the lead qualification task.

The goal is to remove unnecessary information without removing information needed for qualification.

5. Token Measurement

The benchmark uses the `tiktoken` library to estimate token counts from serialized lead data.

The same token-counting method is applied to both approaches.

Token reduction is calculated as:

Token Reduction (%) = ((Baseline Tokens - Optimized Tokens) / Baseline Tokens) × 100

These measurements represent token counts for the serialized data being compared. They do not represent actual LLM API billing or total production request costs.

6. Quality Evaluation

The quality evaluator compares baseline and optimized qualification results.

It checks:

- Qualification scores
- Qualification statuses
- Whether the results match

A matching result indicates that the optimization preserved the evaluated output for that lead.

7. Testing

Automated tests check:

- Token counts are positive.
- Required context fields are retained.
- Optimized context is smaller than the original context.

8. Limitations

The current experiment uses a small synthetic dataset and rule-based lead qualification.

It does not yet evaluate real LLM responses, production API costs, or performance across large datasets.

9. Future Experiments

Future work will include:

- Larger and more diverse datasets.
- Real LLM-based lead qualification.
- Actual API token usage and cost comparisons.
- Response quality evaluation.
- Testing across different context optimization strategies.
