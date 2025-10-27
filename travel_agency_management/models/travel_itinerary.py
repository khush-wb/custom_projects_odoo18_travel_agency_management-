
# -*- coding: utf-8 -*-

from odoo import models, fields, api

class TravelItinerary(models.Model):
    _name = 'travel.itinerary'
    _description = 'Travel Itinerary'

    name = fields.Char(string='Name', required=True)
    package_id = fields.Many2one('travel.package', string='Package', required=True)
    day = fields.Integer(string='Day', required=True)
    description = fields.Text(string='Description')
    start_time = fields.Float(string='Start Time')
    end_time = fields.Float(string='End Time')
