# Aqua0: notes before the DM (read 29 Nov 2026)

**Repos:** github.com/Aqua0-fi (profile README and `aqua0-base-hook`).
**Contact:**
- **X @AquaZero0:** DM this first.
- **Telegram community** (t.me/+eDStwZjBW6gyMjdh): public group. Only ask
  there who to contact; don't pitch.
- docs.aqua0.xyz and aqua0.xyz.

## What it is

Liquidity infrastructure for stablecoin issuers. One deposit backs liquidity
across many pools and chains through per-asset vaults run as one shared pool,
with strategies written as Uniswap v4 hooks.
- **Backers:** a 1inch Aqua Incubator $50K grant, the Uniswap Foundation Hook
  Incubator plus its acceleration programme, and ETHGlobal (Buenos Aires
  finalists, Spotlight NYC).
- **Team:** the CTO is ex-Nethermind and Etherscan, so they know audits well.
  Keep the pitch modest and specific.

## What stands out

1. **Mainnet beta is live with deposits.** The profile README: "mainnet beta
   spans five chains: Base, Avalanche, Arbitrum, Celo, and Monad … private and
   deposit-capped".
2. **The public code is testnet-only and unaudited.**
   - `aqua0-base-hook` (last commit 18 Oct) is the "residency build for Edge
     City × Aqua0" on Base Sepolia.
   - Its README says: "Unaudited. Testnet only. Do not put real funds anywhere
     near this."
   - Size: about 1,290 lines; `SharedLiquidityPool` 665 and `Aqua0BaseHook` 190
     are the core.
3. **The mainnet beta's code doesn't appear to be public**, and I found no
   statement about whether it's been reviewed. So the pitch is a question plus
   an offer under private repo access.
4. `ffi = false`: their tests are safe to run if they share a repo.

## The DM (X, @AquaZero0)

> Hey Aqua0 team, went through aqua0-base-hook. Running the shared pool as a v4
> hook with only the net settled is a neat design.
>
> Noticed the public build is marked unaudited / testnet-only, while the
> mainnet beta is already taking capped deposits on five chains. Has the
> mainnet code had an outside review yet?
>
> If not, I do pre-audit reviews where every finding comes with a Foundry test
> that passes on your code today, proving the bug, and fails once the fix is
> in. Anything I can't prove is left out. Happy to work from a private repo
> invite. For a core like SharedLiquidityPool + the base hook (~900 lines),
> it's $1,000, 4 days. Larger scopes are quoted after a look.
>
> Want a sample report? [offer page link]

**If their DMs are closed:** post one neutral line in their Telegram group:
"Hi! Who's the best person to contact about a security review for the mainnet
beta?" Then wait for a DM. No details in the group.
