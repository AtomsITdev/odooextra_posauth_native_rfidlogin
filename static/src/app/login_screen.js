/* Copyright (c) 2016-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>) */
/* See LICENSE file for full copyright and licensing details. */
/* License URL : <https://store.webkul.com/license.html/> */
import { patch } from "@web/core/utils/patch";
import { useService } from "@web/core/utils/hooks";
import { Navbar } from "@point_of_sale/app/navbar/navbar";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { makeAwaitable } from "@point_of_sale/app/store/make_awaitable_dialog";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { _t } from "@web/core/l10n/translation";
import { RfidScanPopup } from "@odooextra_posauth_native_rfidlogin/app/RfidScanPopup";
import { ProductScreen } from "@point_of_sale/app/screens/product_screen/product_screen";


patch(PaymentScreen.prototype, {
    setup() {
        super.setup(...arguments);
        this.numberBuffer = useService("number_buffer");
    },
    get _getNumberBufferConfig() {
        const res = super._getNumberBufferConfig;
        this.numberBuffer.reset();
        if (this.pos.config.enable_ordervalidation_by_rfid) {
            res["useWithBarcode"] = true;
        }
        return res;
    },
    async validateOrder(isForceValidate) {
        this.numberBuffer.capture();
        if (!this.pos.config.enable_ordervalidation_by_rfid) {
            return await super.validateOrder(...arguments);
        }
        if (this.pos.config.order_validate_without_rfid && this.pos.cashier._role == 'manager') {
            return await super.validateOrder(...arguments);
        }
        if (this.pos.config.cash_rounding) {
            if (!this.pos.get_order().check_paymentlines_rounding()) {
                this.dialog.add(AlertDialog, {
                    title: _t("Rounding error in payment lines"),
                    body: _t(
                        "The amount of your payment lines must be rounded to validate the transaction."
                    ),
                });
                return;
            }
        }
        /* add start*/
        else if (await (this._isOrderValid(isForceValidate) && this.pos.config.enable_ordervalidation_by_rfid)) {
            const confirmed = await makeAwaitable(this.dialog, RfidScanPopup, {});
            setTimeout(() => {
                $('button.o_notification_close').click()
            }, 100)
            if (!confirmed) return;
        }
        /* add end*/
        if (await this._isOrderValid(isForceValidate)) {
            // remove pending payments before finalizing the validation
            for (const line of this.paymentLines) {
                if (!line.is_done()) {
                    this.currentOrder.remove_paymentline(line);
                }
            }
            await this._finalizeValidation();
        }
    },
})

patch(Navbar.prototype, {
    setup() {
        super.setup();
        this.barcode = useService("barcode");
        if (this.pos.config.isrfid_enable) {
            this.barcode.bus.addEventListener("barcode_scanned", (ev) => {
                let employee = this.pos.models['hr.employee'].find(emp => emp.rfid_code == ev.detail.barcode)
                if (employee && employee !== this.pos.get_cashier()) {
                    this.pos.set_cashier(employee);
                    this.pos.hasLoggedIn = true;
                    // if(this.pos.mainScreen.component.name == 'LoginScreen'){
                    //     this.pos.showScreen('ProductScreen')
                    // }
                    if (this.pos.config.module_pos_restaurant && this.pos.models['pos.floor']) {
                        this.pos.showScreen('FloorScreen');
                    } else {
                        this.pos.showScreen('ProductScreen');
                    }
                    setTimeout(() => {
                        $('button.o_notification_close').click()
                    }, 100)
                }
            });
        }
    },
})


patch(ProductScreen.prototype, {
    async _barcodeProductAction(code) {
        if (this.pos.config.isrfid_enable) {
            let employee = this.pos.models['hr.employee'].find(emp => emp.rfid_code == code.code)
            if (employee) {
                return;
            }
        }
        await super._barcodeProductAction(code);
    }
});

