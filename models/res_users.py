# © 2022 Florian Kantelberg - initOS GmbH
# © 2026 Liam Noonan - Pyxiris
# © 2026 Harsh Pandav
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).


from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    dark_mode = fields.Boolean(
        related="res_users_settings_id.dark_mode",
        readonly=False,
        string="Dark Mode",
    )
    dark_mode_device_dependent = fields.Boolean(
        related="res_users_settings_id.dark_mode_device_dependent",
        readonly=False,
        string="Device Dependent Dark Mode",
    )
    # SELF_READABLE_FIELDS / SELF_WRITEABLE_FIELDS are gone in 20: self-access on
    # res.users is granted by ir.access (res_users_rule_write_self) and narrowed
    # per field with `groups=`. Both fields are unrestricted, so nothing to declare.
