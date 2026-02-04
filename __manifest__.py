# -*- coding: utf-8 -*-
{
    'name': "dark_mode",

    'summary': "Toggle theme",

    'description': """
Change the theme to either light or dark on your preference
    """,

    'author': "Aman Manandhar",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base','web'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    'assets':{
        'web.assets_backend': [
            'dark_mode/static/src/js/dark_mode.js',
            'dark_mode/static/src/xml/dark_mode.xml',
            'dark_mode/static/src/xml/extend_navbar.xml',
            'dark_mode/static/src/scss/dark_mode.scss',
        ]
    },
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}

