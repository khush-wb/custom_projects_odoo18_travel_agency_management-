{
    'name': 'Travel Agency Management',
    'version': '1.0',
    'category': 'Services/Travel',
    'summary': 'Manage Travel Packages, Bookings, and Itineraries',
    'description': """
        A backend-only Travel Management module to manage tour packages, 
        customer bookings, and travel itineraries.
    """,
    'author': 'Khush',
    'website': 'https://www.google.com',
    'depends': ['base', 'contacts', 'sale_management', 'account', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/booking_sequence.xml',
        'views/travel_package_views.xml',
        'views/travel_booking_views.xml',
        'views/travel_itinerary_views.xml',
        'views/travel_menus.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
