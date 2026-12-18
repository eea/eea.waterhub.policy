"""Policy installation tests."""

import pytest
from collective.taxonomy.interfaces import ITaxonomy
from plone import api
from plone.browserlayer.utils import registered_layers
from Products.CMFCore.utils import getToolByName

from eea.waterhub.policy.interfaces import IWaterHubPolicyLayer

from .layer import WATERHUB_POLICY_INTEGRATION_TESTING


class TestSetup:
    """Verify the default and uninstall profiles."""

    layer = WATERHUB_POLICY_INTEGRATION_TESTING

    @pytest.fixture(autouse=True)
    def _integration_layer(self, integration):
        """Run every setup test inside the policy integration layer."""

    def test_package_is_installed(self):
        portal = self.layer["portal"]
        setup_tool = getToolByName(portal, "portal_setup")
        profile = "eea.waterhub.policy:default"
        assert setup_tool.getLastVersionForProfile(profile) != "unknown"

    def test_browser_layer_is_installed(self):
        assert IWaterHubPolicyLayer in registered_layers()

    def test_eea_volto_policy_dependency_is_installed(self):
        portal = self.layer["portal"]
        setup_tool = getToolByName(portal, "portal_setup")
        profile = "eea.volto.policy:default"
        assert setup_tool.getLastVersionForProfile(profile) != "unknown"

    @pytest.mark.parametrize(
        ("name", "title", "expected_terms"),
        (
            ("copernicus_services", "Copernicus Services", 6),
            ("copernicus_components", "Copernicus Components", 26),
            ("copernicus_themes", "Copernicus themes", 36),
            ("user_profile_affiliation", "User Profile: AFFILIATION", 11),
            (
                "user_profile_thematic_activity",
                "User Profile: THEMATIC ACTIVITY",
                16,
            ),
            (
                "user_profile_sector_of_activity",
                "User Profile: SECTOR OF ACTIVITY",
                6,
            ),
        ),
    )
    def test_copernicus_taxonomy_is_installed(self, name, title, expected_terms):
        portal = self.layer["portal"]
        taxonomy = portal.getSiteManager().queryUtility(
            ITaxonomy, name=f"collective.taxonomy.{name}"
        )

        assert taxonomy is not None
        assert taxonomy.title == title
        assert len(taxonomy.data["en"]) == expected_terms

    def test_taxonomy_upgrade_is_available_from_profile_1001(self):
        portal = self.layer["portal"]
        setup_tool = getToolByName(portal, "portal_setup")
        profile = "eea.waterhub.policy:default"

        setup_tool.setLastVersionForProfile(profile, "1001")
        upgrades = setup_tool.listUpgrades(profile, simple=True)
        setup_tool.setLastVersionForProfile(profile, "1005")

        assert [step.dest for step in upgrades] == [
            ("1002",),
            ("1003",),
            ("1004",),
            ("1005",),
        ]
        assert [step.title for step in upgrades] == [
            "Import the Copernicus taxonomies",
            "Import the User Profile taxonomies",
            "Install Friendly Captcha form support",
            "Enable external news",
        ]

    def test_user_profile_upgrade_is_available_from_profile_1002(self):
        portal = self.layer["portal"]
        setup_tool = getToolByName(portal, "portal_setup")
        profile = "eea.waterhub.policy:default"

        setup_tool.setLastVersionForProfile(profile, "1002")
        upgrades = setup_tool.listUpgrades(profile, simple=True)
        setup_tool.setLastVersionForProfile(profile, "1005")

        assert [step.dest for step in upgrades] == [("1003",), ("1004",), ("1005",)]
        assert upgrades[0].title == "Import the User Profile taxonomies"
        assert upgrades[1].title == "Install Friendly Captcha form support"

    def test_external_news_behavior_is_enabled(self):
        portal = self.layer["portal"]
        fti = portal.portal_types["News Item"]
        assert "waterhub.external_news" in fti.behaviors
        with api.env.adopt_roles(["Manager"]):
            news = api.content.create(container=portal, type="News Item", title="News")
        assert not news.external_news
        assert news.external_url is None

    def test_formsupport_dependency_is_installed(self):
        portal = self.layer["portal"]
        setup_tool = getToolByName(portal, "portal_setup")
        profile = "collective.volto.formsupport:default"
        assert setup_tool.getLastVersionForProfile(profile) != "unknown"

    def test_friendly_captcha_settings_are_registered(self):
        prefix = "eea.waterhub.policy.friendly_captcha"
        assert api.portal.get_registry_record(f"{prefix}.site_key") == ""
        assert api.portal.get_registry_record(f"{prefix}.secret") == ""

    def test_friendly_captcha_controlpanel_is_registered(self):
        portal = self.layer["portal"]
        controlpanel = getToolByName(portal, "portal_controlpanel")
        actions = [action.getId() for action in controlpanel.listActions()]
        assert "friendly-captcha-controlpanel" in actions

    def test_uninstall_profile_cleans_up_only_waterhub_configuration(self):
        portal = self.layer["portal"]
        setup_tool = getToolByName(portal, "portal_setup")
        setup_tool.runAllImportStepsFromProfile("profile-eea.waterhub.policy:uninstall")
        assert IWaterHubPolicyLayer not in registered_layers()
        controlpanel = getToolByName(portal, "portal_controlpanel")
        actions = [action.getId() for action in controlpanel.listActions()]
        assert "friendly-captcha-controlpanel" not in actions
        assert (
            setup_tool.getLastVersionForProfile("eea.volto.policy:default") != "unknown"
        )
