# Release and distribution checklist

## 1. Source repository and deployment

Create the public `AxelGaitan/axel-portfolio` repository. Upload the extracted source package at repository root (not the ZIP as a single file). Include `.github/workflows`, `assets`, `docs`, `tests`, the two generated HTML files, build files and configuration. Do not upload `.env`, caches, generated `dist` or private materials. The repository should contain the supplied README. Run the included GitHub Actions validation and inspect the results before release. For a provisional public URL, configure GitHub Pages to use GitHub Actions and manually run the workflow on main; its Pages deployment step only runs after successful validation. Alternatively import the repo in Vercel and use the supplied static build configuration, after checking plan suitability for professional lead generation. Use one canonical site once the custom domain is live.

## 2. Contact, privacy and validation

Set the verified Formspree endpoint in `assets/contact-config.js` without committing private credentials. Verify recipient and real receipt before announcing the form. Keep the direct email field empty unless Axel deliberately approves a public professional email. Avoid home address, personal phone number, student information or private application materials. Confirm all five public demos, source, case study and QA links in a logged-out browser, validate desktop/mobile layouts, SEO metadata, and accessible keyboard navigation. Replace screenshot fallbacks with actual screenshots only. Verify HTTPS and domain ownership before distributing the site.

## 3. Distribution after public URL verification

- LinkedIn: primary Featured website entry titled “Axel Gaitan | Software Development Portfolio”; add website to Contact info and link project-specific case studies where relevant.
- GitHub: add website to public profile and pin portfolio repo, Workbook Studio, Branchline and TopSport. Link the new public website from project READMEs after verification. Existing interim index: https://github.com/AxelGaitan/business-analytics-dashboard/blob/main/docs/portfolio.md
- Upwork: use platform-compliant project demonstrations and keep all pre-contract communication on Upwork. Its official profile guidance prohibits contact information on portfolio links; review the separate evidence-only version (`work-samples.html`) and linked destinations against this requirement before adding a URL. Do not link the contact-enabled main site in Upwork portfolio if it would violate those rules. Existing integration has rejected portfolio confirmation calls; check current support before any update. See https://support.upwork.com/hc/en-us/articles/360016144974-How-to-enhance-your-freelancer-profile and https://support.upwork.com/hc/en-us/articles/360051749534-How-to-keep-your-contact-information-safe-on-Upwork
- Freelancer.com and Workana: check current rules on external links and off-platform communication before publishing. Use permitted work-sample links and native portfolio features; retain in-platform messages and payments for platform-originated work. Workana identity verification may still require the account owner.

## Suggested public profile wording (EN)

I help teams automate repetitive work, make operational data easier to use, and turn business needs into working web applications. My selected projects include Excel automation, interactive analytics, e-commerce prototypes and review workflows. Explore the live demos, source code, case studies and automated test evidence to see how each solution works.

## Suggested public profile wording (ES)

Ayudo a los equipos a automatizar tareas repetitivas, aprovechar sus datos operativos y convertir necesidades de negocio en aplicaciones web funcionales. Mi portfolio reúne casos de automatización de Excel, analítica interactiva, comercio electrónico y flujos de revisión. Las demos, el código, los casos técnicos y las pruebas permiten evaluar cómo funciona cada solución.

Do not represent synthetic examples as client engagements. No platform profile, external URL, domain purchase, email delivery or live deployment is confirmed by this checklist.
