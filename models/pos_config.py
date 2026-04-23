# -*- coding: utf-8 -*-
#################################################################################
#
#   Copyright (c) 2016-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
#################################################################################
from odoo import api, fields, models

class PosConfig(models.Model):
    _inherit = 'pos.config'

    isrfid_enable = fields.Boolean(string='Login by RFID', help='Allow to login PoS by RFID', default=False)
    enable_ordervalidation_by_rfid = fields.Boolean(string='Enable POS order validation by RFID', default=False)
    order_validate_without_rfid = fields.Boolean(string='Manager\'s Order Validation Without RFID')

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    pos_isrfid_enable = fields.Boolean(related='pos_config_id.isrfid_enable', readonly=False)    
    pos_enable_ordervalidation_by_rfid = fields.Boolean(related="pos_config_id.enable_ordervalidation_by_rfid",readonly=False)
    pos_order_validate_without_rfid = fields.Boolean(related="pos_config_id.order_validate_without_rfid",readonly=False)

    @api.onchange('pos_enable_ordervalidation_by_rfid','pos_order_validate_without_rfid')
    def on_change_enable_ordervalidation_by_rfid(self):
        for rec in self:
            if not rec.pos_enable_ordervalidation_by_rfid:
                rec.pos_order_validate_without_rfid = False
