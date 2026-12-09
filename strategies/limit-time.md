# Limit Time

> **When does this actually need to be available?**

[Overview](../README.md) · Previous: [Substitute](substitute.md)

*Working draft.*

## What it means

Time is a way to reduce attack surface in its own right. A maintenance access needed once a month may only have to be open for two hours. The same applies to test environments, supplier access, shares, privileges, sessions, credentials, firewall rules and retained data. What isn't available can't be used, even if it still exists.

## Questions for the workshop

- When is this needed, and for how long?
- Who opens it, and what closes it again?
- What happens to sessions and credentials issued while it was open?

## What it changes

Limiting time shrinks the window in which an attacker can find and use a capability. Short-lived credentials and sessions also limit how long stolen ones work. After a partial clean-up, an attacker who still holds a long-lived key or an active session can come back with the environment already mapped. Short lifetimes make that harder.

## Pitfalls

- **Expiry that depends on someone remembering** doesn't happen. Enforce it automatically.
- **Temporary becomes permanent.** Renewals that run without review turn a time limit into a formality.
- **Leftovers outlive the window.** Tokens, sessions and scheduled tasks created while access was open can stay valid after it closes.

## How to verify

After the window has closed, try again from the original starting point. List the access, rules and data without an end date, before and after.

## Across the layers

<!-- lasr:begin across -->
| Layer | Example idea |
|---|---|
| [Knowledge](../layers/knowledge/README.md) | [Expire guest access](../layers/knowledge/README.md#limit-time) |
| [Data](../layers/data/README.md) | [Shorten retention](../layers/data/README.md#limit-time) |
| [Management & Control](../layers/management/README.md) | [Just-in-time admin](../layers/management/README.md#limit-time) |
| [Trust & Dependencies](../layers/trust/README.md) | [Short-lived credentials](../layers/trust/README.md#limit-time) |
| [Execution](../layers/execution/README.md) | [Expire exceptions](../layers/execution/README.md#limit-time) |
| [Operating System](../layers/os/README.md) | [Expire local admin rights](../layers/os/README.md#limit-time) |
| [Identity & Session](../layers/identity/README.md) | [Shorten sessions](../layers/identity/README.md#limit-time) |
| [Application](../layers/application/README.md) | [Enable on demand](../layers/application/README.md#limit-time) |
| [Network & Service](../layers/network/README.md) | [Expire firewall rules](../layers/network/README.md#limit-time) |
<!-- lasr:end across -->
