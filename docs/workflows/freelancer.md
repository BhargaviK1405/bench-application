## Freelancer Workflow Specification

### 1) Sign-up
- Options: Email+Password, Google OAuth, LinkedIn OAuth
- Create account in `PENDING_VERIFICATION`

### 2) Email Verification
- Send link; on click, mark verified and unlock profile wizard

### 3) Profile Building Wizard
- Steps: Personal info & photo, technologies & skills (taxonomy), experience & education, portfolio uploads (docs/images/links), optional video intro, rate preferences (hourly/fixed), availability calendar, certifications & achievements
- Validations: Image/video size, content policy checks, profanity filters

### 4) KYC / Identity Verification
- Upload government ID (Aadhaar/Passport), address proof
- OCR + facial match via provider (e.g., IDfy)

### 5) Optional Skill Assessment
- Invite to tests (e.g., HackerRank); scores shown on profile

### 6) Profile Review
- Moderator checks completeness & policy compliance (photo clarity, portfolio authenticity)
- Decisions: Approve / Request Changes / Reject

### 7) Activation
- On approval: `FREELANCER_ACTIVE`; full privileges

### 8) Project Discovery
- Browse job board with filters; save favorites

### 9) Proposal Submission & Hiring
- Submit proposals (cover letter, timeline, budget, samples); client may request interviews

### 10) Project Execution
- Milestones tracking; chat with file exchanges; progress updates

### 11) Completion, Rating & Payment
- On acceptance, release escrow; mutual ratings; wallet/bank disbursement

---

## State Model
- `PENDING_VERIFICATION` → `PROFILE_COMPLETE` → `KYC_SUBMITTED` → `UNDER_REVIEW` → `FREELANCER_ACTIVE`

## Roles & Permissions
- `freelancer`

## Service Endpoints (Draft)
- Auth Service
  - POST `/api/v1/auth/register-freelancer`
  - POST `/api/v1/auth/verify-email`
- Freelancer Service
  - PUT `/api/v1/freelancer/profile`
  - POST `/api/v1/freelancer/kyc`
  - GET `/api/v1/freelancer/projects`
  - POST `/api/v1/freelancer/proposals`
- Payments Service
  - POST `/api/v1/payments/escrow/release`

## Security & Compliance
- PII protection; content moderation for media; audit logging for proposal edits


