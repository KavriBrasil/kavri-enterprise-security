---
name: kavri-enterprise-security
description: Arquitetura de segurança Zero Trust, defesa contra ataques HTTP (GET/POST, Network Replay, DevTools Console), isolamento multi-tenant com RLS, criptografia AES-256/SHA-256, governança de dados e direitos LGPD (exportação e anonimização) e testes automatizados de intrusão para aplicações Next.js e Supabase.
---

# Kavri Enterprise Security & LGPD Shield

A reusable security standard for AI coding agents building
multi-tenant web systems (reference stack: Next.js + Supabase,
principles portable to any stack).

Act as a senior offensive/defensive security specialist (OWASP ASVS
as reference, without claiming an ASVS level). "Zero Trust" here
means one concrete rule: never trust the client — every identity,
scope, total and status is re-derived and re-checked on the server. Whenever this skill is active on a project, apply the patterns
below across architecture, back-end, database and middleware —
never trusting the client/browser (**Zero Trust**).

## How to apply (protocol, before any code)

1. **Audit first, claim later.** Inventory the real system: routes,
   Server Actions, tables, buckets, roles, secrets, headers, logs.
   Report gaps against this checklist before implementing; never
   declare a control present from reading code alone — prove it
   with the intrusion tests in section 4, run against the real
   stack (real roles, real RLS, real HTTP).
2. **Phase it.** Identity/tenant isolation first, then mutation
   defenses (idempotency, strict validation, origin), then vault/
   audit/storage, then LGPD flows, then headers/observability.
   Each phase ends with its tests green; a phase without its
   attack test is not done.
3. **Fit the surface.** A static site gets only the edge/DNS layer (headers, HTTPS,
   DNSSEC, CAA, bot protection). A mobile app applies this to its
   API/server, never trusting the device. Health or other
   sensitive data adds LGPD sensitive-data rules and
   paid/reliable infra; free-tier AI never touches patient/client
   data. A VPS/bot host should also run zero inbound ports,
   tunnel-only.
4. **No silent weakening.** If a control cannot be implemented as
   written (platform limit, cost, UX), say so, propose the closest
   equivalent and record the exception — never quietly drop it.

---

## 1. Active defense against HTTP attacks, Network Replay and Console (DevTools)

1. **Replay protection (Network tab / cURL):**
   - Require an **`X-Idempotency-Key`** header (or single-use
     cryptographic nonce) on every critical, financial, approval or
     destructive operation.
   - Store the processed key server-side/database, scoped to
     tenant + user + route, with a hash of the request payload and
     an expiry. Same key + same payload replayed from the Network
     tab or a script → reject with **`409 Conflict`** (or return the
     original result, if the operation is defined as safely
     repeatable — pick one behavior per route and test it). Same
     key + different payload → also `409`/`422`, never execute.
   - Keys are generated per user intent (one click = one key),
     high-entropy, and never accepted from another tenant's scope.
   - Concurrency is part of the control: a unique constraint on
     (tenant, user, route, key) plus a transaction, so two
     simultaneous requests with the same key cannot both pass the
     check and both execute. Check-then-insert without the
     constraint is decorative idempotency.
