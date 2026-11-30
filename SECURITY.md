# Security Policy

## Scope and status

This repository currently contains public profile, brand, and architecture documentation.
It does not establish that an AION engine service or production deployment exists.
Security designs in `docs/07-security/` are proposed unless their status says otherwise.

## Reporting a vulnerability

Do not open a public issue containing exploit details, credentials, personal data, or
information that could expose a real system. Use GitHub's private vulnerability reporting
for this repository if it is enabled. Otherwise, contact the repository maintainers through
the private contact mechanism published by the Arybit Super Intelligence organization.
Do not assume an unverified email address.

Include affected repository/component, impact, reproducible non-destructive evidence, and
any suggested mitigation. Allow maintainers reasonable time to investigate before public
disclosure. Do not test against systems or data you do not own or have explicit permission
to assess.

## Secrets

Never commit API keys, access tokens, private keys, passwords, production configuration,
or confidential customer data. Revoke and rotate any credential exposed in a commit,
including history, and notify maintainers privately.

