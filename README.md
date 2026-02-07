# RentPro Maroc — Master ZIP (MAD)

- FastAPI + PostgreSQL (Railway)
- React + Vite + Sidebar SaaS (FR)
- Données démo auto-générées (noms marocains, villes, téléphone +212, prix en MAD)

## Deploy Railway
1) Upload to new GitHub repo (Dockerfile at repo root)
2) Railway → Deploy from GitHub
3) Add PostgreSQL plugin (creates DATABASE_URL)
4) Open URL

Endpoints:
- /docs
- /dashboard
- /vehicles /clients /contracts /blacklist (GET + POST)
