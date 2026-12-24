# Security Policy

## Supported Versions

**Lore** is a continuously deployed static website. Only the latest commit on `main` (and the live production deployment at `https://lore.nogoo9.xyz`) receives security updates:

| Version / Branch | Supported |
| :--- | :---: |
| `main` (live production) | Yes |
| Older commits / forks | No |

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues, discussions, or pull requests.**

Report vulnerabilities privately using **GitHub Private Vulnerability Reporting**:

- **Report URL:** https://github.com/nogoo9/lore/security/advisories/new

Please include:

- A clear description of the issue and potential impact (e.g., XSS in reader scripts, open redirect, misconfigured CORS/headers, dependency CVE, or accidental secret/PII exposure).
- Steps to reproduce or a minimal proof of concept.
- Affected files, routes, or URLs.

## Response Process & Timeline

- **Acknowledgement:** Within **72 hours** of receiving a report.
- **Triage & Status Update:** Within **7 days**, confirming validity, severity, and remediation plan.
- **Remediation & Disclosure:** Fixes are deployed promptly to `main` and Cloudflare Workers Static Assets, with coordinated disclosure (and credit, if requested) once fixed.

## Security Architecture Notes

- Pure static site (`output: 'static'`) with no server-side application code, database, user accounts, or session cookies.
- Client-side JavaScript is limited to small vanilla scripts (lightbox, reader controls, prose theme preference in `localStorage`, lazy YouTube embed swap).
- Short films load via `youtube-nocookie.com` **only after** user click (zero upfront third-party iframes or tracking scripts).
- Heavy media lives on Cloudflare R2 (`media.nogoo9.xyz`) with TLS 1.2+ and read-only CORS restricted to `https://lore.nogoo9.xyz`.
- Deployed edge responses enforce `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`, `Cross-Origin-Opener-Policy`, and `Cross-Origin-Resource-Policy` via `apps/web/public/_headers`.
- CI workflows enforce least-privilege `permissions`, `persist-credentials: false`, SHA-pinned GitHub Actions, automated `bun test` checks, monthly grouped Dependabot updates, Dependency Review on PRs, `gitleaks` secret scanning, `bun audit`, OSV-Scanner, CodeQL (`javascript-typescript`, `python`, `actions`), and OpenSSF Scorecard checks. Run the local suite with `bun test` and `bun run security`.
- No credentials, tokens, or local master archives are committed to Git.
