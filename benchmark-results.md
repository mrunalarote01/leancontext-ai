LeanContext AI — Initial Benchmark Results

1. Experiment Overview

The initial experiment compares baseline lead processing with context-optimized lead processing using three synthetic lead records.

Token counts were measured using the `tiktoken` library with the `cl100k_base` encoding.

2. Token Measurement Results

| Company | Baseline Tokens | Optimized Tokens | Reduction |
|---|---:|---:|---:|
| Acme Software | 44 | 27 | 38.64% |
| Bright Analytics | 39 | 22 | 43.59% |
| Nova Retail | 39 | 22 | 43.59% |

Average token reduction across the three examples: **41.94%**.

3. Quality Evaluation

The initial quality evaluator reported:

- Matching results: 3/3
- Quality consistency: 100%

This means the baseline and optimized approaches produced matching qualification results for all three synthetic examples under the current rule-based evaluation.

4. Testing

The initial automated test suite reported:

- 3 tests passed.

5. Important Limitations

These are initial experimental results, not production performance claims.

- Only three synthetic leads were evaluated.
- Token counts represent serialized lead data, not full LLM requests.
- Lead qualification uses predefined rules, not an LLM.
- No actual API cost or response latency was measured.
- Results may differ with larger datasets and different optimization strategies.

6. Next Experiments

- Expand the dataset.
- Compare more context selection strategies.
- Evaluate qualification quality on more diverse examples.
- Integrate real LLM requests.
- Measure actual API token usage and cost.
