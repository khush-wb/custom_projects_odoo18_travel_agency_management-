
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
from odoo import api, models

class ShProductProduct(models.Model):
    _inherit = 'product.product'

    def action_generate_barcode_image(self):
        self.ensure_one()
        if self.barcode:
            img_barcode = self.env['ir.actions.report'].barcode(
                'Code128', self.barcode, width=500, height=90, humanreadable=0)
            self.sh_product_barcode_img = base64.b64encode(img_barcode)

    def action_generate_barcode(self):
        if self:
            for rec in self:
                # Generate base EAN codes 
                ean = sh_barcode.generate_ean(self.env.company.sh_barcode_type)
                
                # Apply prefix/suffix logic
                final_barcode = self._apply_prefix_suffix(ean)
                
                rec.barcode = final_barcode  
                rec.generate_barcode_image(final_barcode)

    def _apply_prefix_suffix(self, base_barcode):
        """Apply prefix/suffix based on company settings"""
        company = self.env.company
        
        # Check if prefix/suffix is enabled
        if company.enable_prefix_suffix:
            if company.add_prefix and company.add_prefix.strip():
                # Add prefix at the beginning
                return company.add_prefix +"-"+ base_barcode
            elif company.add_suffix and company.add_suffix.strip():
                # Add suffix at the end
                return base_barcode +"-"+ company.add_suffix
        print("No Prefix/Suffix applied", base_barcode)
        return base_barcode

    def generate_barcode_image(self, ean):
        # generate Barcode image
        try:
            ean_barcode = self.env['ir.actions.report'].barcode(
                'EAN13', ean, width=500, height=90, humanreadable=0)
            if ean_barcode:
                self.sh_product_barcode_img = base64.b64encode(ean_barcode)

        except (ValueError, AttributeError):
            raise werkzeug.exceptions.HTTPException(
                description='Cannot convert into barcode.')

    @api.model_create_multi
    def create(self, vals_list):
        res = super(ShProductProduct, self).create(vals_list)
        if self.env.user.has_groups('sh_barcode_generator_simple.group_barcode_generator') and self.env.company.generate_barcode_on_product:
            # Filter out no barcode products
            barcode_not_generated_product = res.filtered(
                lambda product: not product.barcode)
            for product in barcode_not_generated_product:
                # Generate base EAN code
                ean = sh_barcode.generate_ean(self.env.company.sh_barcode_type)
                
                # Apply prefix/suffix logic
                final_barcode = product._apply_prefix_suffix(ean)
                
                product.barcode = final_barcode
                product.generate_barcode_image(final_barcode)

        return res

