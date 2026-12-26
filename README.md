# Axel Gaitan — Editorial portfolio

Bilingual personal portfolio focused on software development, business automation and data analytics. The editorial design includes a photographic cover, large typography, a solution index and interactive engineering case studies.

## Release status

The approved v0.6 frontend, portrait, assets, build scripts and browser tests are imported into the repository root. Initial GitHub Pages deployment passed validation. The Formspree endpoint is configured in source; production deployment and inbox receipt must be verified. The custom domain is not configured yet.

## Selected work

Each public project has a working browser demo, public source and reproducible test evidence. See the [complete technical portfolio](https://github.com/AxelGaitan/business-analytics-dashboard/blob/main/docs/portfolio.md).

- [Workbook Studio](https://axelgaitan.github.io/python-business-automation/) — Python Excel automation.
- [Branchline](https://axelgaitan.github.io/business-analytics-dashboard/) — Business analytics.
- [TopSport](https://axelgaitan.github.io/TopSport_Ecommerce_web/) — Responsive e-commerce demonstration.
- [Triage Desk](https://axelgaitan.github.io/business-analytics-dashboard/triage/) — Support routing and human review.
- [Relay](https://axelgaitan.github.io/business-analytics-dashboard/relay/) — Creative workflow and pricing.

Aula Docente remains a private product. No student data, private source or restricted educational content is included.

## Development and release

Run `python build.py` to generate the bilingual HTML and `npm run build` to produce the static distribution. Install test dependencies from `requirements-dev.txt`, install Chromium via Playwright, and run the browser, contact and work-samples regressions. The GitHub Actions workflow validates the source, builds the release and publishes to Pages after successful main-branch validation, or on manual dispatch.

The optional Vercel deployment uses the included `vercel.json` and builds to `dist/`. Verify hosting plan eligibility for the intended commercial use before connecting a domain.

## Privacy and contact

The public form ID is configured in assets/contact-config.js; the recipient is managed privately in Formspree. Local file previews remain non-sending. Automated contact tests use an isolated mock transport, never the production form. Verify actual inbox receipt before enabling commercial distribution. The evidence-only view is subject to each marketplace's external-link policies.

All public examples use fictional or synthetic data; they do not represent paid client engagements or production performance claims.
