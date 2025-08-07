# -*- coding: utf-8 -*-
{
    'name': "Custom_Email_Templates",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
Long description of module's purpose
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': [
        'base',
        'mail',
        'auth_signup',
        'auth_totp',  # <-- ADD THIS LINE
    ],
    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        
        # 'views/custom_mail_layout.xml',
        'views/custom_reset_password.xml',
        
       
    ],
    'post_init_hook': 'run_template_updates', 
    
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
   'application': False,
}

