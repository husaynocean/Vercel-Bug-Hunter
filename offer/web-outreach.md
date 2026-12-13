# Web app pre-audit scans — outreach kit

Same service as the Solidity pre-audit scans, for web apps. Any stack
(Next.js, Rails, Django, Express, Go...). Best fit: apps that hold user data or
move money and are heading to launch, raising, or just shipped.

Replace everything in [brackets]. One specific line about *their* app gets the
reply — read their stack/site first.

---

## What you're selling (capability blurb — paste anywhere)

A pre-launch security review of your web app's code, finished by hand. I focus
on the bugs that actually cost you: broken access control (users reaching other
users' data or admin actions), authentication and session flaws, injection and
XSS, SSRF, payment/webhook tampering, and secrets exposed to the browser. For
apps on Supabase/Postgres I verify your row-level-security and policies directly,
not just the code. Every finding comes with a concrete reproduction on a local
copy of your app — never against your production — and a fix. No proof, no report.

---

## First DM / email (short)

> Hi [Name], saw [specific: your Product Hunt launch / you're on Supabase /
> you just raised]. I do pre-launch security reviews for web apps.
>
> I look for the expensive bugs — one user reaching another's data, an admin
> action reachable without admin, payment/webhook tampering, secrets leaking to
> the browser — and for Supabase apps I check your row-level-security directly.
> Every finding comes with a reproduction on a local copy of your app (never
> your production) and a fix.
>
> Fixed price from $500, 3–5 days. Want a sample report?

---

## Proposal (when they reply)

**Pre-audit security scan for [Product]**

**What you get**
- A review of the code you name, at a pinned commit. Nothing outside it is touched.
- Every route/handler, server action, auth flow and middleware reviewed against a
  fixed checklist: broken object/function-level authorization (IDOR), auth & session,
  injection & XSS, SSRF, secrets & data exposure, payment/webhook logic, CSRF/CORS,
  file upload, rate limiting.
- **Supabase/Postgres apps:** I verify row-level security and policies against the
  database (read-only), since that is the real control when the browser reads tables
  directly — the single most common critical gap.
- For each finding: severity, root cause, impact, a **reproduction on a local copy of
  your app**, and a fix. Anything I can't reproduce is left out.
- A free re-check after you patch.

**What I will not do**
- No testing against your production or any live system. All reproduction is local.
- No automated scanners pointed at your hosted site.

**Price** (fixed, by code size)

| App size | Price | Delivery |
|---|---|---|
| small (one service, < ~5k lines in scope) | $500 | 3 days |
| medium (~5–15k lines) | $1,000 | 4 days |
| larger / multi-service | from $2,000 | quoted after a look |

**What I need**
- The repo (a private invite is fine) and the commit.
- A way to run it locally (your dev setup / docker-compose) or env var names —
  secrets go through a secure form, never chat.
- Any area you already worry about.

**Terms:** your code and findings stay private; nothing published without your
written permission. 50% upfront, 50% on delivery, USDC/USDT or your preference.

---

## Where to find web clients
- Product Hunt / "launched this week" + handles user data or payments.
- Recently funded pre-seed/seed B2B SaaS (they have money and a launch deadline).
- Accelerator demo-day cohorts (YC, etc.) building on Next.js/Supabase.
- Indie SaaS founders shipping an app that takes payments.

## Your proof
- The oneocean review is your worked example (your own app): confirmed RLS was on
  across every table, found the missing site-wide CSP, the leaked-password setting,
  and the SECURITY DEFINER view/function pattern — described as *method*, not naming
  a client. A public sample finding can be added later from a disclosed OSS bug.
