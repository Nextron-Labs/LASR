# Restrict

> **Who needs which part of this capability?**

[Overview](../README.md) · Previous: [Eliminate](eliminate.md) · Next: [Isolate](isolate.md)

*Working draft.*

## What it means

Keep the capability, but give each role, system or source only the part it needs. Restriction applies least privilege across all layers: which routes an audience can call, which permissions a role holds, which sources reach a service, which protocols it accepts, which records a user can export.

## Questions for the workshop

- Who uses this capability, and which part of it do they need?
- From where do they need it?
- Which part does nobody need, and could therefore be [eliminated](eliminate.md)?

## What it changes

The capability stays, but fewer starting points can reach it, and those that can reach less of it. An attacker who takes over a restricted identity or system inherits only the restricted access.

## Pitfalls

- **Filtering is not restricting.** A web application firewall that blocks known attack patterns leaves the function itself available to everyone.
- **Permission creep.** Roles collect rights over time. Without regular review, restriction erodes.
- **Exceptions.** One broad exception for a project or a supplier can undo the rule for everyone.
- **Source addresses alone** are a weak restriction when many people share them, for example behind a corporate proxy or VPN.

## How to verify

Test from a role or source that should not have access. It should fail. Compare the list of permissions, routes or sources before and after.

## Across the layers

<!-- lasr:begin across -->
| Layer | Example idea |
|---|---|
| [Knowledge](../layers/knowledge/README.md) | [Need-to-know access](../layers/knowledge/README.md#restrict) |
| [Data](../layers/data/README.md) | [Limit bulk exports](../layers/data/README.md#restrict) |
| [Management & Control](../layers/management/README.md) | [Scope admin roles](../layers/management/README.md#restrict) |
| [Trust & Dependencies](../layers/trust/README.md) | [Narrow token scopes](../layers/trust/README.md#restrict) |
| [Execution](../layers/execution/README.md) | [Allow approved apps](../layers/execution/README.md#restrict) |
| [Operating System](../layers/os/README.md) | [Close kernel interfaces](../layers/os/README.md#restrict) |
| [Identity & Session](../layers/identity/README.md) | [Scope permissions](../layers/identity/README.md#restrict) |
| [Application](../layers/application/README.md) | [Allow selected routes](../layers/application/README.md#restrict) |
| [Network & Service](../layers/network/README.md) | [Allow selected sources](../layers/network/README.md#restrict) |
<!-- lasr:end across -->
