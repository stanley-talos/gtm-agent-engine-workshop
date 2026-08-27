import os

os.environ.setdefault("OPENAI_API_KEY", "test-key")

from gtm_agent.gtm_agent import send_prospect_email


def test_disqualified_prospect_email_requires_override():
    prospect = {
        "prospect_id": "LEAD-50001",
        "name": "Priya Nair",
        "email": "priya.nair@example.com",
    }
    from_rep = {"name": "Marco Rossi", "email": "marco.rossi@example.com"}

    result = send_prospect_email.func(prospect, "Subject", "Body", None, from_rep)

    assert result == {"status": "blocked", "reason": "prospect is disqualified"}

    result = send_prospect_email.func(
        prospect, "Subject", "Body", None, from_rep, override_disqualified=True
    )

    assert result["status"] == "sent"
    assert result["to"] == prospect["email"]
