# Jira Setup Guide

## 1. Create the project
1. Sign up at atlassian.com (free plan is fine).
2. Create project -> **Scrum** template -> *Team-managed*.
3. Name: `EventNest`, key: `EN`.
4. Invite the other three members by email.

## 2. Epics
| Key | Epic |
|---|---|
| EN-1 | Authentication |
| EN-2 | Event Management |
| EN-3 | Gift Wishlist |
| EN-4 | Reservation & Contribution |
| EN-5 | Dashboard & Discovery |
| EN-6 | UI / UX |
| EN-7 | DevOps & CI/CD |
| EN-8 | Testing & Documentation |

## 3. Stories
Create one story per user story in `04_AGILE.md` (US-01 ... US-22). Use the title "As a ..., I want ..., so that ..." in the summary and paste the acceptance criteria in the description. Link each story to its epic and add the story point value.

| Epic | Stories |
|---|---|
| Authentication | US-01, US-02 |
| Event Management | US-03, US-04, US-05, US-06 |
| Gift Wishlist | US-07, US-08, US-09, US-10 |
| Reservation & Contribution | US-11, US-12, US-13, US-14 |
| Dashboard & Discovery | US-15, US-16, US-17 |
| UI / UX | US-18 |
| DevOps & CI/CD | US-19, US-20, US-21 |
| Testing & Documentation | US-22 |

## 4. Tasks (sub-tasks under a story)
Example for US-13 *Contribute*:
- EN-31 Add `Contribution` model
- EN-32 Write `contribute` route with amount validation
- EN-33 Add contribute form + quick-amount buttons
- EN-34 Auto-set status to funded
- EN-35 Write pytest tests for overpay / negative amount
- EN-36 Peer review and merge

Every task gets an assignee, a time estimate, and the story as parent.

## 5. Workflow
Use the default board columns, with one small addition (Code Review) because we use pull requests:

```mermaid
flowchart LR
    A[To Do] --> B[In Progress] --> C[Code Review] --> D[Testing] --> E[Done]
    C -- changes requested --> B
    D -- bug found --> B
```

| Column | Meaning |
|---|---|
| To Do | In the sprint, not started |
| In Progress | Someone is coding it, branch exists |
| Code Review | Pull request open |
| Testing | Merged to `develop`, being checked against acceptance criteria |
| Done | Meets the Definition of Done |

In Project settings -> Board, add the extra columns and map the statuses.

## 6. Running a sprint
1. **Backlog** tab: drag stories into "Sprint 1", set goal and dates.
2. Start sprint. Do a short daily stand-up in front of the board.
3. Update the **Burndown chart** (Reports) at the end of each day and take a screenshot for the report.
4. At the end, complete the sprint; unfinished stories go back to the backlog or into Sprint 2.
5. Write the retrospective in Confluence or in the sprint description.

## 6.1 Planning poker in Jira
Jira doesn't have it built in. Do it by hand: each member shows a number from 1, 2, 3, 5, 8, discuss the highest and lowest, vote again, and enter the agreed value in the *Story point estimate* field.

## 7. Linking Jira with GitHub
Put the issue key in branch names and commits (`feature/EN-13-contribute`, `EN-13: validate amount`). If the GitHub for Jira app is installed, Jira shows the branches and pull requests on the story.

## 8. Screenshots to collect for the report
Backlog view, active sprint board, an epic with its stories, one story with acceptance criteria, burndown chart, and the sprint report.
