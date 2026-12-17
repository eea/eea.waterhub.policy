"""Upgrade steps for eea.waterhub.policy."""


def install_eea_volto_policy(context):
    """Install the EEA Volto policy on existing WaterHub sites."""
    context.runAllImportStepsFromProfile("profile-eea.volto.policy:default")


def import_copernicus_taxonomies(context):
    """Import the Copernicus taxonomies from the WaterHub profile."""
    context.runImportStepFromProfile(
        "profile-eea.waterhub.policy:default", "collective.taxonomy"
    )


def import_user_profile_taxonomies(context):
    """Import the User Profile taxonomies from the WaterHub profile."""
    context.runImportStepFromProfile(
        "profile-eea.waterhub.policy:default", "collective.taxonomy"
    )


def install_friendly_captcha(context):
    """Install form support and the Friendly Captcha settings."""
    context.runAllImportStepsFromProfile("profile-collective.volto.formsupport:default")
    context.runImportStepFromProfile(
        "profile-eea.waterhub.policy:default", "plone.app.registry"
    )
    context.runImportStepFromProfile(
        "profile-eea.waterhub.policy:default", "controlpanel"
    )


def enable_external_news(context):
    """Enable the external news behavior on existing sites."""
    context.runImportStepFromProfile("profile-eea.waterhub.policy:default", "typeinfo")
