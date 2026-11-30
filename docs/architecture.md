LeanContext AI — Project Architecture

1. Project Overview

LeanContext AI is an experimental project focused on reducing unnecessary context in AI-powered lead generation workflows.

The goal is to compare a baseline workflow with an optimized workflow and evaluate the difference in estimated token usage.

2. Problem

AI agents often receive more information than they need to complete a task.

This can lead to:
- Unnecessary token usage
- Higher potential API costs
- Larger prompts
- Less efficient workflows

3. Proposed Solution

LeanContext AI uses a simple lead qualification workflow to explore context optimization.

It compares two approaches:

Baseline workflow
- Processes the lead information.
- Retains all available lead fields.

Optimized workflow
- Selects only the fields required for the task.
- Removes unnecessary context before further processing.

4. System Components

Baseline Agent
Processes the original lead information.

File: `src/baseline_agent.py`

Context Optimizer
Selects the required fields from the lead data.

File: `src/context_optimizer.py`

Lead Qualifier
Assigns a qualification score based on predefined criteria.

File: `src/lead_qualifier.py`

Benchmark
Compares the baseline and optimized outputs using an estimated token-count heuristic.

File: `src/benchmark.py`

Sample Dataset
Contains synthetic lead records for testing.

File: `data/sample_leads.json`

Tests
Checks basic token estimation and context optimization behaviour.

File: `tests/test_benchmark.py`

5. Current Workflow

1. Load sample lead data.
2. Process the lead using the baseline approach.
3. Select relevant fields using the context optimizer.
4. Estimate token usage for both outputs.
5. Compare the estimated token counts.
6. Run tests to validate expected behaviour.

6. Evaluation Metrics

The initial evaluation focuses on:

- Estimated token count
- Context size reduction
- Preservation of required fields

The current token estimate is a rough approximation based on serialized text length. It is not an actual LLM tokenizer measurement or API billing measurement.

7. Future Development

- Add real tokenizer-based measurements.
- Compare lead qualification quality between workflows.
- Integrate an LLM for lead research and qualification.
- Add n8n workflow integration.
- Evaluate API cost and execution time.
- Explore memory and context management strategies.

8. Development Status

Early development. The current implementation is a baseline experiment, not a production-ready AI agent system.
