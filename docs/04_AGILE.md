# AGILE PROJECT DOCUMENTATION
# EventNest – Smart Event Need, Gift Reservation & Contribution Platform

## 1. Introduction

EventNest is a web-based event management and gift reservation platform designed to help people organise events and coordinate gifts among family members and friends.

During celebrations and special occasions, guests may purchase duplicate gifts or items that the organiser does not need. EventNest addresses this problem by allowing organisers to create events, publish gift wishlists, and let guests reserve gifts or contribute towards expensive items.

The project was developed using an iterative approach, with requirements, development activities, testing and deployment organised using Agile project management practices.

## 2. Product Vision

**For** families and friends planning celebrations and functions, **EventNest is** a smart event need, gift reservation and contribution platform that allows organisers to publish their requirements and guests to reserve gifts or contribute towards shared purchases.

Unlike traditional communication methods such as WhatsApp groups and paper lists, EventNest provides a centralised platform where guests can view event details, check gift availability, make reservations and contribute towards gifts.

**Project vision:** To make event planning and gift coordination easier, more organised and more transparent.

## 3. Project Team and Responsibilities

The following team members and contributions are documented based on the available project collaboration records.

| Team Member | Confirmed Contribution |
|---|---|
| Chaithanya | Original GitHub repository owner, project coordination, application integration and overall project development. |
| Tejashree | Created `docs/USER_GUIDE.md` and contributed through GitHub Pull Request #2. |
| Gnanavi | Created `docs/TEST_CASES.md` containing 12 proposed functional test cases and contributed through GitHub Pull Request #1. |

### Team Collaboration

The team collaborated on application development, project planning, documentation, testing and integration.

GitHub was used for source-code collaboration, branches, commits and pull requests. Jira was used to organise the project backlog, epic and user stories.

The individual responsibilities for the remaining development and DevOps activities should be described according to each member's actual contribution.

## 4. Agile Methodology

EventNest followed an iterative and incremental development approach.

The project work was organised into manageable activities:

1. Project planning and requirement identification.
2. Software requirement analysis.
3. System design and architecture.
4. Application development.
5. Integration and testing.
6. Containerisation and CI/CD.
7. Kubernetes deployment.
8. Documentation and final verification.

The team used Jira to organise project work and track user stories.

### 4.1 Agile Principles Applied

- Divide the project into smaller and manageable activities.
- Prioritise important application features.
- Encourage communication and collaboration.
- Review implementation results regularly.
- Test application functionality throughout development.
- Improve the system based on testing and feedback.

## 5. Product Backlog

The product backlog contains the major features and activities required to develop EventNest.

Story points were estimated collaboratively by the team using the Fibonacci estimation scale.

| ID | Epic | User Story | Points | Priority |
|---|---|---|---:|---|
| US-01 | Authentication | Register an account | 3 | High |
| US-02 | Authentication | Log in and log out | 2 | High |
| US-03 | Event Management | Create an event | 3 | High |
| US-04 | Event Management | View an event page | 2 | High |
| US-05 | Event Management | Edit an event | 2 | Medium |
| US-06 | Event Management | Delete an event | 2 | Medium |
| US-07 | Gift Wishlist | Add a gift to an event | 3 | High |
| US-08 | Gift Wishlist | Edit or delete a gift | 2 | Medium |
| US-09 | Gift Wishlist | Set gift priority | 2 | Medium |
| US-10 | Gift Wishlist | Mark a gift as reserved | 2 | Medium |
| US-11 | Reservation | Reserve a gift as a guest | 5 | High |
| US-12 | Reservation | Release a reservation | 2 | Low |
| US-13 | Contribution | Contribute towards a gift | 5 | High |
| US-14 | Contribution | View contribution progress | 3 | High |
| US-15 | Dashboard | View dashboard totals | 3 | High |
| US-16 | Dashboard | View personal activity | 2 | Low |
| US-17 | Discovery | Search and explore events | 2 | Medium |
| US-18 | User Interface | Responsive application design | 5 | Medium |
| US-19 | DevOps | Containerise the application using Docker | 3 | High |
| US-20 | DevOps | Configure Jenkins build and test pipeline | 5 | High |
| US-21 | DevOps | Deploy the application using Kubernetes | 5 | High |
| US-22 | Quality | Automated testing of application rules | 3 | High |

**Total estimated story points: 66**

## 6. User Stories and Acceptance Criteria

### US-01: User Registration

As a visitor, I want to create an account so that I can organise or participate in events.

