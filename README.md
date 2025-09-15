# AJA Bench – Enterprise Bench Resource Marketplace

## Table of Contents
1. [Project Overview](#1-project-overview)
2. [Technology Stack](#2-technology-stack)
3. [Architecture Overview](#3-architecture-overview)
4. [Local Development Setup](#4-local-development-setup)
5. [Deployment Guide](#5-deployment-guide)
6. [Coding Standards & Best Practices](#6-coding-standards--best-practices)
7. [Naming Conventions](#7-naming-conventions)
8. [Git Workflow & Collaboration](#8-git-workflow--collaboration)
9. [Module Onboarding & Document Validation](#9-module-onboarding--document-validation)
10. [Testing & Quality Assurance](#10-testing--quality-assurance)
11. [CI/CD Pipeline](#11-cicd-pipeline)
12. [Security & Compliance](#12-security--compliance)
13. [Glossary](#13-glossary)

---

## 1. Project Overview
AJA Bench is a **centralized marketplace** that connects bench employees supplied by vendors with hiring companies, while also offering direct opportunities for freelancers. The platform supports **subscription-based pricing** and **role-based access control (RBAC)** across three major user groups:

* **Vendors** – Upload and manage available employee profiles.
* **Companies / MNCs** – Search, shortlist, and hire resources.
* **Freelancers** – Showcase skills and accept projects directly.

---

## 2. Technology Stack
| Layer | Technology |
|-------|------------|
| **Web Frontend** | HTML • Tailwind CSS • React 18 • Vite |
| **Mobile Client** | React Native • Expo |
| **Backend API** | Python 3.12 • FastAPI • Uvicorn |
| **Data Stores** | PostgreSQL 15 (relational) • MongoDB 6 (unstructured) • Redis 7 (caching) |
| **Auth / RBAC** | Keycloak 24 (self-hosted) or AWS Cognito / Azure AD B2C |
| **Message Broker** | RabbitMQ 3.13 (async jobs, notifications) |
| **Search** | OpenSearch / Elastic 8 (full-text & filters) |
| **Dev Environment** | Docker 26 • docker-compose • make |
| **Orchestration** | Kubernetes 1.30 on AWS EKS / Azure AKS |
| **CI/CD** | GitHub Actions • Helm • Argo CD |
| **Monitoring** | Prometheus • Grafana • Loki • Sentry |
| **IaC** | Terraform • AWS CDK / Azure Bicep |

---

## 3. Architecture Overview
1. **Frontend SPA (React / React Native)** communicates with **API Gateway** via HTTPS.
2. **API Gateway** routes traffic to FastAPI micro-services:
   * `auth-service` – JWT issuance & RBAC
   * `vendor-service` – Vendor empanelment & BGV workflow
   * `company-service` – Employer onboarding & hiring logic
   * `freelancer-service` – Gig management & ratings
   * `subscription-service` – Plans, invoicing, Stripe / Razorpay integration
3. **Event Bus (RabbitMQ)** enables asynchronous background checks and email notifications.
4. **PostgreSQL** stores transactional data; **MongoDB** stores documents & logs.
5. **Redis** caches sessions and hot queries.
6. **Object Storage (S3 / Azure Blob)** retains uploaded compliance documents.
7. **Observability stack** captures metrics, logs, and traces.

---

## 4. Local Development Setup
### 4.1 Prerequisites
* Docker ≥ 26 & docker-compose v2
* Node ≥ 20 (for React tooling)
* Python ≥ 3.12 & `pyenv`
* Make (optional but recommended)

### 4.2 Clone & Project Structure
```
$ git clone git@github.com:aja-org/aja-bench.git
$ cd aja-bench
```
Directory snapshot:
```
.
├── backend/            # FastAPI micro-services
├── web/                # React web SPA
├── mobile/             # React Native app
├── libs/               # Shared code & DTOs
├── infra/              # Terraform / CDK / Bicep
└── deployment/         # Dockerfiles, Helm charts
```

### 4.3 Environment Variables
Copy examples and adjust per service:
```
cp backend/auth_service/.env.example backend/auth_service/.env
cp web/.env.example web/.env
```

### 4.4 Run Everything Locally
```
$ make dev        # or docker-compose up --build
```
Services are now accessible at:
* React SPA – `http://localhost:3000`
* FastAPI Gateway – `http://localhost:8000/docs`
* Keycloak – `http://localhost:8080`
### Quickstart (this repo)
1. Install Docker Desktop
2. In a terminal from repo root:
   - `docker compose up --build`
3. Open `http://localhost:3000` (web) and `http://localhost:8000/healthz` (API)


---

## Additional Documentation
- Workflows
  - Vendor: `docs/workflows/vendor.md`
  - Company: `docs/workflows/company.md`
  - Freelancer: `docs/workflows/freelancer.md`
- Architecture
  - AWS vs Open-Source: `docs/architecture/aws_vs_oss.md`
- Data Models
  - Initial schema: `docs/data-models/schema.md`
- API Contracts
  - Service inventories: `docs/api/README.md`

---

## 5. Deployment Guide
### 5.1 AWS (EKS)
1. `terraform apply` ➜ VPC, RDS, EKS, S3, OpenSearch, SQS.
2. `helm repo add aja ./deployment/helm` ➜ install umbrella chart.
3. `kubectl apply -k infra/k8s/overlays/prod`.
4. Configure Route 53 & ACM for TLS.

### 5.2 Azure (AKS)
1. `az bicep build --file infra/azure/main.bicep && az deployment sub create ...`.
2. Enable Azure AD B2C & Key Vault CSI driver.
3. Use Azure Container Registry & `helm upgrade --install`.

---

## 6. Coding Standards & Best Practices
### 6.1 Frontend
* **Component files**: `PascalCase.tsx`; hooks `useCamelCase.ts`.
* **State** via React Query; central store only where required.
* Enforce formatting with **Prettier** & lint with **ESLint** + **typescript-eslint**.

### 6.2 Backend
* One **Pydantic** schema per endpoint request/response.
* Routes grouped under `api/v1/{module}`; async DB access via **SQLModel**.
* Lint with **ruff**; static-type with **mypy**; unit tests with **pytest**.
* 80 %+ coverage enforced by CI.

### 6.3 General
* Twelve-Factor; secrets via Vault / AWS Secrets Manager.
* Use feature toggles (Unleash) for risky releases.
* Document every public interface with OpenAPI / Swagger.

---

## 7. Naming Conventions
| Context | Convention | Example |
|---------|------------|---------|
| **React component** | `PascalCase` file & export | `EmployeeCard.tsx` |
| **React hook** | `useCamelCase.ts` | `useAuth.ts` |
| **Python module** | `snake_case.py` | `bgv_service.py` |
| **Kubernetes resource** | `kebab-case` | `vendor-service-deployment.yaml` |
| **Terraform** | `snake_case.tf` | `eks_cluster.tf` |

### Git Branches
* **main** – production (protected)
* **develop** – integration (protected)
* **feature/**`<JIRA-KEY>-short-desc`
* **bugfix/**`<JIRA-KEY>-short-desc`
* **hotfix/**`<version>`
* **release/**`<version>`

### Commit Messages (Conventional Commits)
```
<type>(scope): <subject>

body (optional)

BREAKING CHANGE: details (optional)
```
Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`.

---

## 8. Git Workflow & Collaboration
1. **Fork & PR**: All changes via pull requests targeting `develop`.
2. **Pre-commit hooks**: run `lint`, `type-check`, `unit-tests`.
3. **Required reviews**: 2 approvals + passing CI before merge.
4. **Rebase over merge**: `git pull --rebase origin develop` to avoid extra merge commits.
5. **Secrets scanning**: enabled via **GitGuardian**; pipeline fails on detection.
6. **Common Pitfalls & Remedies**
   * Committing generated files ➜ add to `.gitignore`.
   * Huge PRs ➜ split by feature flag.
   * Merge conflicts ➜ rebase frequently, keep branches short-lived.
   * Divergent histories ➜ never force-push to shared branches.

---

## 9. Module Onboarding & Document Validation
### 9.1 Vendor Empanelment Workflow
| Step | Actor | Action |
|------|-------|--------|
| 1 | Vendor | Complete **Vendor Registration Form** *(`vendor-registration.tsx`)* with: legal name, CIN, GSTIN, PAN, HQ address, years in operation, contact person, domain focus. |
| 2 | Vendor | Upload mandatory docs:<br>• Certificate of Incorporation<br>• GST Certificate<br>• PAN Card<br>• Audited Financials (last 2 yrs)<br>• Signed NDA & MSA |
| 3 | System | Perform **Auto-validation**:<br>• File type & size<br>• Expiry dates<br>• Virus scan via ClamAV |
| 4 | BGV Service | Trigger **Background Verification**:
  1. **Corporate identity check** – MCA API match CIN & directors.
  2. **GST validation** – GSTN public API.
  3. **Watch-list screening** – Refinitiv World-Check.
  4. **Financial health** – Dun & Bradstreet score API.
  5. **Compliance review** – Manual by compliance team in admin portal. |
| 5 | Compliance | Approve / Reject / Request-Changes; auto-notify vendor. |
| 6 | Vendor | Respond if changes requested. |
| 7 | System | On approval ➜ status `ACTIVE`; JWT gains `role:vendor_verified`. |

### 9.2 Company (Customer) Onboarding Workflow
Similar to Naukri employer signup.
1. **Signup Form**: corporate email (`@company.com`) ➜ send OTP + DNS TXT verification.
2. Upload docs: Company PAN / TIN, GSTIN, Letter of Authorization, MoA, NDA.
3. Automated checks: GSTN, MCA, domain WHOIS match.
4. Compliance team approval ➜ status `CUSTOMER_ACTIVE`; access to hiring dashboard.

### 9.3 Freelancer Onboarding Workflow (Fiverr-like)
1. **Sign-up**: email / Google / LinkedIn OAuth ➜ email verification.
2. **Profile Build Wizard**:
   * Personal details & photo (face detection check).
   * Skills & categories (multi-select taxonomy).
   * Portfolio uploads & optional video intro.
   * Hourly rate & availability calendar.
3. **KYC Verification** (Aadhaar / Passport OCR via IDfy API).
4. **Skill Tests** (optional) using HackerRank.
5. **Profile Review** (automated + moderator). If approved ➜ status `FREELANCER_ACTIVE`.

---

## 10. Testing & Quality Assurance
* **Unit Tests** – pytest & React Testing Library.
* **Integration Tests** – docker-compose in CI.
* **E2E Tests** – Playwright headless against staging.
* **Performance** – k6 scripts in pipeline.
* **Security** – OWASP ZAP nightly container.

---

## 11. CI/CD Pipeline
```
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        language: [python, node]
    steps:
      - uses: actions/checkout@v4
      - name: Setup ${{ matrix.language }}
        uses: actions/setup-${{ matrix.language }}@v4
      - run: make ci-${{ matrix.language }}
  build-and-push:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: docker/setup-qemu-action@v3
      - uses: docker/setup-buildx-action@v3
      - run: make docker-push
  deploy:
    needs: build-and-push
    uses: argo/actions-deploy@v1
```

---

## 12. Security & Compliance
* **Encryption** – TLS 1.3; AES-256 at rest (RDS, S3).
* **RBAC** – Keycloak realms ➜ roles: `vendor`, `vendor_verified`, `customer`, `freelancer`, `admin`.
* **Logging** – JSON logs shipped to Loki; PII masked.
* **Audit Trails** – Immutable in OpenSearch + S3 Glacier.
* **Periodic Pen-Tests** – Bi-annually by third-party.

---

## 13. Glossary
| Term | Meaning |
|------|---------|
| **BGV** | Background Verification |
| **CIN** | Corporate Identification Number (India) |
| **MSA** | Master Service Agreement |
| **KYC** | Know Your Customer |
| **JWT** | JSON Web Token |
| **SPA** | Single-Page Application |

---

> **This README is the single source of truth for building, deploying, and maintaining AJA Bench. Every contributor must read and follow the guidelines herein.**