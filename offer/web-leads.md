# Web pre-audit scan — client leads (researched 13 Dec 2026)

**Read before using.** Contacts/stacks/dates below came from search snippets,
NOT from opening the pages (the research network was blocked). Before pitching
any lead, open its site/page and confirm: (1) a current contact channel,
(2) the stack, (3) that they haven't already published an audit/pentest. Never
collect personal emails/phones; use the project's own public channels.

The strongest wedge: most of these run on **Supabase and rely on row-level
security** — the exact control we verified on oneocean. "I check your RLS
directly, not just the code" lands with them.

---

## Message these first (sensitive data + small team + reachable + likely unaudited)

### 1. Quilia — HIPAA client portal for personal-injury law firms
- Supabase + RLS; holds sensitive legal/medical client data. Site: **quilia.com**.
- Source: supabase.com/customers/quilia
- **Opener:** "You're handling HIPAA client data on Supabase — the piece I'd check
  first is whether your row-level-security policies actually keep one firm's (and
  one client's) records fully separated. I review that directly, with a
  reproduction on a local copy of your app and a fix for anything I find. From $500."

### 2. Cofounder (cofounder.co) — AI agents running a company's functions, per customer
- Supabase-for-Platforms, a dedicated DB per customer; **multi-tenant isolation is
  the whole product** = our #1 category.
- Source: supabase.com/customers/cofounder
- **Opener:** "Per-customer isolation is the thing that has to be airtight in your
  model. I pressure-test exactly that — can one customer's agent reach another
  customer's data — and prove each finding on a local copy. From $500."

### 3. Soshi (app.soshi.io) — AI social-media manager
- Supabase (RLS); holds connected social accounts + billing. $500k seed, paid plans live.
- Sources: producthunt.com/products/soshi-v0 ; supabase.com/customers/soshi
- **Opener:** "You store users' connected social accounts and billing on Supabase.
  I'd check that no user can read or act on another's connected accounts, and that
  your RLS holds. Proven on a local copy, from $500."

### 4. Zaldo (app.mizaldo.com) — AI personal-finance app
- Money data; notably offers "share read-only access with family members" — a
  multi-user permission feature, i.e. classic authorization risk. Stack unconfirmed.
- Source: producthunt.com/products/zaldo
- **Opener:** "The 'share read-only with family' feature is exactly where
  money apps get access control wrong — read turning into write, or seeing more than
  shared. I'd test that path and prove anything I find on a local copy. From $500."

### 5. General Home Health — HIPAA home-care charting for nurses
- Supabase (DB/Auth/Realtime); PHI; solo developer. Reach via the Supabase story
  (no independent site found yet — confirm a contact first).
- Source: supabase.com/customers/drew-crew
- **Opener:** "Solo-built HIPAA charting on Supabase — the highest-risk gap there is
  usually an RLS policy that lets one nurse or agency see another's patients. I check
  that directly and prove it on a local copy. From $500."

---

## Also worth it (hold sensitive data / money, fresh, small)

| Lead | What | Why a fit | Where |
|---|---|---|---|
| Kayhan Space / Satcat | Satellite collision-avoidance, multi-tenant gov+commercial data | Supabase RLS, sensitive multi-tenant | supabase.com/customers/kayhanspace · kayhan.space (unverified) |
| Replicoo | Consumer medical-records store | PHI, very early/small | producthunt.com/products/replicoo |
| HealthSafe | Personal health-record aggregator | PHI | producthunt.com/products/healthsafe |
| Hubble | Patient-records API across providers | aggregates PHI + identity | producthunt.com/products/hubble-11 |
| StoreAlert | Shopify alerts app | Appwrite; **stores Shopify OAuth tokens** | apps.shopify.com/storealert |
| SmoothLedger | Invoicing for freelancers | financial data + payments | producthunt.com/products/smoothledger |
| Built For Small Business | Invoicing + payroll (UK) | payroll = financial + employee PII | producthunt.com/products/built-for-small-business |
| BeeAPro | Compliance training platform (IT) | Supabase RLS, per-company data | supabase.com/customers/beeapro |
| Fueld | AI nutrition/health coach | Firebase; health data | apps.apple.com/app/id6471300555 |

## Higher value but more security-aware (auth/payments backends — pitch later)
tiun (tiun.io), ProductFlame, BuildBase, Subotiz — they sell auth/payment infra,
so they hold many apps' data, but may already take security seriously.

## Skip (too mature / likely audited)
GovSignals (FedRAMP), delight.ai (~220 staff), MacroFactor (400k users).

## How to work this list
- Pick 5 a day, open each page, confirm contact + stack + no existing audit.
- Lead with the Supabase/RLS angle for the Supabase ones; lead with the specific
  risky feature (sharing, tokens, payroll) for the others.
- oneocean is your proof: "I just did this on my own Supabase app."
- Full proposal + pricing: offer/web-outreach.md.
