# -*- coding: utf-8 -*-
##############################################################################
#
#    OpenERP, Open Source Management Solutions
#    Copyright (C) Wan Buffer Solution (<https://wanbuffer.com/>).
#
#    For Module Support : info@wanbuffer.com or Call : +91 9638442270
#
##############################################################################

from odoo import fields, models, api
import logging
_logger = logging.getLogger(__name__)
from odoo.exceptions import ValidationError

class ResCompany(models.Model):
    _inherit = "res.company"

    generate_barcode_on_product = fields.Boolean(
        string="Generate Product Barcode On Product Create?"
    )

    enable_prefix_suffix = fields.Boolean(
        string="Add Prefix and Suffix"
    )

    sh_barcode_type = fields.Selection([
        ('code128', 'Code 128'),
        ('code39', 'Code 39'),
        ('ean', 'EAN'),
        ('ean13', 'EAN-13'),
        ('ean8', 'EAN-8'),
        ('isbn10', 'ISBN10'),
        ('issn', 'ISSN'),
        ('pzn', 'PZN'),
        ('upca', 'UPCA')
    ], string='Barcode-Type (Product)' ,default='ean13')

    add_prefix = fields.Char(string="Prefix")
    add_suffix = fields.Char(string="Suffix")

    @api.constrains('sh_barcode_type')
    def onchange_sh_barcode_type(self):
        for rec in self:
            if not rec.sh_barcode_type or rec.sh_barcode_type == '':
                raise ValidationError("Barcode Type cannot be blank. Please select a valid Barcode Type.")
            