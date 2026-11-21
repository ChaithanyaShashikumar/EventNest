# Viva Questions and Answers

## Project and requirements
**Q1. What problem does EventNest solve?**
Guests at functions don't know what the host needs, so there are duplicate or unwanted gifts. The host publishes a wishlist and guests reserve items or share the cost, so each item is covered exactly once.

**Q2. Why did you choose this instead of one of the sample problems?**
The brief said the list was only a sample. We picked something where the business rules (a gift can be reserved *or* funded, not both) are interesting enough to test and explain.

**Q3. What is the difference between functional and non-functional requirements? Give an example from your SRS.**
Functional = what the system does (FR-13: contribute towards a gift). Non-functional = how well or under what limits (NFR-03: CSRF protection and password hashing).

**Q4. You added a column to the given schema. Why?**
`gifts.reserved_by`. The original schema only had `status`, so we could not show who reserved a gift or let them release it. It is nullable because the organiser can mark a gift reserved without naming anyone.

## Design
**Q5. Why Flask and SQLite?**
Small team, small data, quick to set up, and it was the given stack. Flask lets us keep the code in small blueprints. SQLite is a single file, so no database server is needed. The downside is only one writer at a time, which is why Kubernetes runs one replica.

**Q6. What are blueprints?**
A way to group related routes. We have three: `auth`, `events`, `gifts`, each in its own file and registered in the app factory.

**Q7. What is the application factory pattern and why use it?**
`create_app()` builds the app on demand with a given config. Tests call `create_app("config.TestConfig")` to get a fresh app with an in-memory database, while production uses the normal config.

**Q8. How do you stop a gift being reserved twice?**
The `reserve` route checks that `status == 'pending'` and that there are no contributions before it updates and commits. The check happens on the server, so the second guest gets a "no longer available" message even if the button was still visible in their browser. SQLite serialises writes, which keeps this safe at our scale. For a bigger system we would use a database transaction with row locking or an optimistic version column.

**Q9. How does contribution progress work?**
`raised` is the sum of contribution amounts, `percent = raised / price`. When `remaining` reaches 0 the status becomes `funded`. We calculate these instead of storing them so there's no second copy to go out of sync.

**Q10. What validations happen when someone contributes?**
Must be logged in, not the organiser, gift must be pending, amount must be a number, greater than 0 and not above the remaining amount.

**Q11. Which design patterns or principles did you use?**
MVC-style separation (models, templates, route functions), application factory, separation of concerns (business rules in the gift module and model helper properties), and DRY through template partials for cards.

**Q12. Explain your ER diagram.**
One user creates many events; one event has many gifts; one gift has many contributions; one user makes many contributions; a gift is optionally reserved by one user. Deleting an event cascades to gifts and contributions.

## Security
**Q13. How are passwords stored?**
Hashed with Werkzeug's `generate_password_hash` (salted). Login uses `check_password_hash`.

**Q14. What is CSRF and how do you prevent it?**
Cross-Site Request Forgery tricks a logged-in browser into sending a request it didn't intend. Flask-WTF's `CSRFProtect` requires a secret token in every POST form, and all our state-changing actions are POST, never GET.

**Q15. How do you stop one user editing another user's event?**
Every edit/delete route calls `owner_only()`, which compares `event.created_by` with `current_user.id` and returns 403. The buttons are hidden in the UI too, but the real protection is the server check. We have a test for this.

**Q16. What is the `next` parameter check in login?**
After login we redirect to the page the user wanted, but only if it starts with `/` and not `//`, so an attacker can't use our login link to send people to another website (open redirect).

## DevOps
**Q17. Explain your Jenkins pipeline.**
Checkout -> install dependencies in a venv -> run pytest -> build the Docker image -> push to Docker Hub -> deploy to Kubernetes. The last two only run on `main`. If tests fail the pipeline stops.

**Q18. What is the difference between CI and CD?**
CI: every push is automatically built and tested so integration problems show up early. CD: the tested artefact is automatically delivered (here: pushed and rolled out to Kubernetes).

**Q19. Why Docker?**
The app runs the same way on every machine: same Python version and same dependencies. It also gives us a versioned artefact (the image tag is the Jenkins build number).

**Q20. What does your Dockerfile do?**
Starts from `python:3.12-slim`, installs requirements first (so the layer is cached when only code changes), copies the code, runs as a non-root user, and starts gunicorn.

**Q21. Why one replica in Kubernetes?**
SQLite can't safely be written by multiple pods. For more replicas we would switch to PostgreSQL.

**Q22. What are the readiness and liveness probes?**
Both call `/health`. Readiness decides when the pod can receive traffic; liveness restarts the container if it stops responding.

**Q23. Why a PersistentVolumeClaim?**
Container storage is lost when a pod restarts. The PVC keeps the SQLite file.

## Agile and project management
**Q24. What is a user story? Show one.**
A short requirement from the user's side: "As a guest, I want to reserve a gift so that nobody else buys it", with acceptance criteria.

**Q25. What is the difference between an epic, a story and a task?**
Epic is a large theme (Reservation & Contribution), a story is one user-visible feature inside it, and a task is a piece of work for developers (add the Contribution model).

**Q26. What is planning poker?**
Team members estimate story points secretly using Fibonacci cards, reveal together, and discuss the highest and lowest votes. It reduces one person's estimate dominating.

**Q27. What is velocity and what was yours?**
The story points a team finishes per sprint. We planned about 30 points per sprint; fill in the real figure from your sprint report.

**Q28. Why `develop` and `main` branches?**
`main` is always deployable and triggers deployment. Features are integrated and tested in `develop` first, and only a tested sprint increment is merged to `main`.

**Q29. How did you use AI and how did you check its output?**
(Answer from your own experience.) Typical points: used it for first drafts of boilerplate, wrote tests for the rules, found and fixed mistakes by running the app, rejected suggestions that overcomplicated things, rewrote documentation in our own words.

## What would you improve?
**Q30.**
- Real payments (UPI/Razorpay) instead of pledges
- Notifications by email or WhatsApp
- Private events with invite links
- Move to PostgreSQL and run several replicas
- Image upload / product links for gifts
- Locking or a version column for concurrent reservations
