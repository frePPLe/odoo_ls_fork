from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    action = env.ref("frepple.action_frepple_web")
    group = env.ref("frepple.frepple_user")
    action.write({"groups_id": [(4, group.id)]})
