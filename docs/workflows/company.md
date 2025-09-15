## Company (Customer) Workflow Specification

### 1) Sign-up (Registration)
- **Inputs**: Company Name, corporate email (must match domain), PAN/TIN, GSTIN, business domain/sector, authorized contact person
- **Actions**: Create account in DRAFT; send OTP; prompt DNS TXT verification for domain ownership

### 2) Email & Domain Verification
- **Email**: OTP verification
- **Domain**: Provide DNS TXT token, detect and verify via scheduled job or on-demand check

### 3) Profile Building
- **Fields**: Logo/branding, description, company size, locations, hiring manager details
- **Validations**: Image size/type, text limits

### 4) Subscription Plan Selection
- **Tiers**: Startup, Corporate, Enterprise
- **Features**: Active job posts, profile views, priority support
- **Payments**: Gateway integration; create subscription on success

### 5) Document Upload & KYC
- **Required**: PAN/TIN Certificate, GST Certificate, Letter of Authorization, MoA, signed Service Agreement/NDA
- **Automations**: GSTN API, MCA checks, domain WHOIS cross-check
- **Storage & Validation**: File type/size, AV scan, metadata

### 6) Automated Pre-Validation
- Immediate UI feedback for missing/mismatched fields; block submission until resolved

### 7) Manual Compliance Review
- Review authenticity; Decisions: Approve / Request Additional Info / Reject
- Notify via email and in-app

### 8) Approval & Activation
- On approval: `COMPANY_ACTIVE`; dashboard access enabled

### 9) Hiring Dashboard Access
- Modules: Post jobs, search bench resources, manage shortlists

### 10) Search & Filter Candidates
- Filters: technology, experience, location, availability, budget
- Save searches; alerts for new matches

### 11) Shortlist & Communicate
- Add to shortlists; in-platform messaging; email invites for interviews

### 12) Hiring Process
- Schedule interviews; digital signature for offers/contracts; manage onboarding pipeline

---

## State Model
- `DRAFT` → `EMAIL_VERIFIED` → `DOMAIN_VERIFIED` → `PROFILE_COMPLETE` → `DOCS_SUBMITTED` → `UNDER_REVIEW` → `COMPANY_ACTIVE`

## Roles & Permissions
- `company_admin`, `company_recruiter`, `company_viewer`

## Service Endpoints (Draft)
- Auth Service
  - POST `/api/v1/auth/register-company`
  - POST `/api/v1/auth/verify-otp`
- Company Service
  - PUT `/api/v1/company/profile`
  - POST `/api/v1/company/documents`
  - GET `/api/v1/company/search`
  - POST `/api/v1/company/shortlists`
- Subscription Service
  - GET `/api/v1/subscriptions/plans`
  - POST `/api/v1/subscriptions/checkout`

## Security & Compliance
- DNS TXT tokens expire; signed URL access for documents; audit logs for search/export


