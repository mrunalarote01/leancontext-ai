
import sys
from pathlib import Path

# Make the src folder accessible to the tests
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from baseline_agent import process_lead
from context_optimizer import optimize_context
from benchmark import estimate_token_count


sample_lead = {
    "company": "Acme Software",
    "industry": "B2B SaaS",
    "employees": 120,
    "description": "Workflow automation software for businesses",
    "target_customer": "Mid-market companies"
}


def test_token_count_is_positive():
    count = estimate_token_count(sample_lead)
    assert count > 0


def test_context_optimizer_keeps_required_fields():
    required_fields = ["company", "industry", "target_customer"]

    optimized = optimize_context(sample_lead, required_fields)

    assert list(optimized.keys()) == required_fields


def test_optimized_context_is_smaller():
    baseline = process_lead(sample_lead)

    required_fields = ["company", "industry", "target_customer"]
    optimized = optimize_context(sample_lead, required_fields)

    baseline_tokens = estimate_token_count(baseline)
    optimized_tokens = estimate_token_count(optimized)

    assert optimized_tokens < baseline_tokens
