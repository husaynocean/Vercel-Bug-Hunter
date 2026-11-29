# BELL / belldex: notes before the DM (read 28 Nov 2026)

**Repo:** github.com/belldex/bell (latest commit 28 Nov: "the test registry
is deployed on mainnet").
**Contact:** X @BELLdexFi (from the lead research). No email or Discord in
the README; check their app and site for one if X DMs are closed.

## What it is

A session-aware AMM for tokenized stocks on Robinhood Chain (chain 4663). A
Uniswap v4 hook sets fees and flow limits by exchange session.

## What I read

- README (including the live mainnet deployment table and the security model).
- The contract list with sizes, and `specialist/SpecialistRegistry.sol`'s
  money-moving functions.
- I didn't run anything.

## What stands out

1. **Live on mainnet, unaudited, by their own account.**
   - The README lists ten core contracts on Robinhood Chain mainnet:
     BellPoolFactory, BellRouter, BellHookDeployer, BellPolicyOracle,
     BellModeEvaluator, BellPolicyDependencyReader, SafetyController,
     AssetRegistry, CalendarRegistry and SessionRegistry.
   - It also says: "An independent third-party security review has not been
     completed. The contract suite and the 27-scenario loss-of-funds index are
     internal evidence, not a substitute for one."
2. **A new money-holding contract went to mainnet today.**
   - `SpecialistRegistry`: `bond()` pulls BELL and USDG, `fund()` pulls USDG,
     tips are paid out in USDG, `unbond()` returns both tokens, and part of a
     slashed bond is burned.
   - It was committed with 40 tests on 28 Nov and described as "the test
     registry is deployed on mainnet". About 490 lines.
3. **The codebase is large:** about 9,300 non-comment lines across all
   contracts, including the older V2/V3 versions. Too big for one fixed-price
   scan, so pitch a scoped piece:
   - **Entry offer:** SpecialistRegistry, about 490 lines, $500 tier.
   - **Core money path:** BellHook (727), BellRouter (186), BellPoolFactory
     (346) and FlowBudget (119), about 1,380 lines, $1,000 tier.
4. **What I checked and found fine:** I scanned their public repo for leaked
   secrets, since about 40 run logs are committed at the top level. The only
   keys in it are Foundry/Anvil's public default test keys, so there's nothing
   to disclose.

## The DM (X, @BELLdexFi)

> Hey BELL team, went through the belldex/bell repo. The 27-scenario
> loss-of-funds index is a nice touch.
>
> Saw two things: the README says an independent review hasn't been completed
> yet for the contracts live on 4663, and SpecialistRegistry just went to
> mainnet today, holding BELL/USDG bonds and USDG funding.
>
> I do pre-audit reviews where every finding comes with a Foundry test that
> passes on your code today, proving the bug, and fails once the fix is in.
> Anything I can't prove is left out.
>
> Two options:
> - SpecialistRegistry (~490 lines): $500, 3 days
> - The core swap path (BellHook, BellRouter, BellPoolFactory, FlowBudget,
>   ~1,400 lines): $1,000, 4 days
>
> Want a sample report? [offer page link]

**If their DMs are closed:**
- Look on their app or site for a contact link.
- Or reply to one of their posts with a neutral nudge: "Is there a good way to
  reach the team about a contracts question?" No details in public.
