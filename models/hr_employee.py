# -*- coding: utf-8 -*-
#################################################################################
#
#   Copyright (c) 2016-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
#################################################################################
import hashlib
from odoo.exceptions import UserError, ValidationError
from odoo import api, fields, models,_

class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    rfid_code = fields.Char(string="RFID code", help="RFID code used for employee identification.", groups="hr.group_hr_user", copy=False)

    def get_barcodes_and_pin_hashed(self):
        if not self.env.user.has_group('point_of_sale.group_pos_user'):
            return []
        # Apply visibility filters (record rules)
        visible_emp_ids = self.search([('id', 'in', self.ids)])
        employees_data = self.sudo().search_read([('id', 'in', visible_emp_ids.ids)], ['barcode', 'pin','rfid_code'])

        for e in employees_data:
            e['barcode'] = hashlib.sha1(e['barcode'].encode('utf8')).hexdigest() if e['barcode'] else False
            e['pin'] = hashlib.sha1(e['pin'].encode('utf8')).hexdigest() if e['pin'] else False
            e['rfid_code'] = hashlib.sha1(e['rfid_code'].encode('utf8')).hexdigest() if e['rfid_code'] else False
        return employees_data

    @api.model
    def _load_pos_data_fields(self, config_id):
        result = super(HrEmployee,self)._load_pos_data_fields(config_id)
        result.append('rfid_code')
        return result
        
    @api.constrains('rfid_code')
    def _check_rfid_code(self):
        temp = self.search_count([('rfid_code','=',self.rfid_code),('rfid_code','!=','')])
        if temp>1:
            raise ValidationError(_('The operation cannot be completed: The RFID Code must be unique, this one is already assigned to another employee.'))
