/* Copyright (c) 2016-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>) */
/* See LICENSE file for full copyright and licensing details. */
/* License URL : <https://store.webkul.com/license.html/> */
import { Component } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { _t } from "@web/core/l10n/translation";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { Dialog } from "@web/core/dialog/dialog";
import { usePos } from "@point_of_sale/app/store/pos_hook";

export class RfidScanPopup extends Component {
    static template = "odooextra_posauth_native_rfidlogin.RfidScanPopup";
    static components = { Dialog };
    setup() {
        super.setup();
        this.dialog = useService("dialog");
        this.barcode = useService("barcode");
        this.pos = usePos();
        this.barcode.bus.addEventListener("barcode_scanned", (ev) => {
            if(this.validateCashierRfid(ev.detail.barcode)){
                this.confirm()
            } else {
                setTimeout(()=>{
                    $('button.o_notification_close').click()
                },100)
                this.props.close();
                this.dialog.add(AlertDialog,{
                    body: _t('You are not allowed to validate this order.'),
                    title: _t('Invalid User !')
                })
            }    
        });
    }
    confirm() {
        this.props.getPayload(true);
        this.props.close();
    }
    validateCashierRfid(code){
        let employee = this.pos.models['hr.employee'].find(emp=> emp.rfid_code == code)
        return employee && employee === this.pos.get_cashier() ? true :false;
    }
}

