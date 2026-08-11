# © 2022 Florian Kantelberg - initOS GmbH
# © 2026 Harsh Pandav
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Dark Mode (Community)",
    "summary": "Dark mode for the whole Odoo 20 Community backend",
    "license": "AGPL-3",
    "version": "1.0.0",
    "website": "https://harshpandav.dev",
    "author": "Harsh Pandav",
    "maintainers": ["harshpandav"],
    "depends": ["web"],
    "excludes": ["web_enterprise"],
    "installable": True,
    "assets": {
        "web.assets_backend": [
            "web_dark_mode_community/static/src/js/switch_item.esm.js",
        ],
        "web.assets_backend_lazy_dark": [
            ("include", "web.assets_variables_dark"),
            ("include", "web.assets_backend_helpers_dark"),
        ],
        "web.assets_variables_dark": [
            (
                "before",
                "web/static/src/scss/primary_variables.scss",
                "web_dark_mode_community/static/src/scss/primary_variables.dark.scss",
            ),
            (
                "before",
                "web/static/src/scss/secondary_variables.scss",
                "web_dark_mode_community/static/src/scss/secondary_variables.dark.scss",
            ),
            (
                "before",
                "web/static/src/**/*.variables.scss",
                "web_dark_mode_community/static/src/**/*.variables.dark.scss",
            ),
        ],
        "web.assets_backend_helpers_dark": [
            (
                "before",
                "web/static/src/scss/bootstrap_overridden.scss",
                "web_dark_mode_community/static/src/scss/bootstrap_overridden.dark.scss",
            ),
            (
                "after",
                "web/static/lib/bootstrap/scss/_functions.scss",
                "web_dark_mode_community/static/src/scss/bs_functions_overrides.dark.scss",
            ),
        ],
        "web.assets_web_dark": [
            ("include", "web.assets_variables_dark"),
            ("include", "web.assets_backend_helpers_dark"),
            "web_dark_mode_community/static/src/**/*.dark.scss",
        ],
    },
    "data": [
        "views/res_users_views.xml",
    ],
}
