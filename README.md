# Silonex — Django marketplace starter

This is a backend-enabled starter for the Silonex freelance marketplace.

## Features
- Freelancer/client account registration with Django password hashing
- Login/logout and authenticated dashboard
- Freelancer profile (skills and bio)
- Client-only project posting
- Public project search/listing
- Freelancer applications with duplicate-application protection
- Django admin for site management
- PostgreSQL-ready deployment configuration and HTTPS/security settings when DEBUG=False

## Run locally
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000

## Deploy
The included `render.yaml` is a deployment blueprint for Render. Push this folder to a GitHub repository, create a new Blueprint on Render, and review the selected plan and pricing before deploying. Hosting providers' free tiers and database limits can change; check current pricing. Configure a custom domain separately if desired.

## Required before public launch
- Set a strong unique SECRET_KEY in hosting environment variables.
- Set ALLOWED_HOSTS to your actual domain.
- Set CSRF_TRUSTED_ORIGINS to your HTTPS domain if needed by the host.
- Add email verification/password reset email delivery.
- Add privacy policy, terms, support contact, moderation and abuse reporting.
- Test backups, rate limits, spam controls, and database persistence.
- Add payment gateway only after legal/compliance and business decisions.
- Do not collect payment card details directly.

## Important
This project is a functional starter codebase, not an already hosted live website. No hosting account, domain, GitHub repository, or deployment authorization has been connected from this chat. The app must be deployed and tested before sharing a public link. No user passwords or real payment data should be entered into a local development server.
