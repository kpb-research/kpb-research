# Kukuh Pujo Basuki | Product judgment, engineering evidence

I design AI-assisted systems that turn a person's decision into verifiable work, even when the underlying facts change. My background in trading and entrepreneurship informs how I evaluate value, risk, financing and the cost of a decision.

I define the product logic, challenge assumptions, steer AI coding agents and set the acceptance tests. The result is a portfolio of **ten runnable reviewer repositories, sixteen merged reviewer PRs and six repositories with passing CI evidence**, backed by a larger history of engineering experiments and corrective work.

**Start here:**
- [Outcome OS A](https://github.com/kpb-research/outcome-os-a-reviewer): a delegated correction changes a print run from 148/140 to 133/140, retires the old approval and produces an editable Word handoff after restart.
- [Applicant cash](https://github.com/kpb-research/applicant-cash-reviewer): upfront funds and recurring payments can disagree; explicit missing/zero and stale-response handling, independent browser checks and CI verified.
- [SME cash timing](https://github.com/kpb-research/sme-cash-timing-reviewer): a receipt date correction exposes a Rp1.6m gap despite unchanged closing cash.
- [Reviewer front door](https://github.com/kpb-research/reviewer-front-door): get the first approved editable Word or JSON in two actions instead of three; scoped browser verification.
- [Trading process](https://github.com/kpb-research/trading-process-reviewer): judge risk before payoff, then replay the decision.

The [integrated portfolio reviewer](https://github.com/kpb-research/portfolio-reviewer/pull/2) now connects eight runnable exercises across ten verified public source trees, with four new independent fresh-process checks. The [buying reviewer](https://github.com/kpb-research/buyer-constraints-reviewer/pull/4) now holds conflicting or withdrawn instructions and accepts valid scoped edits; 31 tests and browser CI passed.

[Explore the full public showcase](https://github.com/kpb-research/showcase).

## Selected engineering work

| Portfolio lane | What it investigates |
| --- | --- |
| [Outcome OS](https://github.com/kpb-research/showcase/blob/main/cases/outcome-os.md) | Delegated correction, approval integrity and editable professional artifacts. |
| [Buying decisions](https://github.com/kpb-research/showcase/blob/main/cases/poc-1.md) | Evidence and requirement changes in economic decisions. |
| [Credit preparation](https://github.com/kpb-research/showcase/blob/main/cases/poc-2.md) | Applicant-side cash sufficiency and persistent revisions. |
| [SME financing](https://github.com/kpb-research/showcase/blob/main/cases/poc-3.md) | When money is available versus when commitments fall due. |
| [Trading evidence](https://github.com/kpb-research/showcase/blob/main/cases/poc-5.md) | Information at decision time, risk usage and later outcomes. |
| [Financial reconciliation](https://github.com/kpb-research/showcase/blob/main/cases/quant-tear-sheet.md) | Distinguish confirmed values, discrepancies and unknowns. |
| [Reviewer Web](https://github.com/kpb-research/showcase/blob/main/cases/reviewer-web.md) | The first downloadable artifact must match its selected case. |

## Runnable source reviews

[**Outcome OS A reviewer**](https://github.com/kpb-research/outcome-os-a-reviewer) · Selected original capacity, authority, revision and Word code with marked adapters. Independent CLI replay demonstrates invalid count holds, scoped correction, stale approval and first editable Word after restart. The [browser successor](https://github.com/kpb-research/outcome-os-a-reviewer/pull/2) also repairs silent count truncation, reduces correction from five to four actions and passes scoped browser/Word restart controls. CI remains a separate milestone.

[**Buyer constraints reviewer**](https://github.com/kpb-research/buyer-constraints-reviewer) · Nine original implementation files, a runnable browser adapter, 31 synthetic tests, a fresh independent pair, and desktop/mobile Chromium checks. [Origin and engineering lineage](https://github.com/kpb-research/buyer-constraints-reviewer/blob/main/PROVENANCE.md).

[**Applicant cash reviewer**](https://github.com/kpb-research/applicant-cash-reviewer) · Selected original applicant-side calculation and source-applicability functions, a runnable synthetic fee-and-monthly-obligations exercise. [PR #2](https://github.com/kpb-research/applicant-cash-reviewer/pull/2) separates the two decisions, rejects obsolete responses and invalid input, and passed 18 tests, 11 fresh independent browser checks and sandboxed CI. [Origin and engineering lineage](https://github.com/kpb-research/applicant-cash-reviewer/blob/main/PROVENANCE.md).

[**SME cash timing reviewer**](https://github.com/kpb-research/sme-cash-timing-reviewer) · Original dated cash and exact schedule calculation ranges, a new synthetic order exercise, 12 tests and desktop/mobile Chromium checks. [Origin and engineering lineage](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/main/PROVENANCE.md).

[**Trading process reviewer**](https://github.com/kpb-research/trading-process-reviewer) · Original manual evaluator functions, a staged synthetic decision and payoff exercise, 14 focused tests and deterministic replay. [Source manifest](https://github.com/kpb-research/trading-process-reviewer/blob/main/SOURCE.md).

[**Decision Studio**](https://github.com/kpb-research/decision-studio-reviewer) · Earlier source-derived browser sample with editable expected-value assumptions, paired HTML/JSON revisions, seven Node tests and desktop/mobile checks.

[**Reviewer front door**](https://github.com/kpb-research/reviewer-front-door) · A later four-file public Web A edition demonstrating first-file revision integrity, explicit approval, editable Word and matching JSON. Fresh Chrome touch-emulation walkthrough verified the corrected and revised outputs.

[**Continuation receipt reviewer**](https://github.com/kpb-research/continuation-receipt-reviewer) · Original offline handoff proposal validator, eight tests including a new fresh-process CLI check, and a source-derived Field Lab exhibit with fictional examples.

[**Ledger reconciliation reviewer**](https://github.com/kpb-research/ledger-reconciliation-reviewer) · Edit a fictional transaction and distinguish trading P&L, external cash and unknown or unexplained balance residual. 22 independent tests, three exact original verifier blobs and deterministic rebuild.

[**Integrated portfolio reviewer**](https://github.com/kpb-research/portfolio-reviewer) · A unified local browser and CLI harness for eight public exercises with ten exact source pins, portable evidence and fresh-process replay; includes the current buying and applicant releases and ledger reconciliation.

The four PoC editions and continuation helper run locally with standard-library Python; the Decision Studio uses browser JavaScript and a local static server; Outcome OS uses Node.js 24 with an optional browser interface. Each edition focuses on an inspectable part of the original system; complete applications and native integration are separate engineering and review tracks.

## Engineering footprint

[![Engineering evidence: 26.1B combined displayed profile tokens, 70+ draft PRs, 706 recovered SHAs, 148k snapshot lines and 3,652 measured runs](assets/engineering-footprint.svg)](https://github.com/kpb-research/showcase#engineering-contribution-in-numbers)

- **26.1B combined displayed profile tokens** (overlapping snapshots); a separate conservative reconciliation estimates **21B Work/Codex tokens**. Astra represents 94% of the measured model-attributed sample.
- **70 open draft PRs** in the earlier December 26 evening inventory (71 drafts in the preceding snapshot); sixteen public reviewer PRs have now merged. 706 unique recovered commit SHAs in the December 24 audit.
- **207,175 source-line additions and 54,487 test-line additions** in recovered Git history.
- **148,389 nonblank lines** in selected frozen source, test and documentation snapshots.
- **3,652 measured Work/Codex runs** over a 29-day covered period.

[Detailed measurement scope and limitations](https://github.com/kpb-research/showcase#engineering-contribution-in-numbers). The 26.1B displayed total is not deduplicated; Git history and LOC measure recovered AI-assisted engineering activity and selected snapshots.

## Current milestone

- [Public reviewer editions project](https://github.com/users/kpb-research/projects/1) · [Milestone](https://github.com/kpb-research/showcase/milestone/1)
- [First reproducible implementation task](https://github.com/kpb-research/showcase/issues/1)
- [Reviewer release plan (draft PR)](https://github.com/kpb-research/showcase/pull/2)
- [Receipt-driven agent workflow](https://github.com/kpb-research/showcase/blob/main/WORKFLOW.md)

[Explore the public Showcase →](https://github.com/kpb-research/showcase)

### ChatGPT profiles

[Main profile](https://chatgpt.com/u/kukuh_pujo_basuki) · [Additional profile](https://chatgpt.com/u/kukuhpb) · [Gmail-associated profile](https://chatgpt.com/u/kukuhpujobasuki)

All three profile landing pages are reachable publicly; full profile access requires sign-in.
