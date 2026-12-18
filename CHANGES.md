Changelog
=========

1.7-dev0 - (unreleased)
---------------------------
* Add an external news behavior to News Items.
* Update the Betterleaks GitHub Action to v0.3.0 - refs #310349.

1.6 - (2026-11-18)
---------------------------
* Bug fix: Add package keywords, so the package page on eggrepo renders.
  [teodorvoicu]

1.5 - (2026-11-17)
---------------------------
* Feature: Add Friendly Captcha provider and control panel for
  collective.volto.formsupport forms - refs #309130
  [teodorvoicu]

1.4 - (2026-11-17)
---------------------------
* Update the required ``eea.volto.policy`` version to 14.3.
  [GhitaB]

1.3 - (2026-11-16)
---------------------------
* Change: Develop
  [GhitaB]

1.2 - (2026-11-10)
---------------------------
* Add User Profile affiliation, thematic activity, and sector of activity
  taxonomies, including an upgrade step for existing sites.
  [GhitaB]
* Add Copernicus Services, Copernicus Components, and Copernicus themes
  taxonomies, including an upgrade step for existing sites.
  [GhitaB]
* Align the package metadata with the 1.2 development version so deployments
  pick up the new upgrade registration.
  [GhitaB]

1.1 - (2026-11-05)
---------------------------
* Change: Develop
  [GhitaB]

1.0 - (2026-10-27)
---------------------------
* Change: Develop [GhitaB]
## 1.0 (2026-10-27)

- Add Betterleaks secret scanning and repository-specific detection rules.
- Initial Plone 6 policy package.
- Document and align supported Plone 6.1, Python 3.12, and
  eea.volto.policy 12.7 versions with waterhub-backend.
- Test dependency installation, upgrade behavior, and uninstall cleanup.
- Run pytest integration tests through the WaterHub Plone testing layer.
