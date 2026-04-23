# -*- coding: utf-8 -*-
##########################################################################
# Author : Webkul Software Pvt. Ltd. (<https://webkul.com/>;)
# Copyright(c): 2017-Present Webkul Software Pvt. Ltd.
# All Rights Reserved.
#
#
#
# This program is copyright property of the author mentioned above.
# You can`t redistribute it and/or modify it.
#
#
# You should have received a copy of the License along with this program.
# If not, see <https://store.webkul.com/license.html/>;
##########################################################################
{
    'name'          :   "MDCK: POS Employee RFID Login",
    'summary'       :   """
                            MDCK Auth | RFID-based cashier authentication for Odoo POS.
                        """,
    'category'      :   'Point of Sale',
    'version'       :   '1.0.1',
    "sequence"      :   1,
    "author"        :   "Webkul Software Pvt. Ltd.",
    "license"       :   "Other proprietary",
    "website"       :   "https://store.webkul.com",
    'description'   :   """
                            The POS Employee RFID Login module made this possible on Odoo POS.
                            The module offers a double authentication level to verify users while
                            logging in and to verify the right entries on the POS while proceeding
                            for the payments.
                        """,
    "live_test_url" :  "http://odoodemo.webkul.com/?module=odooextra_posauth_native_rfidlogin&custom_url=/pos/auto",
    'depends'       :   ['point_of_sale','pos_hr'],
    'data'          :   [
                            'views/res_config_settings_views.xml',
                            'views/hr_views.xml',
                        ],
    "demo"          :  [
                        'demo/demo.xml',
                        ],
    'assets'        :   {
                            'point_of_sale._assets_pos' : [
                                'web/static/lib/jquery/jquery.js',
                                'odooextra_posauth_native_rfidlogin/static/src/app/login_screen.js',
                                'odooextra_posauth_native_rfidlogin/static/src/app/RfidScanPopup.js',
                                'odooextra_posauth_native_rfidlogin/static/src/app/login_screen.xml',
                                'odooextra_posauth_native_rfidlogin/static/src/app/RfidScanPopup.xml',
                                'odooextra_posauth_native_rfidlogin/static/src/css/style.css',
                            ],
                        },
    "images"        :   ['static/description/banner.png'],
    'installable'   :   True,
    "application"   :   True,
    'auto_install'  :   False,
    "price"         :   99,
    "currency"      :   "USD",
    "pre_init_hook" :   "pre_init_check",
}