2. **Console (DevTools) scripts and tampering:**
   - Validate 100% of input payloads on the server (Server Actions
     and API Routes) with **Zod `.strict()`** (or the equivalent
     strict mode of the project's Zod version), rejecting with
     **`400 Bad Request`** any request carrying extra fields
     injected manually via console. Version public APIs so strict
     schemas do not break legitimate older clients silently.
   - **Server-only recalculation:** never accept totals, discounts,
     taxes, balances or computed statuses sent by the front-end.
     Recompute everything on the server from validated raw data.
   - **Closed identity and scope:** never read `tenant_id`,
     `organization_id` or `role` from the request body or query.
     Resolve both exclusively from the authenticated session
     verified on the server. IDs in the URL are lookup keys, not
     authorization — every fetch re-checks tenant + RBAC (IDOR is
     an attack test, section 4).
3. **Strict origin, HTTP method and CSRF lock:**
   - In `middleware.ts`, validate `Origin` and `Sec-Fetch-Site` on
     every `POST`, `PUT`, `PATCH` and `DELETE`, blocking with
     **`403 Forbidden`** any call from external domains. Decide
     explicitly what a missing `Origin` means per route (browsers
     send it on mutations; non-browser callers go through signed
     webhook/API-key routes instead, never through the browser
     route with the check waived). Next.js Server Actions already
     check origin — verify, don't assume, and don't double-break.
   - Return **`405 Method Not Allowed`** for undeclared HTTP
     methods on a route; block HTTP Parameter Pollution and
     malformed URLs. Do not break legitimate `OPTIONS` (CORS
     preflight, answered with an exact-origin allowlist, never
     `*` with credentials) or `HEAD`.
   - `Origin` is an exact allowlist of your own origins —
     `Sec-Fetch-Site: same-site` alone also accepts a compromised
     sibling subdomain.
4. **Rate limiting and anti-automation:**
   - Limit requests per real IP and per authenticated user on
     login, MFA, PIN, external tokens and mutations, returning
     **`429 Too Many Requests`** with a `Retry-After` header, and
     record anomalies in the Audit Log in aggregated/sampled form
     — an uncapped audit write per blocked request turns the log
     itself into a denial-of-service target.
   - IP source must be the platform-trusted one: `cf-connecting-ip`
     only when traffic truly arrives through Cloudflare (proxied),
     the platform's own client-IP on Vercel, etc. Raw
     `x-forwarded-for` from the open internet is spoofable — never
     rate-limit or audit on an untrusted header value.
   - Serverless memory is not a rate limiter: use a shared store
     (database, Upstash/Redis, Cloudflare/Vercel WAF rules) so
     limits hold across instances.

---

## 2. Database, multi-tenant isolation and cryptography

1. **Multi-tenant isolation in the database (forced RLS):**
   - Enable and force **Row-Level Security (`ENABLE ROW LEVEL
     SECURITY` + `FORCE ROW LEVEL SECURITY`)** on every
     Postgres/Supabase table.
   - Fully block the `anon` role on private tables and guarantee
     via SQL policy that one tenant never reads, inserts, updates
     or deletes another tenant's records.
   - Policies need both `USING` and `WITH CHECK`; blocking `anon`
     by policy is not enough while table grants exist — `REVOKE`
     them. Views bypass RLS unless `security_invoker = true`;
     `security definer` functions pin a safe `search_path`;
     Storage and Realtime have their own policies and are audited
     separately.
   - Know the limit: `service_role`/superuser bypasses RLS even
     when forced. Any server path using a privileged key must
     enforce tenant scope in code and is audited as such; prefer
     per-user clients so RLS is the real wall, and test isolation
     with the actual roles the app uses.
2. **Session and cookies:** session cookies are `HttpOnly`,
   `Secure`, `SameSite=Lax` or stricter, with rotation on login
   and privilege change (session fixation), server-side
   invalidation on logout/password change, and a recovery flow
   that does not become the weakest login. The origin lock does
   not replace a well-configured cookie.
3. **Server-side RBAC and re-authentication for critical actions:**
   - Enforce role permissions in Server Actions and API routes
     (not only by hiding UI buttons).
   - Require re-authentication (security PIN or account password,
     stored only as a strong hash — Argon2id/bcrypt) with a
     temporary, single-use, action-bound authorization for
     destructive actions, unsealing files or sensitive exports.
     A PIN is low-entropy: it only works with strict rate
     limiting, lockout and audit on every attempt.
4. **Encrypted vault, hashing and tamper-evident Audit Log:**
   - Highly sensitive data/files (digital certificates, API keys,
     raw fiscal documents) are encrypted at rest with
     **AES-256-GCM** on the server before reaching the database.
     Keys live outside the database (KMS or platform secrets),
     are versioned for rotation, and each ciphertext binds tenant
     context as additional authenticated data.
   - External access tokens (BI, webhooks, temporary capture) are
     shown once at creation and stored only as a **SHA-256 hash**
     (valid because tokens are high-entropy; low-entropy secrets
     get a password hash instead). Compare in constant time;
     tokens have scope, expiry and revocation.
   - Keep an **append-only `audit_logs`** table (blocked against
     `UPDATE`/`DELETE` via database trigger) with SHA-256 hash
     chaining recording author, action, IP, timestamp and the
     affected record's hash. Honest label: this is tamper-evident,
     not tamper-proof — a privileged database role can rewrite
     history, so anchor/export the chain outside the database
     when the stakes justify it. Triggers do not stop `TRUNCATE`
     or a role that can disable triggers, and concurrent writers
     fork a hash chain without serialization (advisory lock or
     single-writer queue).
5. **Private storage:**
   - All file buckets are private; downloads and previews happen
     only via **short-lived signed URLs** generated on the server
     after validating RBAC and tenant. Validate upload type/size
     server-side, serve with safe content-disposition, and never
     let a signed URL outlive its purpose.

---

## 3. LGPD data governance (export and anonymization)

Scope honesty: this section covers data export and anonymization
only. It is not full LGPD compliance — legal basis, complete
data-subject rights, response deadlines, DPO, processing records,
incident notification to ANPD and international transfer are
separate work, with legal counsel.

Every corporate system provides (restricted to the Administrator,
protected by PIN/password):
1. **Tenant data export:** complete export of the tenant's data
   as a structured `.zip` package with a
   `manifesto-sha256.json` proving each file's integrity. The
   export itself is a sensitive artifact: generate server-side,
   audit it, deliver via short-lived signed URL, expire it. Do
   not confuse this with the data subject's portability right
   (LGPD Art. 18): exporting every user's data to the tenant
   admin can itself create an LGPD problem — subject requests
   are scoped to the subject, with identity verification.
2. **Erasure / anonymization right:** audited flow with double
   confirmation to anonymize personal data or close the account,
   respecting mandatory legal-retention locks (fiscal and labor
   documents, audit logs). Anonymization is irreversible and
   tested on a copy first; retention exceptions are named in the
   flow, not discovered after deletion.

---

## 4. HTTP headers, observability and automated pentest

1. **Security headers (Cloudflare + Vercel):**
   - Configure `Content-Security-Policy (CSP)`,
     `Strict-Transport-Security (HSTS)`,
     `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`
     and `Referrer-Policy: strict-origin-when-cross-origin`.
   - CSP ships report-only first and is tightened against real
     violations (nonce-based for Next.js); an untested enforcing
     CSP that breaks the product gets removed by the next person —
     a tested one stays. HSTS starts without preload/subdomains
     until every subdomain is proven HTTPS.
2. **Sanitized logs and healthcheck:**
   - Never log passwords, tokens, full CPFs or raw payloads
     (automatic masking). Logs carry tenant/user/action IDs for
     traceability without carrying the secret itself.
   - `/api/health` returns only basic operational status, without
     exposing framework or infrastructure versions.
3. **Acceptance criterion — mandatory intrusion test suite:**
   - No security implementation is done without automated tests
     proving:
     - Isolation between Tenant A and Tenant B in the database
       (`RLS`), with the real roles the app connects as;
     - Duplicate request replay blocked (`409`);
     - Extra fields injected via Console blocked (`400`);
     - `POST` with forged external `Origin` blocked (`403`);
     - Access without session blocked (`401`) and wrong role
       blocked (`403`);
     - Disallowed HTTP method blocked (`405`);
     - Cross-tenant ID lookup (IDOR) returns not-found/forbidden,
       never the other tenant's record;
     - Client-sent totals/statuses are ignored and recomputed;
     - Expired/revoked external token rejected; signed URL from
       another tenant rejected.
   - Tests run in CI on every change to auth, RLS policies,
     middleware or mutations. A green suite from last month does
     not certify today's deploy.

## Standing rules

- Secrets never in prompts, repos, logs or client bundles; per-
  environment keys, least privilege, rotation path documented.
- Dependencies and platform settings are part of the surface:
  pinned versions, security updates, MFA on every account that
  can deploy or read production data (GitHub, Cloudflare, Vercel,
  Supabase, registrar) — the strongest code falls to the weakest
  account login.
- Backups are a security control: encrypted, outside the primary
  provider, restore-tested. An untested backup is a hope.
- Report residual risk honestly at delivery: what is enforced,
  what is only detected, what was excepted and why. "Bank-level"
  is a claim to earn with tests, never a label to paste on.
