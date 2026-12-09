# Eliminate

> **What can we remove entirely?**

[Overview](../README.md) · Next: [Restrict](restrict.md)

*Working draft.*

## What it means

Remove a capability completely: a service, a feature, an account, a data set, an integration, a route. What is gone can't be found, exploited, patched late or forgotten. It also stops costing anything to defend.

Defensive minimalism starts here. Every feature, permission, dependency and connection costs defensive effort for as long as it exists. Defaults that were accepted years ago deserve the same question as new requests.

> Whoever proposes enabling a feature should be able to explain why it's worth defending for the lifetime of the service.
>
> — [The Age of Defensive Minimalism](https://cyb3rops.medium.com/the-age-of-defensive-minimalism-b882c2c7144c)

## Questions for the workshop

- Who uses this, and when did they last use it?
- What would break if it were gone tomorrow?
- If we built this system again today, would we include it?

## What it changes

Elimination removes the path for everyone, legitimate users included. Establish the actual need first. When nobody needs the capability, elimination is often the cheapest measure on the whole map, because nothing has to be operated afterwards.

## Pitfalls

- **Deleting is not revoking.** A secret removed from a file stays valid in commits, logs, backups and archives. Revoke or rotate it.
- **Copies survive.** Backups, replicas, exports and web archives keep what was deleted at the source.
- **Things come back.** Updates restore defaults, and someone re-enables a feature for a test. Check again after changes.
- **Hidden is not gone.** Removing a DNS record or a link leaves the system running and reachable.

## How to verify

From the original starting point, the capability no longer responds: the port is closed, the route returns nothing, the account or key is rejected, the data set is not found.

## Across the layers

<!-- lasr:begin across -->
| Layer | Example idea |
|---|---|
| [Knowledge](../layers/knowledge/README.md) | [Remove obsolete copies](../layers/knowledge/README.md#eliminate) |
| [Data](../layers/data/README.md) | [Delete unused data](../layers/data/README.md#eliminate) |
| [Management & Control](../layers/management/README.md) | [Remove unused consoles](../layers/management/README.md#eliminate) |
| [Trust & Dependencies](../layers/trust/README.md) | [Drop integrations](../layers/trust/README.md#eliminate) |
| [Execution](../layers/execution/README.md) | [Remove interpreters](../layers/execution/README.md#eliminate) |
| [Operating System](../layers/os/README.md) | [Remove optional features](../layers/os/README.md#eliminate) |
| [Identity & Session](../layers/identity/README.md) | [Remove stale accounts](../layers/identity/README.md#eliminate) |
| [Application](../layers/application/README.md) | [Remove features](../layers/application/README.md#eliminate) |
| [Network & Service](../layers/network/README.md) | [Disable unused services](../layers/network/README.md#eliminate) |
<!-- lasr:end across -->
