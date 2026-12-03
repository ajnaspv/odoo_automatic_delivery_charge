from odoo import api, fields, models, tools, Command


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        """SO Confirm action overridden
        If total untaxed amt < 1500, Delivery product added
        return the normal flow"""
        if self.amount_untaxed < 1500:
            delivery_product = self.env.ref('sale_order_auto_delivery_charge.demo_delivery_product_1').id
            self.write({
                'order_line': [
                    Command.create({'product_id': delivery_product, 'product_uom_qty': 1})
                ],
            })
        return super().action_confirm()