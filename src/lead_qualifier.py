
def qualify_lead(lead):
    """
    Score a company based on predefined ICP criteria.
    """

    score = 0
    reasons = []

    # Check industry
    if lead.get("industry") == "B2B SaaS":
        score += 40
        reasons.append("Matches target industry")

    # Check company size
    employees = lead.get("employees", 0)

    if 50 <= employees <= 500:
        score += 30
        reasons.append("Matches target company size")

    # Check target customer
    if lead.get("target_customer") == "Mid-market companies":
        score += 30
        reasons.append("Matches target customer profile")

    # Determine qualification
    if score >= 70:
        status = "Qualified"
    elif score >= 40:
        status = "Potential"
    else:
        status = "Not Qualified"

    return {
        "company": lead.get("company", "Unknown"),
        "score": score,
        "status": status,
        "reasons": reasons
    }


if __name__ == "__main__":

    sample_lead = {
        "company": "Acme Software",
        "industry": "B2B SaaS",
        "employees": 120,
        "description": "Provides workflow automation software",
        "target_customer": "Mid-market companies"
    }

    result = qualify_lead(sample_lead)

    print("Lead Qualification Result:")
    print(result)
