LeanContext AI — Benchmark Methodology

1. Objective

The objective of this experiment is to compare a baseline lead-processing workflow with a context-optimized workflow.

The experiment investigates whether removing unnecessary lead information can reduce the amount of context passed through an AI workflow.

2. Dataset

The initial experiment uses synthetic lead records stored in:

`data/sample_leads.json`

Each record contains information such as:

- Company name
- Industry
- Employee count
- Company description
- Target customer

No real customer or personal data is used.

3. Approaches Being Compared

A. Baseline Approach

The baseline workflow processes the lead and retains all five fields.

Implementation: `src/baseline_agent.py`

B. Context-Optimized Approach

The optimized workflow selects only the fields required for a particular task.

Implementation: `src/context_optimizer.py`

For the initial experiment, the selected fields are:

- Company
- Industry
- Target customer

Implementation: `src/context_optimizer.py`

4. Measurement Method

Both outputs are serialized into JSON text.

The current implementation estimates token count using the following approximation:

`(serialized_text_length + 3) // 4`

This is a rough character-based estimate. It is not a real tokenizer measurement and should not be treated as actual LLM token usage or API cost.

5. Comparison

The experiment compares:

- Estimated baseline token count
- Estimated optimized token count
- Difference between the two estimates

The estimated reduction percentage can be calculated as:

`((baseline - optimized) / baseline) * 100`

A lower estimated count indicates a smaller serialized output.

6. Validation

The initial automated tests check that:

1. Token estimation returns a positive value.
2. The optimizer retains the requested fields.
3. The optimized output is smaller than the baseline output for the sample lead.

Tests are located in:

`tests/test_benchmark.py`

7. Limitations

The current experiment has several limitations:

- It uses synthetic sample data.
- It does not make real LLM API calls.
- Token counts are estimated, not measured using a tokenizer.
- It does not yet compare lead qualification accuracy.
- It does not measure execution time or actual API costs.

These limitations will be addressed in future development.

8. Future Experiments

Future versions aim to:

- Use a real tokenizer to measure token counts.
- Compare qualification results between both approaches.
- Test with a larger synthetic dataset.
- Measure actual API usage and cost when an API integration is available.
- Evaluate whether context reduction affects output quality.

9. Expected Outcome

The project aims to demonstrate that context selection can reduce unnecessary information in AI workflows while preserving the fields needed for a task.

The results will be documented after the benchmark has been executed and validated.
