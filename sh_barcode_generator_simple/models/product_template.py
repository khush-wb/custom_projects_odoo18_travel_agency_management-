
# -- coding: utf-8 --
##############################################################################
#
#    OpenERP, Open Source Management Solution
#    Copyright (C) Wan Buffer Solution (<https://wanbuffer.com/>).
#
#    For Module Support : info@wanbuffer.com  or Call : +91 9638442270
#
##############################################################################


from . import sh_barcode
import base64
import werkzeug.exceptions
from odoo import  fields, models



class ProductTemplate(models.Model):
    _inherit = 'product.template'

    sh_product_barcode_img = fields.Binary(
        string="Barcode Image", readonly=True)

    def action_generate_barcode_image(self):
        self.ensure_one()
        if self.barcode:
            img_barcode = self.env['ir.actions.report'].barcode(
                'Code128', self.barcode, width=500, height=90, humanreadable=0)
            self.sh_product_barcode_img = base64.b64encode(img_barcode)

    def generate_barcode_image(self, ean):
        # generate Barcode images
        try:
            ean_barcode = self.env['ir.actions.report'].barcode(
                'EAN13', ean, width=500, height=90, humanreadable=0)
            if ean_barcode:
                self.sh_product_barcode_img = base64.b64encode(ean_barcode)

        except (ValueError, AttributeError):
            raise werkzeug.exceptions.HTTPException(
                description='Cannot convert into barcode.')

    def action_generate_barcode(self):
        if self:
            for rec in self:
                ean = sh_barcode.generate_ean(self.env.company.sh_barcode_type)
                env=self.env['product.product'].with_context(active_id=rec.id)
                rec.barcode = env._apply_prefix_suffix(ean)
                rec.generate_barcode_image(ean)
