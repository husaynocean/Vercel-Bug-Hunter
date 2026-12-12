# Web-app review mode

Same engine as the Solidity reviewer, pointed at web application code. Use it for:
- **Pre-audit scans of code you are allowed to read** (a client's repo, or your own).
- **Source-available bug-bounty programs** — review the published source, reproduce
  a finding on a local copy, and report it through the program's own channel.

## What stays the same
- Scope is locked to an explicit file list.
- Each unit (route/handler, server action, middleware, auth flow, security function)
  is reviewed blind against a fixed checklist (`bughunter/web/prompts.py`).
- A finding is only reported after it is **proven**.

## What is different
- **No Slither / solc / Foundry.** Leads come from Semgrep web rules
  (`rules/semgrep/web-checklist.yaml`) plus the model.
- **Proof = a reproduction on a LOCAL copy of the app, or a test in the app's own
  framework** (Jest/Vitest/Playwright/pytest/RSpec...). A finding that cannot be
  reproduced locally is discarded, exactly as in the Solidity pipeline.

## Hard rules (do not cross)
- **Never test a live, production, or third-party system.** All reproduction happens
  against a local instance you stood up from source.
- **No automated scanning of systems you do not own**, even inside a bounty's scope —
  most programs ban it, and this toolchain does not do it.
- For a bounty program: read and follow its scope and rules first; confirm the source
  is in scope and that local security testing is permitted; report only through the
  program's channel; never publish before it is fixed or the program allows it.
