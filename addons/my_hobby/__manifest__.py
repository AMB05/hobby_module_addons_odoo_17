# -*- coding: utf-8 -*-
{
    'name': "my_hobby",

    'summary': "Input hobby and description hobby",

    'description': """
Input hobby and description hobby
    """,
    'author': "AMB05",
    'website': "https://github.com/AMB05",
    'category': 'sale',
    'version': '0.1',
    'depends': ['base','mail','web'],
    'data': [
        'security/ir.model.access.csv',
        'views/hobby_list_views.xml',
        'views/menu_master.xml',
        
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}

