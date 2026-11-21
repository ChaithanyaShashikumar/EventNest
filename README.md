# EventNest

Smart Event Need, Gift Reservation & Contribution Platform. SPM ABL micro-project.

Hosts list what they really need for a wedding, housewarming, baby shower or birthday. Guests reserve an item or chip in for the expensive ones, so nobody buys the same thing twice.

## Project overview
- **Stack:** Flask, SQLAlchemy, SQLite, Jinja2, Bootstrap 5, vanilla JavaScript
- **Auth:** Flask-Login, hashed passwords, CSRF tokens
- **DevOps:** Docker, docker-compose, Jenkins pipeline, Kubernetes manifest
- **Design:** ivory / beige / rose gold theme, Playfair Display + Inter, masonry card layout

## Folder structure
```
eventnest/
├── app/
│   ├── __init__.py          app factory, error pages, /health
│   ├── models.py            User, Event, Gift, Contribution
│   ├── auth.py              register / login / logout
│   ├── events.py            landing, explore, dashboard, event CRUD
│   ├── gifts.py             gift CRUD, reserve, contribute
│   ├── templates/
│   │   ├── base.html  index.html  error.html
│   │   ├── auth/        login.html  register.html
│   │   ├── events/      dashboard.html  detail.html  explore.html  form.html
│   │   ├── gifts/       form.html
│   │   └── partials/    _event_card.html  _gift_card.html
│   └── static/
│       ├── css/style.css
│       └── js/main.js
├── tests/test_app.py
├── docs/                    SRS, SDS, UML, Agile, Jira, GitHub, Deployment, Viva
├── k8s/deployment.yaml
├── config.py  run.py  seed.py
├── requirements.txt
├── Dockerfile  docker-compose.yml  .dockerignore  .gitignore
└── Jenkinsfile
```

## Installation
```bash
git clone <your-repo-url> eventnest && cd eventnest
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
python seed.py          # optional demo data
python run.py           # open http://localhost:5000
pytest -q               # run the tests
```
Demo login: `meera@example.com` / `eventnest123` (also karthik@, divya@, arjun@ example.com).

With Docker: `docker compose up --build`

More details in `docs/07_DEPLOYMENT.md`.

## Features
| Module | What you can do |
|---|---|
| Authentication | Register, log in, log out |
| Events | Create, view, edit, delete; explore and search |
| Wishlist | Add, edit, delete gifts; priority; mark reserved |
| Guests | Reserve a gift, release it, contribute any amount up to what is left |
| Dashboard | Total / reserved / pending gifts, amount contributed, your activity |

## One schema change
`gifts.reserved_by` (nullable) and `contributions.created_at` were added to the given schema, see `docs/01_SRS.md` section 8.
