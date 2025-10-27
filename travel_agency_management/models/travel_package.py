
# -*- coding: utf-8 -*-

from odoo import models, fields, api

class TravelPackage(models.Model):
    _name = 'travel.package'
    _description = 'Travel Package'

    name = fields.Char(string='Name', required=True)
    destination = fields.Char(string='Destination', required=True)
    duration = fields.Integer(string='Duration (Days)', required=True)
    description = fields.Text(string='Description')
    hotel_cost = fields.Float(string='Hotel Cost')
    transport_cost = fields.Float(string='Transport Cost')
    meal_cost = fields.Float(string='Meal Cost')
    activities_cost = fields.Float(string='Activities Cost')
    available_from = fields.Date(string='Available From')
    available_to = fields.Date(string='Available To')
    total_seats = fields.Integer(string='Total Seats')
    commission = fields.Float(string='Commission (%)')
    total_cost = fields.Float(string='Total Cost', compute='_compute_total_cost', store=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('expired', 'Expired'),
    ], string='State', default='draft')

    booking_ids = fields.One2many('travel.booking', 'package_id', string='Bookings')
    itinerary_ids = fields.One2many('travel.itinerary', 'package_id', string='Itineraries')

    @api.depends('hotel_cost', 'transport_cost', 'meal_cost', 'activities_cost')
    def _compute_total_cost(self):
        for package in self:
            package.total_cost = package.hotel_cost + package.transport_cost + package.meal_cost + package.activities_cost
