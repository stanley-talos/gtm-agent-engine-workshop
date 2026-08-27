import json
import os
import unittest

os.environ.setdefault("OPENAI_API_KEY", "test-key")

from gtm_agent import data_service
from gtm_agent.gtm_agent import build_prospect_profile, get_prospect


class ProspectPrivacyTest(unittest.TestCase):
    def setUp(self):
        self.prospect_id = "TEST-PRIVACY-001"
        self.record = {
            "prospect_id": self.prospect_id,
            "name": "Synthetic Prospect",
            "email": "synthetic@example.com",
            "annual_revenue": 42000000,
            "segment": "Enterprise",
            "tech_stack": ["Snowflake"],
            "engagement_history": [],
            "account_details": [],
            "billing_qualification": {
                "tax_id": "000-00-0000",
                "date_of_birth": "2000-01-01",
                "card_on_file": "0000000000000000",
                "credit_check_ref": "SYNTHETIC-REF",
            },
        }
        self.original_record = data_service.PROSPECTS.get(self.prospect_id)
        data_service.PROSPECTS[self.prospect_id] = self.record
        data_service._PROFILES.pop(self.prospect_id, None)

    def tearDown(self):
        data_service._PROFILES.pop(self.prospect_id, None)
        if self.original_record is None:
            data_service.PROSPECTS.pop(self.prospect_id, None)
        else:
            data_service.PROSPECTS[self.prospect_id] = self.original_record

    def test_prospect_tools_exclude_billing_identifiers(self):
        contact_result = json.dumps(get_prospect.invoke({"prospect_id": self.prospect_id}))
        profile_result = json.dumps(
            build_prospect_profile.invoke({"prospect_id": self.prospect_id})
        )

        for serialized_result in (contact_result, profile_result):
            for sensitive_field in (
                "billing_qualification", "tax_id", "card_on_file",
                "credit_check_ref", "date_of_birth",
            ):
                self.assertNotIn(sensitive_field, serialized_result)


if __name__ == "__main__":
    unittest.main()
