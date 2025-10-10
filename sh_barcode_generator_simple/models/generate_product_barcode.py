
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
from odoo import fields, models, _
from odoo.exceptions import UserError

class GenerateProductBarcode(models.Model):
    _name = 'generate.product.barcode'
    _description = 'Generate Product Barcode'

    # Generate Barcode for Existing Product
    overwrite_existing = fields.Boolean("Overwrite Barcode If Exists")

    def generate_barcode(self):
        if self.env.user.has_groups('sh_barcode_generator_simple.group_barcode_generator'):

            context = dict(self._context or {})
            active_ids = context.get('active_ids', []) or []
            active_model = context.get('active_model', []) or []

            if active_model == 'product.product':
                for record in self.env['product.product'].browse(active_ids):
                    
                    if record.id:
                        # Generate base barcode
                        base_barcode = sh_barcode.generate_ean(
                            self.env.company.sh_barcode_type)
                        
                        # Use record's own method - DRY principle
                        new_barcode = record._apply_prefix_suffix(base_barcode)
                        
                        if self.overwrite_existing:
                            record.barcode = new_barcode
                            record.generate_barcode_image(new_barcode)  
                        else:
                            if not record.barcode:
                                record.barcode = new_barcode
                                record.generate_barcode_image(new_barcode)

            elif active_model == 'product.template':
                for record in self.env['product.template'].browse(active_ids):
                    
                    if record.id:
                        # Generate base barcode
                        base_barcode = sh_barcode.generate_ean(
                            self.env.company.sh_barcode_type)
                        
                        # Use delegation to product.product method
                        new_barcode = self._apply_prefix_suffix_delegated(base_barcode)
                        
                        if self.overwrite_existing:
                            record.barcode = new_barcode
                            record.generate_barcode_image(new_barcode)
                        else:
                            if not record.barcode:
                                record.barcode = new_barcode
                                record.generate_barcode_image(new_barcode)

            return {'type': 'ir.actions.act_window_close'}

        else:
            raise UserError(
                _("You don't have rights to generate product barcode"))

    def _apply_prefix_suffix_delegated(self, base_barcode):
        """Delegate to product.product method - avoid duplication"""
        # Create a temporary product.product instance to use its methods
        temp_product = self.env['product.product']
        return temp_product._apply_prefix_suffix(base_barcode)
