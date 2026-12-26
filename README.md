# Axel Gaitan — Editorial portfolio

Bilingual personal portfolio focused on software development, business automation and data analytics. The editorial design includes a photographic cover, large typography, a solution index and interactive engineering case studies.

## Release status

The approved v0.6 frontend, portrait, assets, build scripts and browser tests are imported into the repository root. GitHub Actions validation and initial public deployment must be confirmed before launch. The custom domain and contact delivery are not configured yet.

## Selected work

Each public project has a working browser demo, public source and reproducible test evidence. See the [complete technical portfolio](https://github.com/AxelGaitan/business-analytics-dashboard/blob/main/docs/portfolio.md).

- [Workbook Studio](https://axelgaitan.github.io/python-business-automation/) — Python Excel automation.
- [Branchline](https://axelgaitan.github.io/business-analytics-dashboard/) — Business analytics.
- [TopSport](https://axelgaitan.github.io/TopSport_Ecommerce_web/) — Responsive e-commerce demonstration.
- [Triage Desk](https://axelgaitan.github.io/business-analytics-dashboard/triage/) — Support routing and human review.
- [Relay](https://axelgaitan.github.io/business-analytics-dashboard/relay/) — Creative workflow and pricing.

Aula Docente remains a private product. No student data, private source or restricted educational content is included.

## Development and release

Run `python build.py` to generate the bilingual HTML and `npm run build` to produce the static distribution. Install test dependencies from `requirements-dev.txt`, install Chromium via Playwright, and run the browser, contact and work-samples regressions. The GitHub Actions workflow validates the source, builds the release and can publish to Pages on manual dispatch once Pages is enabled.

The optional Vercel deployment uses the included `vercel.json` and builds to `dist/`. Verify hosting plan eligibility for the intended commercial use before connecting a domain.

## Privacy and contact

The form remains in preview mode until a verified Formspree endpoint is configured. Keep the recipient private and never commit credentials. Verify actual inbox receipt before enabling commercial distribution. The evidence-only view is subject to each marketplace's external-link policies.

All public examples use fictional or synthetic data; they do not represent paid client engagements or production performance claims.
