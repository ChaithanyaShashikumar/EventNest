# Agile Documentation

## 1. Product Vision

**For** families and friends planning a function **who** are tired of duplicate and useless gifts, **EventNest is** a small web app **that** lets the host publish what they really need, and lets guests reserve items or share the cost of expensive ones. **Unlike** WhatsApp groups and paper lists, our app shows in real time what is already taken, so nobody buys the same thing twice.

**Success looks like:** a host can set up an event in a few minutes, and for every item on the list there is exactly one clear answer: still needed, reserved, or funded.

## 2. Team and Roles (Scrum)

| Member | Role | Main area |
|---|---|---|
| Member 1 | Scrum Master + Backend | Auth, events, Jira board |
| Member 2 | Backend | Gifts, reservation, contributions |
| Member 3 | Frontend / UI | Templates, CSS, JavaScript |
| Member 4 | DevOps + Testing | Docker, Jenkins, Kubernetes, pytest |

(Replace with real names and USNs in the final report.)

## 3. Product Backlog

Story points were decided by planning poker (Fibonacci: 1, 2, 3, 5, 8). Priority: H / M / L.

| ID | Epic | User Story | Pts | Pri |
|---|---|---|---|---|
| US-01 | Authentication | Register an account | 3 | H |
| US-02 | Authentication | Log in and log out | 2 | H |
| US-03 | Event Management | Create an event | 3 | H |
| US-04 | Event Management | View an event page | 2 | H |
| US-05 | Event Management | Edit my event | 2 | M |
| US-06 | Event Management | Delete my event | 2 | M |
| US-07 | Gift Wishlist | Add a gift to my event | 3 | H |
| US-08 | Gift Wishlist | Edit or delete a gift | 2 | M |
| US-09 | Gift Wishlist | Set priority on a gift | 2 | M |
| US-10 | Gift Wishlist | Mark a gift as reserved | 2 | M |
| US-11 | Reservation | Reserve a gift as a guest | 5 | H |
| US-12 | Reservation | Release my reservation | 2 | L |
| US-13 | Contribution | Contribute to an expensive gift | 5 | H |
| US-14 | Contribution | See contribution progress | 3 | H |
| US-15 | Dashboard | See totals: gifts, reserved, pending | 3 | H |
| US-16 | Dashboard | See gifts I reserved / contributed to | 2 | L |
| US-17 | Discovery | Search and explore events | 2 | M |
| US-18 | UI | Masonry layout and responsive design | 5 | M |
| US-19 | DevOps | Dockerise the application | 3 | H |
| US-20 | DevOps | Jenkins pipeline: build, test, push | 5 | H |
| US-21 | DevOps | Deploy to Kubernetes | 5 | H |
| US-22 | Quality | Automated tests for core rules | 3 | H |

Total: 64 story points.

## 4. User Stories with Acceptance Criteria

**US-01 Register**
*As a visitor, I want to create an account so that I can organise or join events.*
- Given I enter a name, valid email and a password of 6+ characters, when I submit, then my account is created and I am logged in.
- Given the email is already used, then I see an error and no second account is created.
- Given the password is shorter than 6 characters, then registration is rejected.
- The stored password is not readable text.

**US-02 Log in / out**
*As a user, I want to log in and out so that my events stay private to me.*
- Correct email and password takes me to the dashboard.
- Wrong credentials show "Wrong email or password" and nothing else is revealed.
- Logging out ends the session, and `/dashboard` then redirects to login.

**US-03 Create event**
*As an organiser, I want to create an event so that guests can find it.*
- Title, type, date and location are required.
- Type must be one of the listed event types.
- After saving I land on the event page.

**US-04 View event**
*As a guest, I want to open an event page and see its gifts.*
- Title, date, location, host name and days remaining are shown.
- Gifts are sorted High, Medium, Low priority.
- Page can be opened without logging in.

**US-05 / US-06 Edit and delete event**
- Only the organiser sees the Edit and Delete buttons.
- Another user opening the edit URL directly gets a 403 page.
- Deleting asks for confirmation and removes all gifts and contributions.

**US-07 Add gift**
- Name and a price greater than 0 are required.
- New gift starts as Pending with Medium priority unless changed.

**US-08 Edit / delete gift**
- I can change name, price and priority.
- The price cannot be set below the amount already contributed.
- Deleting a gift with contributions warns me first.

**US-09 Prioritise**
- Changing the priority dropdown re-orders the wishlist.

**US-10 Mark reserved**
- Only possible for a pending gift without contributions.
- Card shows "Marked as reserved by the organiser".

**US-11 Reserve**
*As a guest, I want to reserve a gift so that nobody else buys it.*
- I must be logged in.
- Reserved gift shows my name and no longer offers Reserve or Contribute to others.
- If two guests click at nearly the same time, only the first succeeds and the second sees a message.
- A gift that already has contributions can't be reserved.

**US-12 Release**
- Only the person who reserved (or the organiser) can release it; gift goes back to Pending.

