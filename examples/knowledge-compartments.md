# What a compromised account can learn

[Examples](README.md) · Layer: [Knowledge](../layers/knowledge/README.md) · Strategies: [Isolate](../strategies/isolate.md), [Restrict](../strategies/restrict.md)

*Working draft. A hypothetical example.*

## Situation

A developer's account is compromised, and an agent works with it. The agent inherits the account's access. In the company wiki, that account can read engineering documentation, infrastructure runbooks, customer records and shared procedures. An agent can read all of it, systematically, follow every link and keep what helps with the next step.

**Starting point:** compromised developer account.

## The change

1. The wiki is split into spaces by team and sensitivity.
2. The developer role keeps read access to the relevant engineering documentation and to shared procedures.
3. Infrastructure runbooks and customer records stay in place, but this role can no longer open them.
4. The same permissions apply to search, exports, copies and connected assistants.

The example assumes the developer role doesn't need those other collections for its work. The goal is not to isolate every team completely. Shared operational knowledge stays available on purpose.

## What it removes

The account no longer gives an agent a map of the infrastructure or access to customer records. A compromise of this account floods one compartment, not the whole ship.

## What remains

- Everything the developer role legitimately reads.
- Accounts of other roles still open their own compartments.
- Copies outside the wiki: exports, attachments in tickets, chat messages, file shares.

## Routes around it to check

- Enterprise search and AI assistants that index with broader permissions
- Exports and attachments in tickets and email
- Old copies on file shares and in backups

## How to verify

With a test account for the developer role, count the spaces outside its need that it can read, before and after. Ask a connected assistant for content from one of them. It should return nothing.

## Measure card

| Field | Entry |
|---|---|
| Scope | Company wiki and the systems that index or copy it |
| Starting access | Compromised developer account |
| Required capability | Developers read engineering documentation and shared procedures |
| Proposed change | Spaces by team and sensitivity; role-based read access, including search and assistants |
| Layer | Knowledge, implemented in Identity & Session |
| Strategy | Isolate, Restrict |
| Paths removed | Developer accounts reading infrastructure runbooks and customer records |
| Remaining access and exceptions | Shared procedures; copies outside the wiki |
| Effort | Depends on how the wiki is organized today |
| Time to effect | As soon as permissions are changed and search indexes are rebuilt |
| Owner | To be named |
| Verification | Spaces outside its need readable by a test account for the role |

## Graphic brief

The same developer identity on both sides. Left, broad read access to engineering docs, infrastructure runbooks, customer records and shared procedures. Right, engineering docs and shared procedures stay readable, and the other collections are still present but out of reach for this identity. Use watertight compartments as a subtle visual analogy. Caption: "The agent inherits the account's access." Don't suggest that every team must be completely isolated.
