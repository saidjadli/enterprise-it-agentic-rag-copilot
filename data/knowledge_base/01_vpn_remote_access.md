# NovaRetail IT Knowledge Base — Remote VPN Access

Document ID: NR-IT-001
Version: 1.0
Owner: Network Operations
Audience: All employees
Last reviewed: 2026-12-01
Classification: Synthetic internal documentation for demonstration only

## Purpose and eligibility

The company VPN provides encrypted remote access to internal applications that are not available on the public internet. Remote access is available to active employees who have an approved NovaRetail-managed laptop, an active company account, and an enrolled multifactor authentication (MFA) method. Personal computers are not supported for company VPN access.

## Standard connection procedure

1. Connect the laptop to a stable internet connection.
2. Open the preinstalled NovaRetail Secure Connect client from the Start menu.
3. Select the Corporate Remote Access profile. The fictional gateway is vpn.novaretail.example.
4. Sign in with your company account and approve the MFA challenge using an enrolled authentication method.
5. Wait until the client displays Connected before opening an internal resource.
6. Disconnect the VPN when working on a trusted office network or when remote work is complete.

Never share the company VPN profile or authentication credentials with another person. The IT Service Desk does not need your password or MFA approval to troubleshoot a connection.

## Troubleshooting

If the client displays AUTH-401, verify that the account is not locked and that your password is current. If MFA approval does not arrive, follow NR-IT-003. A NET-208 error indicates that the client cannot reach the configured gateway. Confirm that normal web browsing works and reconnect after temporarily changing to a trusted network, such as a mobile hotspot. Do not disable endpoint protection or modify firewall settings.

If the problem persists after two attempts, create a support ticket with the error code, device asset tag, approximate time, and whether the issue occurs on multiple permitted networks. Do not include screenshots containing personal information, credentials, or tokens. Follow the ticket process in NR-IT-009.

## Access requests

Employees who do not have the Corporate Remote Access profile must request Remote Access — VPN in the Service Desk portal. Manager approval and device compliance are required before Network Operations can provision the profile. Do not download third-party VPN software to access the corporate network.
