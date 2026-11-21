# GitHub Collaboration Plan

## 1. Repository setup
- Repo name: `eventnest`, public or private with all members added as collaborators.
- Add `README.md`, `.gitignore` (already in the project) and a licence if you like.
- Protect `main`: Settings -> Branches -> require a pull request and 1 approval before merging.

```bash
git init
git add .
git commit -m "chore: initial project structure"
git branch -M main
git remote add origin https://github.com/<user>/eventnest.git
git push -u origin main
git checkout -b develop && git push -u origin develop
```

## 2. Branching strategy
A simplified Git Flow.

| Branch | Purpose | Rules |
|---|---|---|
| `main` | Stable, deployed code | Only merged from `develop` at the end of a sprint. Jenkins deploys from here. |
| `develop` | Integration branch | Feature branches merge here through pull requests |
| `feature/EN-<n>-<name>` | One story or task | Created from `develop`, deleted after merge |
| `bugfix/EN-<n>-<name>` | Fix found during testing | Same as feature |

Examples: `feature/EN-3-create-event`, `feature/EN-13-contribute`, `bugfix/EN-41-negative-amount`.

## 3. Who works where
| Member | Branches |
|---|---|
| Member 1 | `feature/EN-1-auth`, `feature/EN-3-events`, `feature/EN-15-dashboard` |
| Member 2 | `feature/EN-7-gifts`, `feature/EN-11-reserve`, `feature/EN-13-contribute` |
| Member 3 | `feature/EN-18-ui-theme`, `feature/EN-14-progress-ui`, `feature/EN-17-explore` |
| Member 4 | `feature/EN-19-docker`, `feature/EN-20-jenkins`, `feature/EN-21-k8s`, `feature/EN-22-tests` |

Everyone must have commits under their own name (`git config user.name`), since individual contribution is part of the marking.

## 4. Commit messages
Format: `<type>: <what changed> (EN-<n>)`. Types: `feat`, `fix`, `docs`, `style`, `test`, `chore`, `refactor`.

```
feat: add Event model and create-event route (EN-3)
feat: reserve gift only when status is pending (EN-11)
fix: block contribution larger than remaining amount (EN-41)
style: add hover lift on event cards (EN-18)
test: cover duplicate email on register (EN-22)
chore: add Dockerfile and docker-compose (EN-19)
docs: add SRS and class diagram
ci: run pytest before docker build in Jenkinsfile (EN-20)
```
Keep commits small - one idea each.

## 5. Day-to-day flow
```bash
git checkout develop
git pull
git checkout -b feature/EN-13-contribute
# ... code ...
git add app/gifts.py app/templates/partials/_gift_card.html
git commit -m "feat: add contribute route with amount checks (EN-13)"
git push -u origin feature/EN-13-contribute
# open a Pull Request into develop on GitHub
```

## 6. Pull requests
**Template** (save as `.github/pull_request_template.md`):

```
## What does this PR do?

## Related Jira issue
EN-

## How did you test it?
- [ ] pytest passes locally
- [ ] checked in the browser

## Screenshots (if UI changed)
```

**Review rules**
1. Someone other than the author reviews it.
2. Reviewer checks: does it match the acceptance criteria, is there a test, any hard-coded values, anything that breaks an existing page.
3. Leave at least one comment even on small PRs (useful as evidence of review).
4. Use "Squash and merge" into `develop`, then delete the branch.
5. Resolve merge conflicts on your branch (`git merge develop`), not on `develop`.

## 7. Issues
Use GitHub Issues for bugs and small tasks; Jira holds the stories. Labels: `bug`, `enhancement`, `docs`, `devops`, `good first issue`.

Sample issues:
| # | Title | Label |
|---|---|---|
| 1 | Contribution form accepts negative numbers | bug |
| 2 | Add search to Explore page | enhancement |
| 3 | Jenkins fails when `venv` folder already exists | devops |
| 4 | Write README installation steps | docs |

Close issues from a PR by writing `Closes #1` in the description.

## 8. Release
At the end of each sprint: open a PR `develop -> main`, wait for Jenkins to go green, merge, and tag it.
```bash
git tag -a v0.1.0 -m "Sprint 1 - core features"
git push origin v0.1.0
```

## 9. Evidence to collect
Commit history graph per member (Insights -> Contributors), a pull request with review comments, the Issues list, and the branch list.

## 10. Responsible AI use
Write this section honestly for your team. Suggested wording: we used an AI tool for the first draft of code and documents, and everything was read, run and changed by the team: tests were run, UI was checked in the browser, and wording was edited. Anything that the AI got wrong or that we changed should be listed in the report (for example, an AI-suggested approach that we rejected and why).
