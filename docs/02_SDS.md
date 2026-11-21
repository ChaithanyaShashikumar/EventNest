# Software Design Specification (SDS)

## 1. Architecture

EventNest is a server-rendered monolith. The browser sends normal HTTP requests, Flask renders Jinja2 templates and returns HTML. JavaScript is used only for small things (filter chips, confirm dialogs, quick-amount buttons), so the app still works if JS fails.

```
Browser  <--HTTP-->  Flask app (gunicorn)  <--SQLAlchemy-->  SQLite file
  HTML/CSS/JS         blueprints + templates                  instance/eventnest.db
```

We chose a monolith because the team is small, there is one database and the whole thing has to be built and deployed in a couple of days. Splitting into microservices would only add work.

### Layers
| Layer | What lives here |
|---|---|
| Presentation | Jinja2 templates, `style.css`, `main.js` |
| Controller | Flask blueprints: `auth`, `events`, `gifts` |
| Domain / Data | SQLAlchemy models with small helper properties (`raised`, `remaining`, `percent`, `stats`) |
| Storage | SQLite |

## 2. Module Design

| Module | File | Responsibility |
|---|---|---|
| App factory | `app/__init__.py` | Creates the Flask app, loads config, connects extensions, registers blueprints, error pages, `/health` |
| Models | `app/models.py` | `User`, `Event`, `Gift`, `Contribution` and the status constants |
| Authentication | `app/auth.py` | Register, login, logout, safe redirect after login |
| Event management | `app/events.py` | Landing, explore, dashboard, event CRUD, owner check |
| Gift & contribution | `app/gifts.py` | Gift CRUD, priority, mark/release reserved, guest reserve, contribute, auto-funding |
| Templates | `app/templates/` | `base.html` layout, one template per page, partial cards for events and gifts |
| Static | `app/static/` | CSS theme and JavaScript helpers |
| Tests | `tests/test_app.py` | pytest tests used by Jenkins |
| Seed | `seed.py` | Demo users, events, gifts, contributions |

### Key business rules (all enforced in `gifts.py`)
1. A gift can be **reserved** only if status is `pending` and it has no contributions yet.
2. A gift can receive **contributions** only if status is `pending` and the amount is `> 0` and `<= remaining`.
3. After a contribution, if `remaining` reaches 0, status becomes `funded`.
4. The organiser can't reserve or contribute on their own event, but can *mark reserved*.
5. Edit and delete actions check `event.created_by == current_user.id`, otherwise 403.
6. The price of a gift can't be lowered below the amount already contributed.

### Gift status flow
```mermaid
stateDiagram-v2
    [*] --> pending: organiser adds gift
    pending --> reserved: guest reserves / organiser marks reserved
    reserved --> pending: release
    pending --> pending: partial contribution
    pending --> funded: contributions reach price
    funded --> pending: price raised above amount collected
```

## 3. Database Design

### 3.1 Tables

**users**
| Column | Type | Notes |
|---|---|---|
| id | INTEGER | PK |
| name | VARCHAR(80) | not null |
| email | VARCHAR(120) | unique, indexed |
| password | VARCHAR(255) | password hash |

**events**
| Column | Type | Notes |
|---|---|---|
| id | INTEGER | PK |
| title | VARCHAR(120) | not null |
| event_type | VARCHAR(40) | Wedding, House Warming, ... |
| date | DATE | not null |
| location | VARCHAR(160) | not null |
| description | TEXT | optional |
| created_by | INTEGER | FK -> users.id |

**gifts**
| Column | Type | Notes |
|---|---|---|
| id | INTEGER | PK |
| event_id | INTEGER | FK -> events.id (cascade delete) |
| gift_name | VARCHAR(120) | not null |
| estimated_price | FLOAT | > 0 |
| priority | VARCHAR(10) | High / Medium / Low |
| status | VARCHAR(10) | pending / reserved / funded |
| reserved_by | INTEGER | FK -> users.id, nullable (added column) |

**contributions**
| Column | Type | Notes |
|---|---|---|
| id | INTEGER | PK |
| gift_id | INTEGER | FK -> gifts.id (cascade delete) |
| user_id | INTEGER | FK -> users.id |
| amount | FLOAT | > 0 |
| created_at | DATETIME | default now (added column) |

### 3.2 ER Diagram
```mermaid
erDiagram
    USERS ||--o{ EVENTS : creates
    EVENTS ||--o{ GIFTS : has
    GIFTS ||--o{ CONTRIBUTIONS : receives
    USERS ||--o{ CONTRIBUTIONS : makes
    USERS |o--o{ GIFTS : reserves

    USERS {
        int id PK
        string name
        string email
        string password
    }
    EVENTS {
        int id PK
        string title
        string event_type
        date date
        string location
        text description
        int created_by FK
    }
    GIFTS {
        int id PK
        int event_id FK
        string gift_name
        float estimated_price
        string priority
        string status
        int reserved_by FK
    }
    CONTRIBUTIONS {
        int id PK
        int gift_id FK
        int user_id FK
        float amount
    }
```

### 3.3 Why derived values aren't stored
`raised`, `remaining`, `percent` and the dashboard counts are calculated from contributions every time. Storing them would mean keeping two copies in sync, and with this data size the calculation is cheap.

## 4. Route Summary
| Method | Route | Who | Purpose |
|---|---|---|---|
| GET | `/` | all | Landing page (redirects to dashboard if logged in) |
| GET/POST | `/register`, `/login` | visitor | Authentication |
| POST | `/logout` | user | Logout |
| GET | `/explore` | all | List and search events |
| GET | `/dashboard` | user | Statistics and own events |
| GET/POST | `/events/new` | user | Create event |
| GET | `/events/<id>` | all | View event and wishlist |
| GET/POST | `/events/<id>/edit` | organiser | Edit event |
| POST | `/events/<id>/delete` | organiser | Delete event |
| GET/POST | `/events/<id>/gifts/new` | organiser | Add gift |
| GET/POST | `/gifts/<id>/edit` | organiser | Edit gift |
| POST | `/gifts/<id>/delete` | organiser | Delete gift |
| POST | `/gifts/<id>/priority` | organiser | Change priority |
| POST | `/gifts/<id>/mark-reserved` | organiser | Mark as reserved |
| POST | `/gifts/<id>/reserve` | guest | Reserve |
| POST | `/gifts/<id>/unreserve` | reserver / organiser | Release |
| POST | `/gifts/<id>/contribute` | guest | Contribute |
| GET | `/health` | system | Used by Docker and Kubernetes probes |

## 5. UI Design Notes
- Palette: ivory `#FBF7F1`, beige `#EFE4D4`, rose gold `#B76E79`, charcoal `#3A3633`.
- Fonts: Playfair Display for headings, Inter for body.
- Event and gift cards sit in a CSS-columns masonry grid so cards of different heights pack together like Pinterest.
- Each event type has its own soft gradient cover instead of stock photos, which keeps the app light and avoids image licensing.
- Cards lift slightly on hover and fade in on scroll; animations are switched off for users who prefer reduced motion.
