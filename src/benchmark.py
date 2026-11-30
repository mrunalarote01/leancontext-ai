
import json
from pathlib import Path

from baseline_agent import process_lead
from context_optimizer import optimize_context


def estimate_token_count(data):
    """
    Rough token estimate for initial experiments.
    This is not an exact model tokenizer.
    """

    text = json.dumps(data, ensure_ascii=False)

    # A rough approximation, not a measured token count.
    return max(1, (len(text) + 3) // 4)


def run_benchmark(lead):
    """
    Compare full-context and selected-context approaches.
    """

    required_fields = [
        "company",
        "industry",
        "employees"
    ]

    # Baseline approach
    baseline_result = process_lead(lead)
    baseline_tokens = estimate_token_count(baseline_result)

    # Optimised approach
    optimized_result = optimize_context(
        lead,
        required_fields
    )

    optimized_tokens = estimate_token_count(optimized_result)

    # Calculate estimated reduction
    reduction = (
        (baseline_tokens - optimized_tokens)
        / baseline_tokens
    ) * 100

    return {
        "company": lead["company"],
        "baseline_estimated_tokens": baseline_tokens,
        "optimized_estimated_tokens": optimized_tokens,
        "estimated_reduction_percent": round(reduction, 2)
    }


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parent.parent
    data_path = project_root / "data" / "sample_leads.json"

    with open(data_path, "r", encoding="utf-8") as file:
        leads = json.load(file)

    results = []

    for lead in leads:
        results.append(run_benchmark(lead))

    print("\nLEANCONTEXT AI BENCHMARK")
    print("=" * 40)

    for result in results:
        print(result)
