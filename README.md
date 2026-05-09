# Career Guidance Platform

A web app that takes your skills and interests and tells you which careers actually match them — with a breakdown of what you'd need to do to get there.

**Live:** https://career-guidance.uksouth.cloudapp.azure.com

---

## What it does

You fill in a short assessment (skills, interests, what kind of work environment you want) and the app scores all 59 careers in the database against your profile using TF-IDF + cosine similarity. The results show a ranked list with match percentages, and each career has a three-phase roadmap with specific certifications to aim for.

It's not trying to replace a careers advisor. It's more of a starting point — a quick way to see which directions are worth exploring based on what you already know.

## Stack

Three services, each in its own container:

**Frontend** — React 18 + TypeScript + Material UI v5, built with Vite. Dark theme (`#6366F1` indigo). The assessment is a four-step wizard; results are sortable by match score, salary, or growth rate.

**Backend** — FastAPI + SQLite. Handles user profiles and career data. Uses `httpx` async client to talk to the ML service, with a keyword-overlap fallback if the ML service isn't available yet.

**ML service** — scikit-learn. Trains a `TfidfVectorizer` on startup via a Kubernetes init container, saves the model to a shared volume, then serves `/predict` requests. Normalises common abbreviations before vectorising (`k8s → kubernetes`, `js → javascript`, etc.) so the matching is consistent regardless of how someone phrases their skills.

## Running locally

```bash
docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/docs
- ML service: http://localhost:8001

## Kubernetes (AKS)

The `k8s/` directory has everything. Apply in this order:

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/cluster-issuer.yaml
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/ml-service-deployment.yaml
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/hpa.yaml
kubectl apply -f k8s/ingress.yaml
```

You'll need nginx-ingress and cert-manager first:

```bash
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm repo add jetstack https://charts.jetstack.io
helm repo update
helm install ingress-nginx ingress-nginx/ingress-nginx -n ingress-nginx --create-namespace
helm install cert-manager jetstack/cert-manager -n cert-manager --create-namespace --set crds.enabled=true
```

**Azure-specific gotcha:** nginx-ingress sets up an HTTP health probe by default. nginx returns 404 for the probe path, which Azure Standard LB treats as unhealthy and silently drops all incoming traffic. Fix it with one annotation:

```bash
kubectl annotate svc ingress-nginx-controller -n ingress-nginx \
  "service.beta.kubernetes.io/azure-load-balancer-health-probe-request-path=/healthz"
```

`/healthz` on the nginx-ingress controller returns 200. Probe passes, traffic flows. Documented here because it's not obvious and cost a few hours.

## API

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| POST | `/api/users/profile` | Save assessment |
| GET | `/api/users/{id}` | Get profile |
| POST | `/api/recommendations` | Ranked career list |
| GET | `/api/careers` | All 59 careers |
| GET | `/api/careers/{id}` | Career + roadmap + certs |
| GET | `/api/skills` | Skills taxonomy |

## Project structure

```
├── frontend/          React app
├── backend/
│   ├── main.py        API + DB logic
│   └── career_data.py 59 careers, 3-phase roadmaps, certifications
├── ml-service/
│   ├── main.py        Inference service
│   └── train_model.py Run this to rebuild the model
├── k8s/               Kubernetes manifests
└── docker-compose.yml Local dev
```

## Design decisions and limitations

The recommendation model is content-based only — it matches on features, not on what other users did. No cold-start problem, and no user data leaves the browser (profiles are stored in `localStorage`, nothing personal goes server-side).

SQLite works here but wouldn't hold up under heavy concurrent writes. Swapping it for Postgres is straightforward since the path comes from `DATABASE_URL`.

The ML service PVC is `ReadWriteOnce` (Azure Disk), so all its replicas end up on the same node. It works, but Azure Files with `ReadWriteMany` would be cleaner if you're scaling aggressively.

---

BSc Computer Science, University of West London — 2025/26
