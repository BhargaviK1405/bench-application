## Vendor Workflow Specification

### 1) Sign-up (Registration)
- **Inputs**: Legal Entity Name, CIN/LLP-IN, GSTIN, PAN, Registered Address, Operating Address, Contact Person (name, email, phone)
- **Actions**:
  - Create vendor record in DRAFT status
  - Send OTP to email and SMS to phone, or email a secure verification link
- **Success Criteria**: OTP or link-confirmed within 15 minutes
- **Failure Handling**: Throttle attempts, lockout after 5 failed attempts, allow resend after cooldown

### 2) Email & Mobile Verification
- Verify OTP/code. On success, mark `email_verified=true`, `phone_verified=true`
- Proceed to profile-building wizard

### 3) Profile Building
- **Fields**: Company description, industry domains, years in operation, key technologies, logo & brand assets
- **Validations**: Size/type for images (logo ≤ 1 MB, PNG/SVG), text length limits, profanity filter on description

### 4) Subscription Plan Selection
- **Tiers**: Basic, Professional, Enterprise
- **UI**: Feature comparison table; pricing; per-tier user seat limits
- **Payments**: Card / Net-banking / UPI via payment gateway (Stripe/Razorpay)
- **State Change**: On successful payment, create subscription and set `subscription_status=ACTIVE`

### 5) Document Upload & KYC
- **Required**:
  - Certificate of Incorporation
  - GST Registration Certificate
  - PAN Card copy
  - Audited Financials (last 2 years)
  - Signed NDA & Master Service Agreement
- **System Validations**: File type (PDF/JPG/PNG), max size (≤ 10 MB each), expiry checks where applicable, antivirus scan (ClamAV), duplicate detection (hashing)
- **Storage**: Upload to object storage; metadata in DB; originals immutable

### 6) Background Verification (BGV)
- **Automated Checks**:
  - MCA API: CIN and directors match
  - GSTN validation
  - Watch-list screening (e.g., World-Check)
  - Financial health (Dun & Bradstreet)
- **Processing**: Results saved to compliance queue; partial failures flagged

### 7) Compliance Review
- **Manual Review** for flagged items
- **Decisions**: Approve, Request Changes, Reject
- **Notifications**: Email + in-app with reasons and next steps

### 8) Approval & Activation
- On approval:
  - Set `vendor_status=VENDOR_ACTIVE`
  - Add role to JWT: `vendor_verified`
  - Enable access to vendor dashboard

### 9) Sub-account Creation
- Vendor admins can invite staff users
- **Limits**: Based on subscription tier (e.g., 5 / 25 / 100+ seats)

### 10) Bench Resource Management
- Upload employee profiles with: name, photo, skills/tags, experience, technologies, availability dates, resume PDF, certifications
- **Validations**: File format/size, PII masking for public views, resume parsing optional
- **Storage**: Structured data in relational DB; documents/resumes in document store

---

## State Model
- `DRAFT` → `EMAIL_VERIFIED` → `PROFILE_COMPLETE` → `DOCS_SUBMITTED` → `UNDER_REVIEW` → `VENDOR_ACTIVE`
- Terminal: `REJECTED`, `SUSPENDED`

## Roles & Permissions
- `vendor_admin`: manage subscription, users, documents, resources
- `vendor_user`: manage resources, respond to requests
- `vendor_verified` claim present post-approval

## Data Entities (High-level)
- vendors, vendor_users, vendor_subscription, vendor_documents, bgv_checks, vendor_resources, resource_documents

## Service Endpoints (Draft)
- Auth Service
  - POST `/api/v1/auth/register-vendor`
  - POST `/api/v1/auth/verify-otp`
- Vendor Service
  - GET `/api/v1/vendor/me`
  - PUT `/api/v1/vendor/profile`
  - POST `/api/v1/vendor/documents`
  - GET `/api/v1/vendor/bgv-status`
  - POST `/api/v1/vendor/users`
  - POST `/api/v1/vendor/resources`
  - GET `/api/v1/vendor/resources`
- Subscription Service
  - GET `/api/v1/subscriptions/plans`
  - POST `/api/v1/subscriptions/checkout`

## SLAs & Notifications
- OTP delivery < 10s; BGV async within 24-72h; review within 3-5 business days
- Notifications via email + in-app; webhook for significant status changes

## Security & Compliance Notes
- Encrypt documents at rest; signed URLs for access
- Strict RBAC on document reads; audit trails for every view/download
- PII masking for external exposure