Acceptance criteria:
- Users can register using their name, email and password.
- Email addresses must be unique.
- Password validation must be performed.
- Passwords must be stored securely.

### US-02: User Login and Logout

As a registered user, I want to log in and log out so that I can securely access my account.

Acceptance criteria:
- Valid credentials allow the user to log in.
- Invalid credentials display an appropriate error.
- Logout ends the user session.
- Protected pages require authentication.

### US-03: Create Event

As an organiser, I want to create an event so that guests can view the event details.

Acceptance criteria:
- Event title, type, date and location are entered.
- Required fields are validated.
- The organiser can view the created event.

### US-04: View Event

As a guest, I want to view event details and gift requirements.

Acceptance criteria:
- Event information is displayed.
- Gift wishlist items are visible.
- Gift priority and reservation status are displayed.

### US-05 and US-06: Edit and Delete Events

As an organiser, I want to modify or remove my events.

Acceptance criteria:
- Only authorised organisers can modify their events.
- Event details can be updated.
- Deletion removes the event and its related records according to the application logic.

### US-07: Add Gift

As an organiser, I want to add gifts to my wishlist.

Acceptance criteria:
- Gift name and price are provided.
- Gift information is saved.
- Gift priority and status are maintained.

### US-08: Edit and Delete Gift

As an organiser, I want to update or remove gifts from my wishlist.

Acceptance criteria:
- Gift details can be modified.
- Gift information can be deleted.
- Contribution-related restrictions are handled appropriately.

### US-09: Set Gift Priority

As an organiser, I want to assign priority to gifts.

Acceptance criteria:
- Gifts can be assigned High, Medium or Low priority.
- The wishlist displays gifts according to priority.

### US-10: Mark Gift as Reserved

As an organiser, I want to mark an eligible gift as reserved.

Acceptance criteria:
- Eligible gifts can be marked reserved.
- The reservation status is displayed.

### US-11: Reserve Gift

As a guest, I want to reserve a gift so that duplicate purchases can be avoided.

Acceptance criteria:
- A guest must be logged in.
- An available gift can be reserved.
- A reserved gift cannot be reserved again by another guest.
- Reservation status is updated.

### US-12: Release Reservation

As a guest, I want to release my reservation if I can no longer purchase the gift.

Acceptance criteria:
- An authorised user can release a reservation.
- The gift becomes available again.

### US-13: Contribute Towards a Gift

As a guest, I want to contribute towards an expensive gift so that multiple people can share its cost.

Acceptance criteria:
- Users can enter a contribution amount.
- Contribution amounts must be valid.
- Contributions are stored.
- The remaining amount is calculated.

### US-14: Contribution Progress

As a guest, I want to view the progress of contributions.

Acceptance criteria:
- Total amount contributed is displayed.
- Remaining amount is calculated.
- Progress is updated as contributions are added.
- Fully funded status is displayed when the target is reached.

### US-15: Organizer Dashboard

As an organiser, I want to view event and gift statistics.

Acceptance criteria:
- Dashboard displays relevant event and gift totals.
- Reserved and pending gift counts are available.
- Contribution information is displayed.

### US-16: Personal Activity

As a user, I want to view gifts I reserved and contributions I made.

Acceptance criteria:
- Reserved gifts are listed.
- Contributions are listed.
- Related event information is accessible.

### US-17: Event Discovery

As a visitor, I want to explore events.

Acceptance criteria:
- Available events are displayed.
- Search can be performed using event information.

### US-18: Responsive User Interface

As a user, I want an interface that works on different devices.

Acceptance criteria:
- Pages adapt to different screen sizes.
- Navigation and forms remain usable.
- Event and gift cards are displayed clearly.

### US-19: Docker Containerisation

The application should be packaged using Docker.

Acceptance criteria:
- A Docker image can be built.
- Docker Compose starts the application.
- The application is accessible on the configured port.
- Persistent storage is configured.

### US-20: Jenkins CI Pipeline

The project should use Jenkins to automate build and testing activities.

Acceptance criteria:
- Jenkins checks out the source code.
- Dependencies are installed.
- Automated tests are executed.
- Docker image build is performed.
- Failed tests cause the pipeline to fail.

### US-21: Kubernetes Deployment

The application should run using Kubernetes resources.

Acceptance criteria:
- Kubernetes deployment resources are configured.
- The application pod becomes ready.
- A Kubernetes service exposes the application.
- The application health endpoint can be verified.

### US-22: Automated Testing

