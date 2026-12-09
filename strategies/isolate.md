# Isolate

> **What can we separate to contain a compromise?**

[Overview](../README.md) · Previous: [Restrict](restrict.md) · Next: [Choke Points](choke-points.md)

*Working draft.*

## What it means

Separate parts of the environment so that a compromise of one part doesn't reach the others. The picture is a ship's watertight compartments: when one floods, the ship stays afloat. Tenants, network segments, separate administrative identities, isolated build runners and separate wiki spaces are all compartments.

## Questions for the workshop

- If this part is compromised, what else can the attacker reach from it?
- Which of those connections are needed?
- What do all compartments share: credentials, a management plane, backups, a search index?

## What it changes

Isolation doesn't make a compartment smaller. It limits what follows a compromise inside it. That makes it valuable where [elimination](eliminate.md) and [restriction](restrict.md) can't go further, because the capability is needed and so are the people using it.

## Pitfalls

- **Shared credentials** across compartments connect them again.
- **Management planes** often span every segment. One console can bridge what the network separates. See [Management & Control](../layers/management/README.md).
- **Backups, replicas and search indexes** frequently collect data from several compartments in one place.
- **Too much isolation** gets in the way of work and invites workarounds. Keep shared spaces where people need them, on purpose.

## How to verify

From inside one compartment, with its identities and network position, try to reach another. Record what still works and whether it should.

## Across the layers

<!-- lasr:begin across -->
| Layer | Example idea |
|---|---|
| [Knowledge](../layers/knowledge/README.md) | [Separate wiki spaces](../layers/knowledge/README.md#isolate) |
| [Data](../layers/data/README.md) | [Keep backups off file shares](../layers/data/README.md#isolate) |
| [Management & Control](../layers/management/README.md) | [Separate admin networks](../layers/management/README.md#isolate) |
| [Trust & Dependencies](../layers/trust/README.md) | [Isolate builds](../layers/trust/README.md#isolate) |
| [Execution](../layers/execution/README.md) | [Sandbox workloads](../layers/execution/README.md#isolate) |
| [Operating System](../layers/os/README.md) | [Isolate credential stores](../layers/os/README.md#isolate) |
| [Identity & Session](../layers/identity/README.md) | [Separate admin identities](../layers/identity/README.md#isolate) |
| [Application](../layers/application/README.md) | [Split external portal](../layers/application/README.md#isolate) |
| [Network & Service](../layers/network/README.md) | [Segment networks](../layers/network/README.md#isolate) |
<!-- lasr:end across -->
