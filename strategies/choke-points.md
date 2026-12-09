# Choke Points

> **Where can we force relevant access through a controlled path?**

[Overview](../README.md) · Previous: [Isolate](isolate.md) · Next: [Substitute](substitute.md)

*Working draft.*

## What it means

A choke point is a mandatory passage for a defined class of access. At that passage, rules can be enforced, access can be limited and events can be recorded. A choke point can already exist, or it can be created on purpose by changing the architecture. A control that is logically one point can be technically redundant.

In 480 BC, the Greeks held the pass at Thermopylae, a narrow strip between the mountains and the sea where only a few could fight at once. It fell when the Persians were shown a mountain path around it. Choke points work the same way: a narrow front can be held, and attackers look for the path around it.

## Why it gives leverage

The leverage comes from routing many previously separate ways in through a few well-maintained points. Instead of hardening a thousand applications or a fleet of servers individually and at once, the organization concentrates its effort on the passage. That passage then gets the highest priority for hardening, fast updates, monitoring and availability.

It also becomes a target. Plan for what happens if the choke point itself is compromised or fails.

Central logging alone is not a choke point. Collecting events in one place doesn't remove any way in.

## Questions for the workshop

- Which class of access should pass through this point: anonymous web requests, administrative SSH, outbound connections, package downloads, sign-ins?
- What goes around it today?
- Can we block the routes around it, not just offer the new path?
- What happens if the choke point fails or is compromised?

## Two examples

- [Protecting 1,000 web applications](../examples/1000-web-applications.md): authentication at a shared reverse proxy before any request reaches an application.
- [Reducing SSH exposure between patch days](../examples/ssh-between-patch-days.md): administrative SSH only through a hardened jump host.

Other candidates are egress gateways, enforced internal package sources, identity providers, secrets brokers and administrative gateways. For each one, write down which access the passage applies to and what goes around it.

## Pitfalls

- **The mountain path.** A direct route to the origin, a forgotten staging host, an alternative port or an old hostname makes the choke point optional. Check every route.
- **Partial coverage.** A shared identity provider is a choke point only for the sign-ins it enforces. Local accounts, API keys and legacy protocols go around it.
- **Control is not passage.** A central policy manager can configure many local controls without every access passing through it. That can still be valuable, but it is not a choke point. Check where enforcement actually happens.
- **DNS is not a control.** Pointing a hostname at a proxy doesn't stop anyone from connecting to the old address.
- **Time to set up varies.** A choke point can take two days in one organization and months in another. Count migration, exceptions and operation, not just the idea.

## How to verify

From the original starting point, try every known route to the protected systems. Only the route through the choke point should work. Count the systems still reachable directly, before and after.

## Across the layers

<!-- lasr:begin across -->
| Layer | Example idea |
|---|---|
| [Knowledge](../layers/knowledge/README.md) | [Enforce access at source](../layers/knowledge/README.md#choke-points) |
| [Data](../layers/data/README.md) | [Query gateway](../layers/data/README.md#choke-points) |
| [Management & Control](../layers/management/README.md) | [PAM gateway](../layers/management/README.md#choke-points) |
| [Trust & Dependencies](../layers/trust/README.md) | [Package proxy](../layers/trust/README.md#choke-points) |
| [Execution](../layers/execution/README.md) | [Enforce code admission](../layers/execution/README.md#choke-points) |
| [Operating System](../layers/os/README.md) | [One elevation path](../layers/os/README.md#choke-points) |
| [Identity & Session](../layers/identity/README.md) | [Require a shared IdP](../layers/identity/README.md#choke-points) |
| [Application](../layers/application/README.md) | [Auth proxy](../layers/application/README.md#choke-points) |
| [Network & Service](../layers/network/README.md) | [Egress gateway](../layers/network/README.md#choke-points) |
<!-- lasr:end across -->
