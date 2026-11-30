LeanContext AI

A lightweight context optimization and lead qualification benchmark project.**

LeanContext AI explores how selecting only relevant lead information can reduce input tokens while preserving the results of a rule-based lead qualification system.

The Problem

AI-powered lead generation workflows often process more information than they actually need. Sending unnecessary context can increase token usage and make workflows less efficient.

LeanContext AI tests a simple approach: keep only the fields required for a task and measure the difference.

How It Works

1. Load sample lead records.
2. Process each lead using the baseline approach.
3. Select only the required fields using the context optimizer.
4. Measure token usage with `tiktoken`.
5. Compare lead qualification results.
6. Run automated tests to check the core functions.

Project Architecture

```text
leancontext-ai/
├── data/
│   └── sample_leads.json
├── docs/
│   ├── architecture.md
│   ├── methodology.md
│   └── benchmark-results.md
├── src/
│   ├── baseline_agent.py
│   ├── context_optimizer.py
│   ├── lead_qualifier.py
│   ├── benchmark.py
│   └── quality_evaluator.py
├── tests/
│   └── test_benchmark.py
└── requirements.txt
```

Initial Benchmark Results

Tested on three synthetic lead records using the `cl100k_base` tokenizer.

| Lead | Baseline tokens | Optimized tokens | Reduction |
|---|---:|---:|---:|
| Acme Software | 44 | 27 | 38.64% |
| Bright Analytics | 39 | 22 | 43.59% |
| Nova Retail | 39 | 22 | 43.59% |
| **Average** | | | **41.94%** |

Qualification consistency:** 100% (3 out of 3 leads matched).

These are initial results from a small synthetic dataset, not production performance measurements.

Tech Stack

- Python
- tiktoken
- pytest
- JSON

Getting Started

Clone the repository:

```bash
git clone https://github.com/mrunalarote01/leancontext-ai.git
cd leancontext-ai
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the benchmark:

```bash
python src/benchmark.py
```

Run the quality evaluation:

```bash
python src/quality_evaluator.py
```

Run tests:

```bash
python -m pytest -v
```

Current Limitations

- Uses three synthetic lead records.
- Lead qualification is rule-based, not LLM-powered.
- Token measurements cover serialized lead data, not complete LLM requests.
- Results do not establish real-world API cost savings.
- No live CRM or n8n integration yet.

Future Improvements

- Expand the lead dataset.
- Add LLM-based lead qualification.
- Compare context optimization across different models.
- Integrate with n8n workflows.
- Evaluate token usage and output quality on larger datasets.

Author

Built by [Mrunal Arote](https://github.com/mrunalarote01).

[GitHub Repository](https://github.com/mrunalarote01/leancontext-ai)
