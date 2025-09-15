## Initial Data Model (Relational + Document)

### PostgreSQL (Relational)

Tables (selected):

- `users`
  - id (uuid, pk), email (unique), phone, password_hash, is_active, created_at
- `roles`
  - id, name (`vendor_admin`, `vendor_user`, `vendor_verified`, `company_admin`, `freelancer`, `admin`)
- `user_roles`
  - user_id, role_id
- `vendors`
  - id, legal_name, cin, gstin, pan, registered_address, operating_address, contact_name, contact_email, contact_phone, status, created_at
- `vendor_subscriptions`
  - id, vendor_id, plan (basic|pro|enterprise), status, seats_limit, started_at, expires_at
- `vendor_documents`
  - id, vendor_id, doc_type, object_key, checksum, size_bytes, mime_type, uploaded_by, uploaded_at, av_scan_status
- `bgv_checks`
  - id, vendor_id, check_type (mca|gstn|watchlist|dnb), status, score, raw_ref, created_at, completed_at
- `vendor_users`
  - id, vendor_id, user_id, role (admin|member)
- `vendor_resources`
  - id, vendor_id, name, photo_key, years_experience, availability_from, availability_to, summary, resume_key, created_at
- `resource_skills`
  - resource_id, skill, level
- `companies`
  - id, name, domain, pan_tin, gstin, status, size, locations, contact_name, contact_email, created_at
- `company_documents`
  - id, company_id, doc_type, object_key, checksum, size_bytes, mime_type, uploaded_by, uploaded_at, av_scan_status
- `shortlists`
  - id, company_id, name, created_by, created_at
- `shortlist_items`
  - shortlist_id, resource_id, added_at
- `jobs`
  - id, company_id, title, description, location, min_exp, max_exp, budget_min, budget_max, status, created_at
- `applications`
  - id, job_id, resource_id, status, submitted_at
- `freelancers`
  - id, user_id, status, rating, hourly_rate, availability_calendar_json, created_at
- `freelancer_profiles`
  - freelancer_id, summary, skills_json, education_json, experience_json, portfolio_json, video_key
- `escrows`
  - id, payer_company_id, payee_freelancer_id, amount_cents, currency, status, created_at, released_at

Indexes and FKs as appropriate (not exhaustively listed).

### MongoDB (Documents)
- `documents`
  - Stores raw document metadata and processing results (e.g., parsed resume JSON, OCR output, AV logs)
- `audit_logs`
  - Immutable event trail of reads/writes and admin actions

### Object Storage
- Buckets for: `vendor-docs`, `company-docs`, `resource-resumes`, `media-uploads`

### Notes
- PII encryption at rest; use KMS/Key Vault
- Prefer signed URLs; time-bound access


