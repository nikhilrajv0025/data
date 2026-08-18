# CRM SaaS — Performance, Security & Deployment Audit

## 🔴 Critical Security Issues

| # | Issue | File | Fix |
|---|-------|------|-----|
| 1 | Hardcoded `SECRET_KEY`, DB password, API keys | `settings.py` | Read all secrets from env vars |
| 2 | `CORS_ALLOW_ALL_ORIGINS = True` | `settings.py` | Whitelist specific origins |
| 3 | `ALLOWED_HOSTS = ['*']` | `settings.py` | Set to actual domains |
| 4 | `DEBUG = True` hardcoded | `settings.py` | Read from env, default `False` |
| 5 | `IntegrationSettingsViewSet` uses `AllowAny` | `leads/views.py` | Restrict to `IsAuthenticated` + admin check |
| 6 | Razorpay secret returned in API response | `users/views.py` | Mask/redact the secret key |
| 7 | `XFrameOptionsMiddleware` commented out | `settings.py` | Re-enable for clickjacking protection |
| 8 | `.env` contains real Gemini API key committed | `.env` | Use `.env.example` with placeholders |
| 9 | Error messages expose internals (`str(e)`) | Multiple views | Return generic messages |
| 10 | No HTTPS enforcement / security headers | `settings.py` | Add `SECURE_*` settings |

## 🟡 Performance Issues

| # | Issue | File | Fix |
|---|-------|------|-----|
| 1 | N+1 query: LeaderboardView loops users | `leads/views.py` | Use ORM annotation |
| 2 | N+1 query: ConvertedAnalytics iterates leads | `leads/views.py` | Use `Avg(F())` aggregation |
| 3 | N+1 query: `export_csv` hits `assigned_to` | `leads/views.py` | Add `select_related` |
| 4 | No pagination on LeadViewSet | `leads/views.py` | Add pagination class |
| 5 | No DB indexes on filter fields | `leads/models.py` | Add `db_index=True` |
| 6 | Google Fonts loaded twice | `globals.css` + `layout.tsx` | Remove CSS `@import` |
| 7 | No `select_related` on Lead queryset | `leads/views.py` | Add `.select_related('assigned_to')` |
| 8 | Missing `docxtpl` in requirements.txt | `requirements.txt` | Add the missing dep |

## 🔵 Deployment Readiness

| # | Issue | Fix |
|---|-------|-----|
| 1 | No `.env.example` | Create template file |
| 2 | Docker Compose only has DB | Add backend + frontend services |
| 3 | No health check endpoint | Add `/api/health/` |
| 4 | No `STATIC_ROOT` / `collectstatic` | Configure for production |
| 5 | API URLs hardcoded to `localhost` | Use `NEXT_PUBLIC_API_URL` env var |
| 6 | No `.dockerignore` files | Create for both services |
| 7 | No `whitenoise` for static files | Add to requirements + middleware |
| 8 | No `STATIC_ROOT` configured | Add to settings |
| 9 | Frontend env vars not configured | Create `.env.local.example` |

---

## Changes Made

### Backend
- `settings.py` — Full production hardening (env-driven secrets, CORS, security headers, pagination)
- `leads/views.py` — N+1 fixes, pagination, `select_related`, security fixes
- `leads/models.py` — Database indexes on hot columns
- `users/views.py` — Mask Razorpay secrets in API response
- `requirements.txt` — Added missing production deps
- `.env` — Sanitized (no real keys)
- `.env.example` — Created as deployment reference
- `config/urls.py` — Added health check endpoint
- `.dockerignore` — Created

### Frontend
- `next.config.ts` — Environment variable support, image optimization
- `globals.css` — Removed duplicate font import
- `.env.local.example` — Created for deployment
- `.dockerignore` — Created

### Infrastructure
- `docker-compose.yml` — Full production stack (DB + backend + frontend + nginx)
- `nginx.conf` — Reverse proxy configuration