**US-13 Contribute**
*As a guest, I want to chip in for an expensive item so that a few of us can gift it together.*
- Amount must be a number greater than 0.
- Amount can't be more than what is remaining; the message tells me how much is left.
- Organiser can't contribute to own event.

**US-14 Progress**
- Each gift shows amount raised, price, percentage bar and number of contributors.
- When the total reaches the price the card shows "Fully funded".

**US-15 Dashboard**
- Shows total gifts, reserved, pending, total contributed and number of events.
- Counts match what is on the event pages.

**US-16 My activity** - lists my reserved gifts and my contributions with links to the events.

**US-17 Explore** - list of events with search on title or location.

**US-18 UI** - one-column on phones, two on tablets, three on desktop; no horizontal scrolling at 360 px.

**US-19 Docker** - `docker compose up` starts the app on port 5000; data survives a restart.

**US-20 Jenkins** - every push triggers install, test and image build; a failing test stops the pipeline.

**US-21 Kubernetes** - after a successful build on `main`, the new image is rolled out and `/health` responds.

**US-22 Tests** - at least one test for each business rule in the SDS.

## 5. Definition of Done
- Code is merged to `develop` through a pull request reviewed by at least one other member.
- Related pytest tests pass in Jenkins.
- Acceptance criteria were checked manually.
- Jira issue moved to Done.

## 6. Sprint Planning

Two short sprints. Velocity is a guess since this is our first project: about 32 points per sprint for four people.

### Sprint 1 - "Core features working" (Day 1 and 2)
**Sprint goal:** an organiser can register, create an event with gifts, and a guest can reserve a gift.

| Story | Pts | Owner |
|---|---|---|
| US-01 Register | 3 | Member 1 |
| US-02 Login / logout | 2 | Member 1 |
| US-03 Create event | 3 | Member 1 |
| US-04 View event | 2 | Member 3 |
| US-07 Add gift | 3 | Member 2 |
| US-09 Set priority | 2 | Member 2 |
| US-10 Mark reserved | 2 | Member 2 |
| US-11 Reserve gift | 5 | Member 2 |
| US-18 Masonry layout and theme | 5 | Member 3 |
| US-19 Dockerise | 3 | Member 4 |
| **Total** | **30** | |

### Sprint 2 - "Contributions, dashboard, pipeline" (Day 3 and 4)
**Sprint goal:** contributions and dashboard work, and every push runs through Jenkins to Kubernetes.

| Story | Pts | Owner |
|---|---|---|
| US-05 Edit event | 2 | Member 1 |
| US-06 Delete event | 2 | Member 1 |
| US-08 Edit/delete gift | 2 | Member 2 |
| US-12 Release reservation | 2 | Member 2 |
| US-13 Contribute | 5 | Member 2 |
| US-14 Progress | 3 | Member 3 |
| US-15 Dashboard totals | 3 | Member 1 |
| US-16 My activity | 2 | Member 3 |
| US-17 Explore | 2 | Member 3 |
| US-22 Tests | 3 | Member 4 |
| US-20 Jenkins pipeline | 5 | Member 4 |
| US-21 Kubernetes deploy | 5 | Member 4 |
| **Total** | **36** | |

## 7. Sprint Backlog (Sprint 1 broken into tasks)

Status starts at *To Do*. Update it on the Jira board as work really happens and take screenshots.

| Story | Task | Est. (h) | Owner | Status |
|---|---|---|---|---|
| US-01 | Create `User` model with password hashing | 1 | M1 | To Do |
| US-01 | Register route + validation | 1.5 | M1 | To Do |
| US-01 | Register page template | 1 | M3 | To Do |
| US-02 | Login/logout with Flask-Login | 1 | M1 | To Do |
| US-03 | `Event` model | 0.5 | M1 | To Do |
| US-03 | Create event route + form | 1.5 | M1 | To Do |
| US-04 | Event detail page | 2 | M3 | To Do |
| US-07 | `Gift` model and add-gift route | 1.5 | M2 | To Do |
| US-09 | Priority dropdown + sorting | 1 | M2 | To Do |
| US-10 | Mark reserved route | 0.5 | M2 | To Do |
| US-11 | Reserve route with status checks | 2 | M2 | To Do |
| US-18 | CSS variables, fonts, masonry grid | 3 | M3 | To Do |
| US-18 | Event and gift card partials | 2 | M3 | To Do |
| US-19 | Dockerfile + compose file | 1.5 | M4 | To Do |

## 8. Planning Poker - how to record it
Do a real poker round in your team and write down what actually happened. Format to follow (the numbers below are only an example, replace them):

> *US-11 Reserve: votes were 3, 5, 5, 8. The member who voted 8 was worried about two guests reserving at the same time; after discussion we agreed on 5 because the app checks `status == pending` before committing.*

Record at least two stories where the votes differed and say why.

## 9. Retrospective (fill after the sprints)
| Went well | Could be better | Action for next time |
|---|---|---|
| | | |
