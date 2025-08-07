# -*- coding: utf-8 -*-
import logging
from odoo import api, SUPERUSER_ID

_logger = logging.getLogger(__name__)

def update_invite_template(env):
    """
    This function updates the body and subject of the standard user 
    invitation email template ('auth_signup.set_password_email') 
    with a modern, responsive design.
    """
    try:
        _logger.info("***** Updating User Invitation Template... *****")
        # Find the standard user invitation template
        template = env.ref('auth_signup.set_password_email', raise_if_not_found=True)
        _logger.info("***** Found template: %s *****", template.name)

        # --- Start of the new, attractive HTML body for the invitation ---
        body_html = """
<div style="background-color: #F4F4F4; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 14px; line-height: 1.6; margin: 0; padding: 0;">
    <table border="0" cellpadding="0" cellspacing="0" width="100%">
        <tr>
            <td></td>
            <td bgcolor="#FFFFFF" width="600" style="display: block !important; max-width: 600px !important; margin: 40px auto !important; clear: both !important;">
                <div style="max-width: 600px; margin: 0 auto; display: block; padding: 20px; border: 1px solid #E0E0E0; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
                    <table border="0" cellpadding="0" cellspacing="0" width="100%">
                        <!-- Company Logo -->
                        <tr>
                            <td align="center" style="padding-bottom: 20px;">
<img t-attf-src="{{ object.get_base_url() }}/web/image?model=res.company&amp;id={{ object.company_id.id }}&amp;field=logo" style="width: 150px; height: auto;" t-att-alt="object.company_id.name"/>         
                            </td>
                        </tr>

                        <!-- Main Content -->
                        <tr>
                            <td style="padding: 20px; border-top: 1px solid #E0E0E0;">
                                <table border="0" cellpadding="0" cellspacing="0" width="100%">
                                    <tr>
                                        <td style="padding-bottom: 20px;">
                                            <h2 style="font-family: 'Helvetica Neue', Helvetica, Arial, 'Lucida Grande', sans-serif; color: #333333; font-size: 22px; font-weight: bold; margin: 0 0 10px;">
                                                You're Invited!
                                            </h2>
                                            <p style="margin-bottom: 10px; font-size: 16px; color: #555;">
                                                Dear <t t-out="object.name or 'User'"/>,
                                            </p>
                                            <p style="margin-bottom: 20px; font-size: 16px; color: #555;">
                                                You have been invited to join <strong><t t-out="object.company_id.name or 'our team'"/></strong> on our platform.
                                            </p>
                                        </td>
                                    </tr>
                                    
                                    <!-- Call to Action Button -->
                                    <tr>
                                        <td align="center" style="padding-bottom: 20px;">
                                            <a t-att-href="object.partner_id._get_signup_url()"
                                               style="background-color: #D62828; color: #ffffff; display: inline-block; padding: 12px 25px; font-weight: bold; text-decoration: none; border-radius: 5px; font-size: 16px;">
                                               Accept Invitation
                                            </a>
                                        </td>
                                    </tr>
                                    
                                    <!-- Link Validity & Login Details -->
                                    <tr>
                                        <td style="padding-top: 20px; border-top: 1px solid #E9E9E9; font-size: 13px; color: #777;">
                                            <p style="margin: 0 0 5px;">
                                                This link will remain valid for 
                                                <strong><t t-out="int(int(object.env['ir.config_parameter'].sudo().get_param('auth_signup.signup.validity.hours', 144)) / 24)"/> days</strong>.
                                            </p>
                                            <t t-set="website_url" t-value="object.get_base_url()"/>
                                            <p style="margin: 0 0 5px;">
                                                Your domain is: <a t-att-href="website_url" t-out="website_url or ''" style="color: #D62828; text-decoration: none;">yourcompany.odoo.com</a>
                                            </p>
                                            <p style="margin: 0;">
                                                Your sign-in email is: <strong><t t-out="object.email or ''"/></strong>
                                            </p>
                                        </td>
                                    </tr>
                                </table>
                            </td>
                        </tr>
                    </table>
                </div>
            </td>
            <td></td>
        </tr>
        
        <!-- Footer -->
       <tr>
            <td></td>
            <td width="600" style="display: block !important; max-width: 600px !important; margin: 0 auto !important; clear: both !important;">
                <div style="max-width: 600px; margin: 0 auto; text-align: center; padding: 20px; font-size: 12px; color: #999;">
                    <p style="margin: 0 0 5px;">
                        <strong><t t-out="object.company_id.name or 'YourCompany'"/></strong>
                    </p>
                    <p style="margin: 0 0 5px;">
                        <t t-out="object.company_id.phone or ''"/>
                        <t t-if="object.company_id.email">
                            | <a t-att-href="'mailto:%s' % object.company_id.email" style="color: #999; text-decoration: none;" t-out="object.company_id.email or ''"/>
                        </t>
                    </p>
                   
                </div>
            </td>
            <td></td>
        </tr>
    </table>
</div>
"""
        # --- End of the HTML body ---

        # Write the new subject and body to the template
        template.write({
            'subject': "You're invited to join {{ object.company_id.name }}",
            'body_html': body_html,
            'lang': "{{ object.lang }}",
        })

        _logger.info("***** Successfully updated User Invitation Template. *****")

    except ValueError:
        _logger.warning("***** Could not find template 'auth_signup.set_password_email'. Skipping update. *****")


