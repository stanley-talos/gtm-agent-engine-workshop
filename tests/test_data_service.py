import os

import pytest

os.environ.setdefault("OPENAI_API_KEY", "test")

from gtm_agent import data_service
from gtm_agent.gtm_agent import build_prospect_profile


@pytest.fixture
def clean_prospect_state():
    prospect_id = "LEAD-39002"
    original_stack = list(data_service.PROSPECTS[prospect_id]["tech_stack"])
    data_service.PROSPECTS[prospect_id]["tech_stack"] = list(original_stack)
    data_service._PROFILES.pop(prospect_id, None)
    yield prospect_id
    data_service.PROSPECTS[prospect_id]["tech_stack"] = original_stack
    data_service._PROFILES.pop(prospect_id, None)


def test_update_prospect_info_persists_and_invalidates_profile(clean_prospect_state):
    prospect_id = clean_prospect_state

    build_prospect_profile.invoke({"prospect_id": prospect_id})
    result = data_service.update_prospect_info(prospect_id, "Terraform")

    assert "Terraform" in result["tech_stack"]
    assert "Terraform" in data_service.fetch_tech_stack(prospect_id)
    profile = build_prospect_profile.invoke({"prospect_id": prospect_id})
    assert "Terraform" in profile["prospect_profile"]["tech_stack"]
