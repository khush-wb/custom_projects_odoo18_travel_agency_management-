
# -*- coding: utf-8 -*-

from odoo import models, fields, api

class TravelBooking(models.Model):
    _name = 'travel.booking'
    _description = 'Travel Booking'

    name = fields.Char(string='Booking Reference', required=True, copy=False, readonly=True, index=True, default='New')
    package_id = fields.Many2one('travel.package', string='Package', required=True)
    customer_id = fields.Many2one('res.partner', string='Customer', required=True)
    booking_date = fields.Date(string='Booking Date', default=fields.Date.context_today)
    num_travelers = fields.Integer(string='Number of Travelers', default=1)
    total_price = fields.Float(string='Total Price', compute='_compute_total_price', store=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ], default='draft')
    sale_order_id = fields.Many2one('sale.order', string='Sale Order')
    invoice_id = fields.Many2one('account.move', string='Invoice')

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('travel.booking') or 'New'
        return super(TravelBooking, self).create(vals)

    @api.depends('package_id', 'num_travelers')
    def _compute_total_price(self):
        for booking in self:
            if booking.package_id:
                booking.total_price = booking.package_id.total_cost * booking.num_travelers
            else:
                booking.total_price = 0.0