def update_portal_signup_template(env):
    """
    This function updates the body and subject of the portal user self-signup 
    confirmation email ('portal.mail_template_user_signup_account_created') 
    with a modern, responsive design.
    """
    try:
        _logger.info("***** Updating Portal Signup Template... *****")
        # Find the portal user signup template
        # The external ID is typically 'portal.mail_template_user_signup_account_created'
        template = env.ref('auth_signup.mail_template_user_signup_account_created', raise_if_not_found=True)
        _logger.info("***** Found template: %s *****", template.name)

        # --- Start of the new, attractive HTML body for the portal signup ---
        body_html = """
<div style="background-color: #F4F4F4; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 14px; line-height: 1.6; margin: 0; padding: 0;">
    <table border="0" cellpadding="0" cellspacing="0" width="100%">
        <tr>
            <td></td>
            <td bgcolor="#FFFFFF" width="600" style="display: block !important; max-width: 600px !important; margin: 40px auto !important; clear: both !important;">
                <div style="max-width: 600px; margin: 0 auto; display: block; padding: 20px; border: 1px solid #E0E0E0; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
                    <table border="0" cellpadding="0" cellspacing="0" width="100%">
                        <!-- Company Logo -->
                        <tr>
                            <td align="center" style="padding-bottom: 20px;">
<img t-attf-src="{{ object.get_base_url() }}/web/image?model=res.company&amp;id={{ object.company_id.id }}&amp;field=logo" style="width: 150px; height: auto;" t-att-alt="object.company_id.name"/>         
                            </td>
                        </tr>

                        <!-- Main Content -->
                        <tr>
                            <td style="padding: 20px; border-top: 1px solid #E0E0E0;">
                                <table border="0" cellpadding="0" cellspacing="0" width="100%">
                                    <tr>
                                        <td style="padding-bottom: 20px;">
                                            <h2 style="font-family: 'Helvetica Neue', Helvetica, Arial, 'Lucida Grande', sans-serif; color: #333333; font-size: 22px; font-weight: bold; margin: 0 0 10px;">
                                                Welcome Aboard!
                                            </h2>
                                            <p style="margin-bottom: 10px; font-size: 16px; color: #555;">
                                                Dear <t t-out="object.name or 'User'"/>,
                                            </p>
                                            <p style="margin-bottom: 20px; font-size: 16px; color: #555;">
                                                Your account at <strong><t t-out="object.company_id.name or 'our team'"/></strong> has been successfully created.
                                            </p>
                                        </td>
                                    </tr>
                                    
                                    <!-- Call to Action Button -->
                                    <tr>
                                        <td align="center" style="padding-bottom: 20px;">
                                            <a t-attf-href="/web/login?auth_login={{object.email}}"
                                               style="background-color: #D62828; color: #ffffff; display: inline-block; padding: 12px 25px; font-weight: bold; text-decoration: none; border-radius: 5px; font-size: 16px;">
                                               Login to Your Account
                                            </a>
                                        </td>
                                    </tr>
                                    
                                    <!-- Login Details -->
                                    <tr>
                                        <td style="padding-top: 20px; border-top: 1px solid #E9E9E9; font-size: 13px; color: #777;">
                                            <t t-set="website_url" t-value="object.get_base_url()"/>
                                            <p style="margin: 0 0 5px;">
                                                You can access our platform at: <a t-att-href="website_url" t-out="website_url or ''" style="color: #D62828; text-decoration: none;" t-out="website_url or ''"/>
                                            </p>
                                            <p style="margin: 0;">
                                                Your login is: <strong><t t-out="object.email or ''"/></strong>
                                            </p>
                                        </td>
                                    </tr>
                                </table>
                            </td>
                        </tr>
                    </table>
                </div>
            </td>
            <td></td>
        </tr>
        
        <!-- Footer -->
        <tr>
            <td></td>
            <td width="600" style="display: block !important; max-width: 600px !important; margin: 0 auto !important; clear: both !important;">
                <div style="max-width: 600px; margin: 0 auto; text-align: center; padding: 20px; font-size: 12px; color: #999;">
                    <p style="margin: 0 0 5px;">
                        <strong><t t-out="object.company_id.name or 'YourCompany'"/></strong>
                    </p>
                    <p style="margin: 0 0 5px;">
                        <t t-out="object.company_id.phone or ''"/>
                        <t t-if="object.company_id.email">
                            | <a t-att-href="'mailto:%s' % object.company_id.email" style="color: #999; text-decoration: none;" t-out="object.company_id.email or ''"/>
                        </t>
                    </p>
                </div>
            </td>
            <td></td>
        </tr>
    </table>
</div>
"""
        # --- End of the HTML body ---

        # Write the new subject and body to the template
        template.write({
            'subject': "Welcome to {{ object.company_id.name }}!",
            'body_html': body_html,
            'lang': "{{ object.lang }}",
        })
        _logger.info("***** Successfully updated Portal Signup Template. *****")

    except ValueError:
        _logger.warning("***** Could not find template 'portal.mail_template_user_signup_account_created'. Skipping update. *****")

