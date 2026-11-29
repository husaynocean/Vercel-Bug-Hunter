# Hookr: notes before the DM (read 28 Nov 2026)

**Repo:** github.com/Hookr-fun/hookr-contracts (latest commit 22 Nov: match
vault, price log and Chop log lock published).
**Contact:** none in the repo. Check **hookr.fun** for an X account, Discord,
Telegram or email. The GitHub "Report a vulnerability" form is only for real
vulnerabilities, so don't use it to pitch.

## What it is

A shared Uniswap v4 hook (`HookrRoot`) with configurable "Hook Blocks", a token
launcher, revenue tokens, vesting, pay-later and more.
- Live on Robinhood Chain, and `HookrRoot` is also on Monad, Arbitrum One and
  Elysium.
- `HookrRoot` is on the allowlist of Uniswap's routing service for Robinhood
  Chain, so it takes real flow.

## What I read

- README, `SECURITY.md`, and `hookr-1/match-vault/README.md`.
- The sizes of the newest contracts. I didn't run anything.

## What stands out

1. **Unaudited, in their own words:** "No independent audit has been
   completed."
2. **The newest contracts hold money** (published 22 Nov):
   - `HookrMatchVault` (0x1Ea7…f9c0) matches a provider's asset with HOOKR
     from its own balance. It holds both Uniswap v4 position NFTs for 21 days
     by default. Its limits are per wallet, per pool, in total and per day.
   - `HookrLogLock` (0xDa9D…038e3D) holds staked liquidity until an unlock time.
3. **The vault's price check depends on their own price log.** A deposit is
   checked against `HookrPriceLog`, a shared time-weighted price log that
   "anyone records into", with each record clamped to a step. Their README
   says these checks "bound the price of the add against the average, not
   against any outside price". This kind of price path is exactly what a
   Foundry proof-of-concept tests well. **Only raise it as a question; I have
   not found a bug.**
4. **Size:**
   - `HookrMatchVault` 715 + `MatchMath` 23 + `HookrLogLock` 156: about 900
     lines (plus `HookrPriceLog`, whose source I didn't size). That's the
     **$1,000 tier**.
   - The whole repo is tens of thousands of lines across many releases, so
     only offer scoped pieces.

## The DM

> Hey Hookr team, went through hookr-contracts. The byte-for-byte source
> records for every deployment are a nice touch.
>
> Saw the match vault and Chop log lock went live on the 22nd. The vault holds
> HOOKR plus both position NFTs for 21 days, and its deposit check leans on
> HookrPriceLog, which anyone can record into. Your README notes there's no
> independent audit yet.
>
> I do pre-audit reviews where every finding comes with a Foundry test that
> passes on your code today, proving the bug, and fails once the fix is in.
> Anything I can't prove is left out. For the match vault + price log + log
> lock (~900 lines plus the log), it's $1,000, 4 days.
>
> Want a sample report? [offer page link]

**If you can't find a private channel on hookr.fun:** skip Hookr for now and
go to the next lead. Don't pitch in GitHub issues; they're public.

## Outcome (29 Nov): declined

Reply on their Discord: "We're not taking on an outside review right now, so
we'll pass on the offer." They asked for any real issue to be reported
privately via hookr.fun/security, and not in the server. No issue was found,
so there's nothing to report. Closed.

Lesson: don't post pitches that name a possible weak spot in a public channel.
Use DMs or email.
