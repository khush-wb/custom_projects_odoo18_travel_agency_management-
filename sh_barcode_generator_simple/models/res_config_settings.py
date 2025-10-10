# -*- coding: utf-8 -*-
##############################################################################
#
#    OpenERP, Open Source Management Solutions
#    Copyright (C) Wan Buffer Solution (<https://wanbuffer.com/>).
#
#    For Module Support : info@wanbuffer.com or Call : +91 9638442270
#
##############################################################################

from odoo.exceptions import ValidationError
from odoo import fields, models, api, _
import logging
_logger = logging.getLogger(__name__)

class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    generate_barcode_on_product = fields.Boolean(
        string="Generate Product Barcode On Product Create?",
        related="company_id.generate_barcode_on_product",
        readonly=False,
    )

    enable_prefix_suffix = fields.Boolean(
        string="Add Prefix and Suffix",
        related="company_id.enable_prefix_suffix",
        readonly=False,
    )

    sh_barcode_type = fields.Selection(
        related="company_id.sh_barcode_type",
        string="Barcode-Type (Product)",
        readonly=False,
    )

    add_prefix = fields.Char(
        string="Prefix",
        related="company_id.add_prefix",
        readonly=False,
    )

    add_suffix = fields.Char(
        string="Suffix",
        related="company_id.add_suffix",
        readonly=False,
    )

    # ADD THIS NEW ONCHANGE METHOD
    @api.onchange('generate_barcode_on_product')
    def _onchange_generate_barcode_on_product(self):
        """Auto clear all related fields when main option is enabled or disabled"""
        if not self.generate_barcode_on_product:
            # Clear all related fields when enabled
            self.enable_prefix_suffix = False
            self.add_prefix = False
            self.add_suffix = False
            
    # ADD THIS NEW ONCHANGE METHOD
    @api.onchange('enable_prefix_suffix')
    def _onchange_enable_prefix_suffix(self):
        """Clear prefix/suffix when this option is disabled"""
        if not self.enable_prefix_suffix:
            self.add_prefix = False
            self.add_suffix = False

    # ADD THIS NEW ONCHANGE METHOD
    @api.onchange('add_prefix')
    def _onchange_add_prefix(self):
        """Auto-clear suffix when prefix is entered"""
        if self.add_prefix:
            self.add_suffix = False

    # ADD THIS NEW ONCHANGE METHOD
    @api.onchange('add_suffix')
    def _onchange_add_suffix(self):
        """Auto-clear prefix when suffix is entered"""
        if self.add_suffix:
            self.add_prefix = False

    @api.constrains('enable_prefix_suffix', 'add_prefix', 'add_suffix')
    def _check_prefix_suffix(self):
        for company in self:
            # Only check when checkbox is True
            if company.enable_prefix_suffix:
                prefix = (company.add_prefix or "").strip()
                suffix = (company.add_suffix or "").strip()

                # If both fields are empty
                if not prefix and not suffix:
                    raise ValidationError(
                        _("Please enter at least a Prefix or a Suffix when 'Add Prefix and Suffix' is enabled.")
                    )
