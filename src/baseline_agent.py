
def process_lead(lead):
    """
    Extract basic information from a lead.
    """

    result = {
        "company": lead["company"],
        "industry": lead["industry"],
        "employees": lead["employees"],
        "description": lead["description"],
        "target_customer": lead["target_customer"]
    }

    return result


if __name__ == "__main__":
    sample_lead = {
        "company": "Acme Software",
        "industry": "B2B SaaS",
        "employees": 120,
        "description": "Provides workflow automation software",
        "target_customer": "Mid-market companies"
    }

    print(process_lead(sample_lead))