The application should have automated tests for important functionality.

Acceptance criteria:
- Automated tests are written using pytest.
- Tests cover important application features.
- Test execution results are reviewed.
- Jenkins executes the test suite.

## 7. Sprint Planning

The project backlog was organised into two planned development sprints.

### 7.1 Sprint 1 – Core Application Features

**Sprint goal:** Develop the core EventNest application features, including authentication, event creation, gift management and reservations.

| User Story | Description | Points |
|---|---|---:|
| US-01 | Registration | 3 |
| US-02 | Login and Logout | 2 |
| US-03 | Create Event | 3 |
| US-04 | View Event | 2 |
| US-07 | Add Gift | 3 |
| US-09 | Set Priority | 2 |
| US-10 | Mark Reserved | 2 |
| US-11 | Reserve Gift | 5 |
| US-18 | Responsive Design | 5 |
| US-19 | Docker Containerisation | 3 |
| **Total** | | **30** |

### 7.2 Sprint 2 – Contributions, Dashboard and DevOps

**Sprint goal:** Complete the remaining application features, automated testing and deployment activities.

| User Story | Description | Points |
|---|---|---:|
| US-05 | Edit Event | 2 |
| US-06 | Delete Event | 2 |
| US-08 | Edit and Delete Gift | 2 |
| US-12 | Release Reservation | 2 |
| US-13 | Gift Contributions | 5 |
| US-14 | Contribution Progress | 3 |
| US-15 | Dashboard | 3 |
| US-16 | Personal Activity | 2 |
| US-17 | Event Discovery | 2 |
| US-22 | Automated Testing | 3 |
| US-20 | Jenkins Pipeline | 5 |
| US-21 | Kubernetes Deployment | 5 |
| **Total** | | **36** |

**Overall backlog estimate: 66 story points.**

These sprint allocations represent the planned organisation of work; actual completion status should be taken from the project and Jira evidence.

## 8. Team-Based Story Point Estimation

The EventNest team collaboratively estimated the complexity of the user stories during backlog planning.

Team members discussed implementation effort, technical complexity, dependencies and possible challenges before agreeing on story-point values.

The Fibonacci estimation scale was used.

| Story Points | Meaning |
|---|---|
| 1 | Very simple task |
| 2 | Simple task |
| 3 | Moderate complexity |
| 5 | High complexity |
| 8 | Very high complexity |

The estimates in the product backlog represent the team's agreed estimates and were used during sprint planning.

**Note:** The team used collaborative estimation. Individual Planning Poker votes were not separately recorded.

## 9. Work Breakdown Structure (WBS)

The Work Breakdown Structure divides the EventNest project into smaller deliverables and activities.

### 1. Project Planning
- Identify the problem.
- Define project objectives.
- Identify project stakeholders.
- Define the project scope.
- Create the Jira project.

### 2. Requirement Analysis
- Identify functional requirements.
- Identify non-functional requirements.
- Prepare the Software Requirements Specification.
- Define user stories and acceptance criteria.

### 3. System Design
- Design the application architecture.
- Prepare the Software Design Specification.
- Prepare use-case diagrams.
- Prepare activity diagrams.
- Prepare sequence diagrams.
- Prepare class diagrams.
- Design database entities and relationships.

### 4. Application Development
- Develop registration and authentication.
- Develop event management.
- Develop gift wishlist management.
- Implement gift reservations.
- Implement contributions.
- Develop the dashboard.
- Implement event discovery.
- Develop the responsive interface.

### 5. Testing
- Prepare functional test cases.
- Test registration and login.
- Test event management.
- Test gift reservations.
- Test contributions.
- Execute automated pytest tests.
- Review test results.

### 6. DevOps and Deployment
- Manage source code using Git and GitHub.
- Create Dockerfile and Docker Compose configuration.
- Configure Jenkins pipeline.
- Automate dependency installation and testing.
- Build Docker images.
- Configure Kubernetes deployment.
- Configure Kubernetes service.
- Verify application availability.

### 7. Documentation and Delivery
- Prepare technical documentation.
- Maintain Jira project records.
- Maintain GitHub collaboration records.
- Prepare the user guide.
- Prepare test-case documentation.
- Capture implementation and deployment evidence.
- Prepare the final ABL report.
- Prepare for the viva.

## 10. Software Development Life Cycle (SDLC)

EventNest followed a structured software development process consisting of the following phases.

### 10.1 Planning

