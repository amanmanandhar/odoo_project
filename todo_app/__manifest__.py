# -*- coding: utf-8 -*-
{
    'name': "todo_app",

    'summary': "Task 2 od creating the Todo App",

    'description': """
Todo app from the client action in a single page
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['web','base'],

    # always loaded
    'data': [
         'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'views/todo_action.xml',
        'views/todo_menu.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'todo_app/static/src/js/todo_app.js',
            'todo_app/static/src/xml/todo_app.xml',
        ],
    },
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}

