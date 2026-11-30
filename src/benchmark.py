
import json
from pathlib import Path
import tiktoken

from baseline_agent import process_lead
from context_optimizer import optimize_context


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "sample_leads.json"

# Use a real tokenizer encoding
encoder = tiktoken.get_encoding("cl100k_base")


def estimate_token_count(data):
    serialized_data = json.dumps(data, ensure_ascii=False)
    return len(encoder.encode(serialized_data))


def run_benchmark():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        leads = json.load(file)

    print("\nLEANCONTEXT AI - TOKEN BENCHMARK")
    print("=" * 50)

    for lead in leads:
        baseline = process_lead(lead)

        required_fields = [
            "company",
            "industry",
            "target_customer"
        ]

        optimized = optimize_context(lead, required_fields)

        baseline_tokens = estimate_token_count(baseline)
        optimized_tokens = estimate_token_count(optimized)

        reduction = (
            (baseline_tokens - optimized_tokens)
            / baseline_tokens
        ) * 100

        print({
            "company": lead["company"],
            "baseline_tokens": baseline_tokens,
            "optimized_tokens": optimized_tokens,
            "token_reduction_percent": round(reduction, 2)
        })


if __name__ == "__main__":
    run_benchmark()