The team identified the problem of duplicate and unnecessary gifts during celebrations. The project objectives, scope and major features were discussed.

Jira was used to organise the project backlog and track work.

### 10.2 Requirement Analysis

Functional and non-functional requirements were identified.

Functional requirements included:
- User registration and authentication.
- Event creation and management.
- Gift wishlist management.
- Gift reservations.
- Contributions and progress tracking.
- Dashboard and event discovery.

Non-functional requirements included usability, security, reliability, maintainability and responsive design.

The requirements were documented in the SRS.

### 10.3 System Design

The application architecture, database structure, modules and user interactions were designed.

The SDS and UML diagrams were prepared to describe the system's structure and behaviour.

### 10.4 Implementation

The EventNest application was implemented using Flask, Python, SQLAlchemy, SQLite, Jinja2, HTML, CSS and JavaScript.

The application was organised into modules for authentication, events and gifts.

Git and GitHub were used for source-code management and collaboration.

### 10.5 Testing

The application was tested to verify its important features and business rules.

Pytest was used for automated testing. The Jenkins pipeline executed the test suite and reported its results.

The recorded automated test result was 13 passed tests.

### 10.6 Deployment

Docker was used to package the application into a container image.

Jenkins automated the checkout, dependency installation, test execution and Docker image build stages.

Kubernetes was configured to deploy the application using deployment and service resources.

The application was verified through the local Kubernetes service.

### 10.7 Maintenance

Maintenance involves fixing defects, improving existing features, updating dependencies and extending the application based on future requirements and feedback.

GitHub can be used to manage future source-code updates and improvements.

## 11. GitHub Collaboration and Team Workflow

GitHub was used as the central platform for source-code management and collaboration.

The original EventNest repository was maintained by Chaithanya.

Two team contributions were integrated through separate pull requests.

### 11.1 Gnanavi's Contribution

- Created a separate GitHub branch named `docs/gnanavi-test-cases`.
- Prepared `docs/TEST_CASES.md`.
- Added 12 proposed functional test cases.
- Submitted GitHub Pull Request #1.
- The pull request was reviewed and merged into the original repository.

### 11.2 Tejashree's Contribution

- Created a separate GitHub branch named `docs/tejashree-user-guide`.
- Prepared `docs/USER_GUIDE.md`.
- Submitted GitHub Pull Request #2.
- The pull request was reviewed and merged into the original repository.

### 11.3 Chaithanya's Contribution

- Maintained the original EventNest GitHub repository.
- Coordinated the integration of team contributions.
- Maintained project documentation and repository updates.
- Added the EventNest story map.
- Updated the Kubernetes deployment configuration.
- Committed and pushed the story map and Kubernetes configuration changes.

### 11.4 GitHub Workflow

The collaboration process involved:

1. Creating a separate branch for a contribution.
2. Making the required changes.
3. Committing the changes.
4. Pushing the branch to GitHub.
5. Creating a pull request.
6. Reviewing the changes.
7. Merging approved contributions into the main repository.

## 12. Definition of Done

A task or user story is considered complete when:

- Its implementation satisfies the defined acceptance criteria.
- Related changes are integrated into the project.
- Relevant automated tests pass.
- Manual verification is performed where applicable.
- Documentation is updated when necessary.
- The corresponding Jira issue reflects its actual status.

## 13. Project Retrospective

The retrospective reviews the project experience and identifies possible improvements.

| Went Well | Areas for Improvement | Future Action |
|---|---|---|
| Team collaboration through GitHub | Improve consistency in progress updates | Maintain regular Jira updates |
| Separate pull requests for documentation contributions | Integrate changes early | Review changes regularly |
| Application features were implemented and tested | Improve early integration testing | Test modules during development |
| Docker containerisation was completed | Improve deployment automation | Automate more deployment activities |
| Jenkins pipeline executed successfully | Improve pipeline stages over time | Extend automated CI/CD capabilities |
| Kubernetes deployment was verified | Improve deployment portability | Use a shared image registry for multi-machine deployments |

## 14. Conclusion

Agile project management practices helped organise the development of EventNest into manageable activities.

The team used Jira for project tracking and GitHub for collaboration and source-code management. The application was developed using Flask and related web technologies, tested using pytest, containerised using Docker, integrated with Jenkins for automated build and testing, and deployed using Kubernetes.

The project provided practical experience in software development, Agile planning, teamwork, version control, automated testing, containerisation and deployment.

EventNest demonstrates how an organised software development process and DevOps practices can be used to develop and deliver a functional web application.