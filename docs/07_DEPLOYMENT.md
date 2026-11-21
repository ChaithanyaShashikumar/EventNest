# Deployment Guide

## 1. Run locally (no Docker)
```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
python seed.py                    # optional demo data
python run.py                     # http://localhost:5000
```
Demo logins (password `eventnest123`): meera@example.com, karthik@example.com, divya@example.com, arjun@example.com.

Run tests: `pytest -q`

## 2. Run with Docker
```bash
docker compose up --build -d
docker compose exec web python seed.py    # optional demo data
```
Open http://localhost:5000. The database lives in the `eventnest_data` volume, so it survives `docker compose down` (use `down -v` to wipe it).

Set your own secret: `SECRET_KEY=some-long-random-text docker compose up -d`

## 3. Jenkins setup
**Prerequisites** on the Jenkins machine: Git, Python 3 with `venv`, Docker CLI (Jenkins user must be in the `docker` group), `kubectl`.

1. Install Jenkins and the plugins: *Pipeline*, *Git*, *Credentials Binding*, *JUnit*, *GitHub*.
2. Add credentials (Manage Jenkins -> Credentials):
   - `dockerhub-creds` : Username with password (Docker Hub)
   - `kubeconfig` : Secret file (your cluster's kubeconfig)
3. New Item -> **Multibranch Pipeline** -> add the GitHub repo as branch source. Jenkins finds the `Jenkinsfile` automatically. (A plain Pipeline job also works; the deploy stages run when the branch is `main`.)
4. Edit `DOCKER_USER` at the top of the `Jenkinsfile`.
5. Trigger builds on every push: either GitHub webhook (`http://<jenkins>/github-webhook/`) or *Scan Multibranch Pipeline Triggers* every few minutes if Jenkins isn't reachable from the internet.

**Pipeline stages**

| Stage | What it does |
|---|---|
| Checkout | Pulls the code |
| Install | Creates `venv`, installs requirements |
| Test | Runs pytest, publishes the JUnit report |
| Docker Build | Builds image tagged with the build number and `latest` |
| Push Image | Pushes both tags to Docker Hub (only `main`) |
| Deploy to Kubernetes | Puts the new tag into `k8s/deployment.yaml`, applies it and waits for rollout (only `main`) |

A failing test stops everything after it, so a broken build never gets an image.

## 4. Kubernetes (Minikube is enough)
```bash
minikube start
kubectl apply -f k8s/deployment.yaml     # edit the image line first, or let Jenkins do it
kubectl get pods
minikube service eventnest-svc --url     # opens the NodePort URL
```
Notes:
- One replica and `Recreate` strategy on purpose: SQLite can't be written by two pods at the same time.
- Data is on a PersistentVolumeClaim, so it survives pod restarts.
- Replace the secret value in `k8s/deployment.yaml` before real use, and don't commit real secrets.
- If the cluster can't reach Docker Hub, run `minikube image load <image>` or use `eval $(minikube docker-env)` before building.
- Seed demo data: `kubectl exec deploy/eventnest -- python seed.py`

## 5. Free cloud option
If Kubernetes is too heavy for your machine, the same Docker image runs on Render or Railway (free tier): connect the GitHub repo, choose Docker, set `SECRET_KEY`, and add a small persistent disk mounted at `/app/instance`. Without a disk the SQLite file is wiped on every redeploy.

## 6. Health check
`GET /health` returns `{"status":"ok"}`. It is used by the Docker `HEALTHCHECK` and the Kubernetes readiness and liveness probes.

## 7. Troubleshooting
| Problem | Fix |
|---|---|
| `unable to open database file` | The `instance/` folder must exist and be writable (the app creates it; in Docker make sure the volume isn't read-only) |
| Jenkins: `docker: permission denied` | `sudo usermod -aG docker jenkins` and restart Jenkins |
| Pod `ImagePullBackOff` | Wrong `DOCKER_USER`, image not pushed, or private repo without a pull secret |
| Forms show "CSRF token missing" | Session cookie blocked, or `SECRET_KEY` changed between requests (multiple workers with different keys) |
| Port 5000 busy | Change the left side of `5000:5000` in compose |
