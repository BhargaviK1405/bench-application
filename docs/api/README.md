## API Inventories (Draft)

Services and key endpoints grouped by domain. All endpoints are versioned under `/api/v1` and protected by OIDC/JWT unless explicitly public.

### Auth Service
- POST `/auth/register-vendor`
- POST `/auth/register-company`
- POST `/auth/register-freelancer`
- POST `/auth/verify-otp`
- POST `/auth/login`
- POST `/auth/refresh`

### Vendor Service
- GET `/vendor/me`
- PUT `/vendor/profile`
- POST `/vendor/documents`
- GET `/vendor/bgv-status`
- POST `/vendor/users`
- POST `/vendor/resources`
- GET `/vendor/resources`

### Company Service
- PUT `/company/profile`
- POST `/company/documents`
- GET `/company/search`
- POST `/company/shortlists`
- GET `/company/shortlists/:id`

### Freelancer Service
- PUT `/freelancer/profile`
- POST `/freelancer/kyc`
- GET `/freelancer/projects`
- POST `/freelancer/proposals`

### Subscription Service
- GET `/subscriptions/plans`
- POST `/subscriptions/checkout`
- GET `/subscriptions/me`

### Payments Service
- POST `/payments/escrow/release`

### Notes
- All responses JSON; use standard error envelope
- OpenAPI/Swagger to be generated per service


