# Editorial v0.4 — QA scope

- PASS: HTML generation and static build.
- PASS: standalone Chromium preview at 320, 390, 530, 600, 768, 1024 and 1440 px, in EN and ES with cases expanded/collapsed (28 layout states).
- PASS: five public case pointer preview transitions and private case keyboard focus, keyboard expansion/collapse, actual Workbook Studio image, 20 public evidence links, no links in private case, no observed JavaScript errors or external requests in embedded preview.
- PASS: visual inspection of actual desktop and mobile cover screenshots.
- BLOCKED: local HTTP acceptance (`ERR_BLOCKED_BY_ADMINISTRATOR`). CI test is supplied.
- PENDING: public approval of portrait, current screenshots from live projects, persistence and HTTP validation in CI, accessibility audit, public deployment and custom domain. The user-supplied photo is cropped and styled in CSS. No missing project screenshots have been fabricated.

- PASS: v0.4 cropped photo loads at 512 × 640, placeholder hidden, grayscale CSS presentation verified visually on desktop and mobile. All 28 embedded layout states passed again.

### Contact edition v0.5

Embedded Chromium: 28 layout states, preview-only form feedback and bilingual status passed. Mock transport Chromium test: required fields, invalid email, optional telephone, correct POST payload, error retention, success reset and mailto configuration passed. No live requests or emails were sent. Local HTTP navigation remains blocked by administrator policy; run the HTTP regression and real provider delivery check on deployment.

### v0.6 launch candidate

- PASS: static build, 28 responsive embedded states and original case interactions.
- PASS: evidence-only page includes four solutions and five demo links; 16 additional layout states in English and Spanish, no direct contact channels in rendered HTML, no observed JavaScript errors.
- PASS: simulated contact validation, payload, failure retention and success reset.
- PENDING: GitHub repository, deployed HTTP regression, live screenshots, domain, form recipient, delivery test, accessibility audit and platform link updates.