def update_totp_invite_template(env):
    """
    This function updates the body and subject of the TOTP (2FA) invitation
    email template ('auth_totp.mail_template_totp_invite') with a modern,
    responsive design.
    """
    try:
        _logger.info("***** Updating TOTP Invite Template... *****")
        template = env.ref('auth_totp_mail.mail_template_totp_invite', raise_if_not_found=True)
        _logger.info("***** Found template: %s *****", template.name)

        # --- Start of the new, attractive HTML body for the TOTP invite ---
        body_html = """
 <div style="background-color: #F4F4F4; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 14px; line-height: 1.6; margin: 0; padding: 0;">
     <table border="0" cellpadding="0" cellspacing="0" width="100%">


                        <!-- Main Content -->
                        <tr>
                            <td style="padding: 20px; border-top: 1px solid #E0E0E0;">
                                <table border="0" cellpadding="0" cellspacing="0" width="100%">
                                    <tr>
                                        <td style="padding-bottom: 20px;">
                                            <h2 style="font-family: 'Helvetica Neue', Helvetica, Arial, 'Lucida Grande', sans-serif; color: #333333; font-size: 22px; font-weight: bold; margin: 0 0 10px;">
                                                Secure Your Account
                                            </h2>
                                            <p style="margin-bottom: 10px; font-size: 16px; color: #555;">
                                                Hello <t t-out="object.name or 'User'"/>,
                                            </p>
                                            <p style="margin-bottom: 20px; font-size: 16px; color: #555;">
                                                To enhance the security of your <strong><t t-out="object.company_id.name"/></strong> account, click the button below to set up two-factor authentication (2FA).
                                            </p>
                                        </td>
                                    </tr>
                                    
                                    <!-- Call to Action Button -->
                                    <tr>
                                        <td align="center" style="padding-bottom: 20px;">
                                            <a t-att-href="object.get_totp_invite_url()"
                                               style="background-color: #D62828; color: #ffffff; display: inline-block; padding: 12px 25px; font-weight: bold; text-decoration: none; border-radius: 5px; font-size: 16px;">
                                               Enable 2FA
                                            </a>
                                        </td>
                                    </tr>
                                    
                                    <!-- Explanation Text -->
                                    <tr>
                                        <td style="padding-top: 20px; border-top: 1px solid #E9E9E9; font-size: 13px; color: #777;">
                                            <p style="margin: 0;">
                                            Two-factor Authentication ("2FA") is a system of double authentication. 
                                            The first one is done with your password and the second one with a code you get from a dedicated mobile app.
                                            Popular ones include Authy, Google Authenticator or the Microsoft Authenticator.                                            </p>
                                        </td>
                                    </tr>
                                </table>
                            </td>
                        </tr>
                    </table>
                </div>
            </td>
            <td></td>
        </tr>
        
        
    </table>
</div>
"""
        # --- End of the HTML body ---

        template.write({
            'subject': "Secure your {{ object.company_id.name }} account",
            'body_html': body_html,
            'lang': "{{ object.lang }}",
        })
        _logger.info("***** Successfully updated TOTP Invite Template. *****")

    except ValueError:
        _logger.warning("***** Could not find template 'auth_totp.mail_template_totp_invite'. Skipping update. *****")


def run_template_updates(env):
    """
    This is the main post-init-hook function.
    It is called with the environment (env) in modern Odoo versions.
    """
    _logger.info("***** HELLO FROM PROJECT_MODULE HOOK! STARTING UPDATES... *****")
    update_invite_template(env)
    update_portal_signup_template(env)
    update_totp_invite_template(env)
    _logger.info("***** TEMPLATE UPDATE HOOK FINISHED. *****")



