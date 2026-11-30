
def optimize_context(lead, required_fields):
    """
    Select only the fields required for a specific task.
    """

    optimized_context = {}

    for field in required_fields:
        if field in lead:
            optimized_context[field] = lead[field]

    return optimized_context


if __name__ == "__main__":

    sample_lead = {
        "company": "Acme Software",
        "industry": "B2B SaaS",
        "employees": 120,
        "description": "Provides workflow automation software",
        "target_customer": "Mid-market companies"
    }

    required_fields = [
        "company",
        "industry",
        "employees"
    ]

    result = optimize_context(sample_lead, required_fields)

    print("Optimized Context:")
    print(result)
