# Substitute

> **Could something simpler meet the same need?**

[Overview](../README.md) · Previous: [Choke Points](choke-points.md) · Next: [Limit Time](limit-time.md)

*Working draft.*

## What it means

Meet the same need with something that has less surface. Start from what people actually have to do, not from what the current system offers. A supplier who uploads a file and checks its status can use a small portal built for that. A role that works entirely in a browser can use a minimal managed system instead of a general-purpose desktop. A test system can run on synthetic data instead of a production copy.

## Questions for the workshop

- What does this role or process actually need to get done?
- What is the smallest thing that does exactly that?
- What disappears once the replacement is in place?

## What it changes

Substitution can remove whole categories of surface at once: desktop software and its update channels, an internal application's exposure to suppliers, phishable credentials. It often costs more than switching something off, because something new has to be built or bought and people have to move.

## Pitfalls

- **The old thing stays.** A substitute only reduces the attack surface once the old path is gone. Parallel operation tends to become permanent.
- **New surface.** The replacement has its own code, dependencies and operators. Make sure it is smaller in sum.
- **Lost features.** People will miss things they liked. Decide openly which ones they actually need.

## How to verify

The old capability no longer responds from the original starting point, and the replacement offers only what was agreed.

## Across the layers

<!-- lasr:begin across -->
| Layer | Example idea |
|---|---|
| [Knowledge](../layers/knowledge/README.md) | [Share role-specific guides](../layers/knowledge/README.md#substitute) |
| [Data](../layers/data/README.md) | [Use synthetic test data](../layers/data/README.md#substitute) |
| [Management & Control](../layers/management/README.md) | [Replace full console with limited tasks](../layers/management/README.md#substitute) |
| [Trust & Dependencies](../layers/trust/README.md) | [Replace a dependency](../layers/trust/README.md#substitute) |
| [Execution](../layers/execution/README.md) | [Browser-only endpoints](../layers/execution/README.md#substitute) |
| [Operating System](../layers/os/README.md) | [Use minimal OS images](../layers/os/README.md#substitute) |
| [Identity & Session](../layers/identity/README.md) | [Use FIDO2](../layers/identity/README.md#substitute) |
| [Application](../layers/application/README.md) | [Simplify the interface](../layers/application/README.md#substitute) |
| [Network & Service](../layers/network/README.md) | [Replace legacy protocols](../layers/network/README.md#substitute) |
<!-- lasr:end across -->
