# Software Requirement Specification (SRS)

**Project:** EventNest - Smart Event Need, Gift Reservation & Contribution Platform
**Course:** Software Engineering & Project Management (S5CCS02), ABL Micro-Project
**Version:** 1.0

## 1. Introduction

### 1.1 Purpose
This document lists what EventNest should do and the limits it works within. It is written for the project team, the faculty evaluating the micro-project, and anyone who wants to extend the system later.

### 1.2 Problem Statement
At weddings, house warmings, baby showers, naming ceremonies, birthdays and anniversaries, guests usually don't know what the hosts actually need. The result is familiar to everyone: three families gift the same dinner set, nobody buys the refrigerator because it is too costly for one person, and the host ends up with things they never wanted. Coordination happens over WhatsApp groups, which gets messy quickly.

### 1.3 Proposed Solution
EventNest lets a host create an event and publish a wishlist of items they really need. Guests open the event, reserve an item so nobody else buys it, or contribute a part of the amount towards an expensive item. The host can see at a glance how much of the list is already taken care of.

### 1.4 Definitions
| Term | Meaning |
|---|---|
| Organiser | A registered user who creates an event and its wishlist |
| Guest | A registered user who views someone else's event and reserves or contributes |
| Gift | One item on an event's wishlist |
| Reserved | A single guest (or the organiser) has claimed the whole gift |
| Funded | Contributions have added up to the full price of the gift |
| Pending | Not reserved and not fully funded yet |

## 2. Scope

**In scope**
- Registration, login and logout
- Create / view / edit / delete events
- Add / update / delete gifts, set priority, mark a gift as reserved
- Guests reserving gifts and contributing money towards a gift
- Progress tracking and a dashboard with counts

**Out of scope (for this micro-project)**
- Real payment gateway. A contribution is a *pledge* recorded in the system, the money is handed over outside the app.
- Email / SMS notifications
- Private or invite-only events (every event can be found through Explore)
- Image uploads for gifts

## 3. Overall Description

- **Users:** Organisers and guests. Both are the same kind of account; a person becomes an organiser by creating an event.
- **Operating environment:** Any modern browser on desktop or phone. Server runs Python 3.12 with Flask, either directly or inside Docker.
- **Data:** SQLite database file.

## 4. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | A visitor can register with name, email and password. Email must be unique. | High |
| FR-02 | A user can log in with email and password and log out. | High |
| FR-03 | Passwords are stored as hashes, never as plain text. | High |
| FR-04 | A logged-in user can create an event with title, type, date, location and description. | High |
| FR-05 | Only the organiser can edit or delete their event. Deleting an event also deletes its gifts and contributions. | High |
| FR-06 | Anyone can view an event page and its wishlist. | High |
| FR-07 | The organiser can add, edit and delete gifts (name, estimated price, priority). | High |
| FR-08 | Each gift has a priority (High, Medium, Low) and the wishlist is shown High first. | Medium |
| FR-09 | The organiser can mark a gift as reserved (for example when a relative promised it in person) and release it again. | Medium |
| FR-10 | A guest can reserve a gift that is still pending and has no contributions. | High |
| FR-11 | Once a gift is reserved, no other guest can reserve or contribute to it. | High |
| FR-12 | A guest can release a reservation they made. | Medium |
| FR-13 | A guest can contribute an amount towards a pending gift. The amount must be greater than zero and not more than the remaining amount. | High |
| FR-14 | The system shows contribution progress (amount raised, percentage, number of contributors) for each gift. | High |
| FR-15 | When contributions reach the price, the gift automatically becomes Funded. | High |
| FR-16 | The organiser cannot reserve or contribute to their own wishlist as a guest. | Low |
| FR-17 | The dashboard shows total gifts, reserved gifts, pending gifts and total contributed amount, overall and per event. | High |
| FR-18 | The dashboard also lists gifts the user reserved and contributions they made. | Medium |
| FR-19 | Explore page lists events and allows searching by title or location. | Medium |
| FR-20 | The wishlist can be filtered by All / Still needed / Taken. | Low |

## 5. Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Usability | A new user should be able to create an event and add a gift in under 3 minutes without help. |
| NFR-02 | Responsiveness | Layout works from 360 px wide phones up to desktops (1 / 2 / 3 column grid). |
| NFR-03 | Security | CSRF tokens on every POST form; passwords hashed; ownership checks on every edit/delete route; redirects after login only to internal paths. |
| NFR-04 | Performance | Pages should load in under 2 seconds for up to about 100 events and 50 gifts per event on a normal laptop. |
| NFR-05 | Reliability | Invalid input returns a clear message and never crashes the app. Business rules are checked on the server, not only in JavaScript. |
| NFR-06 | Maintainability | Code is split into models, blueprints and templates so each module can be understood separately. |
| NFR-07 | Portability | The whole app starts with a single `docker compose up`. |
| NFR-08 | Testability | Core rules (reserve, contribute, funding, permissions) are covered by automated tests that run in the Jenkins pipeline. |

## 6. Assumptions
1. Users have internet access (fonts and Bootstrap are loaded from a CDN).
2. Contributions are promises between people; the app does not move money.
3. All amounts are in Indian rupees.
4. One organiser per event.
5. The app is used by a small community, so SQLite is enough.

## 7. Constraints
1. The project has to be finished by a small student team within the ABL time (about 13 hours for development and DevOps).
2. Tech stack is fixed: Flask, SQLite, SQLAlchemy, HTML/CSS/Bootstrap 5/JavaScript.
3. SQLite allows only one writer at a time, so the Kubernetes deployment uses a single replica.
4. No third-party payment or messaging service is allowed in this version.

## 8. Change from the original schema
The Gifts table in the problem statement had `id, event_id, gift_name, estimated_price, priority, status`. We added one nullable column, `reserved_by`, because without it the system can't tell who reserved a gift (needed for FR-12 and FR-18). The Contributions table also has a `created_at` timestamp so the dashboard can show the latest ones first.
