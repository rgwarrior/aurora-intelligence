# Security and permissions

- No trading execution or brokerage integrations.
- No collection of exchange API secrets, passwords, session cookies or private keys.
- Prefer public read-only endpoints and permitted data exports.
- Store any legitimate provider credentials in environment variables or a secret manager, never in Git.
- Do not scrape websites or bypass authentication, paywalls, robots rules or rate limits.
- Validate and sanitise all external data; treat news and downloaded content as untrusted input.
