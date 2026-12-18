# NovaRetail IT Knowledge Base — Multifactor Authentication

Document ID: NR-IT-003
Version: 1.0
Owner: Identity and Access Management
Audience: All employees
Last reviewed: 2026-12-01
Classification: Synthetic internal documentation for demonstration only

## Enrollment

Multifactor authentication is required for corporate VPN, email and supported cloud applications. Employees must enroll an approved authenticator app or a company-issued security key. A second approved authentication method is recommended to reduce the risk of losing access to the account.

To enroll a new method, open the fictional identity portal identity.novaretail.example, visit Security Information, choose Add sign-in method, then follow the on-screen verification process. Perform a test sign-in before relying on the new method. Enrollment should only be performed through the company's identity portal.

## Troubleshooting MFA challenges

If a push notification is not delivered, check that the phone has an internet connection, that notifications are enabled for the authenticator, and that the device date and time are correct. If another approved authentication method is already registered, select it through the legitimate sign-in page.

Do not repeatedly approve unexpected notifications. An unsolicited MFA prompt may indicate an attempted account takeover. Deny the prompt and report it to the Security Operations team using NR-IT-007.

## Lost or replaced phone

When an employee changes or loses a phone, the Service Desk must verify the employee's identity before removing the old authentication method or restoring access. Employees must not use another person's MFA method. Never disclose recovery codes or one-time passcodes to support staff.

## Request escalation

A user with no usable registered method should open an Account Access — MFA Recovery ticket or contact the Service Desk through the approved employee portal. Include a description of the unavailable method but do not include authentication secrets.
