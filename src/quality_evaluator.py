
import json
from pathlib import Path

from lead_qualifier import qualify_lead
from context_optimizer import optimize_context


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "sample_leads.json"

REQUIRED_FIELDS = [
    "company",
    "industry",
    "employees",
    "target_customer"
]


def evaluate_quality():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        leads = json.load(file)

    total_matches = 0

    print("\nLEANCONTEXT AI - QUALITY EVALUATION")
    print("=" * 50)

    for lead in leads:
        baseline_result = qualify_lead(lead)

        optimized_lead = optimize_context(
            lead,
            REQUIRED_FIELDS
        )

        optimized_result = qualify_lead(optimized_lead)

        same_score = (
            baseline_result["score"] == optimized_result["score"]
        )

        same_status = (
            baseline_result["status"] == optimized_result["status"]
        )

        quality_preserved = same_score and same_status

        if quality_preserved:
            total_matches += 1

        print(f"\nCompany: {lead['company']}")
        print(f"Baseline score: {baseline_result['score']}")
        print(f"Optimized score: {optimized_result['score']}")
        print(f"Baseline status: {baseline_result['status']}")
        print(f"Optimized status: {optimized_result['status']}")
        print(f"Quality preserved: {quality_preserved}")

    accuracy = (total_matches / len(leads)) * 100 if leads else 0

    print("\n" + "=" * 50)
    print(f"Quality consistency: {accuracy:.2f}%")
    print(f"Matching results: {total_matches}/{len(leads)}")


if __name__ == "__main__":
    evaluate_quality()
