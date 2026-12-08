# Changelog — Galiel

All notable changes to Galiel, grouped by sprint. Dates are in 2026.
Live site: https://galiel.wardenclyffefirm.com/

## Sprint 6 — Final delivery (November 27 – December 7)

### Added
- **X-Ray presentation mode** (`?xray=1`): a guided tour of 28 stops in 6 parts that explains the backend on top of the live site, with colors for each layer (Model, View, Template, Infrastructure, Process).
- Demo client and demo staff accounts for grading (example.invalid addresses, no real client data).
- **Starting fees** in the service catalog for the 19 published services (for example, *From MXN 4,500*), from the approved fee schedule.
- Final delivery section in the README: links, team usernames, demo accounts and architecture.

### Fixed
- X-Ray tour: the **Next** button stopped the tour (undefined variable in `galiel-xray.js`).
- X-Ray tour: only the "Back" button was translated; the tour is now excluded from automatic translation.
- X-Ray tour: forms could not be typed on during the tour; the X-ray layer now lets clicks reach the page.
- **Sign in with email** failed when the username was different from the email (`portal/forms.py`).
- Staff back office showed no styling; the admin design files are now published.

## Sprint 5 — Operations and mobile (November 16 – 26)

### Added
- Alerts (bell) with unread count, automatic alerts when a process status changes, and daily due-date alerts.
- News & updates in English, Spanish and French, with publish and expiry dates.
- Scripted help bubble (no AI) for services, requirements and the client's processes.
- Fiscal profile, invoice requests and account-deletion requests.
- Daily private backup with 14-day retention.
- Office addresses for San Pedro, McAllen and Pasadena.

### Changed
- Mobile layout of the homepage, header and client portal (November 18).

## Sprint 4 — Application wizard (November)

### Added
- Start a service process with a GAL number.
- Six-step wizard with autosave.
- Private uploads with file type and size checks; download and remove files.
- Process tracking, status history and receipts.

## Sprint 3 — Catalog, documents and messages (November)

### Added
- Service catalog by country, state and city (Mexico, Texas, France).
- Client documents and conversations with the Wardenclyffe team.
- General inquiry form.

## Sprint 2 — Home and user management (October – November 15)

### Added
- Public home view.
- Registration with email activation, sign in, password reset and profile editing.
- Client and staff permissions.
- Second preliminary delivery (November 15).

## Sprint 1 — Setup and planning (October 23)

### Added
- GitHub repository, Django project (`wardenclyffe_portal`) and app (`portal`).
- README, `.gitignore`, `requirements.txt` and initial migrations.
- Agile plan, user stories and team responsibilities.
- First preliminary delivery (October 23).
