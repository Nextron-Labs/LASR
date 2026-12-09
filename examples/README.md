# Examples

[Overview](../README.md)

*Working draft. All examples are hypothetical unless marked as taken from the article. Whether a measure helps depends on the system in question.*

## Worked examples

Each of these follows one change from a fixed starting point. It shows what the change removes, what stays reachable and which routes around it need checking.

| Example | Starting point | Layer | Strategy |
|---|---|---|---|
| [Protecting 1,000 web applications](1000-web-applications.md) | Anonymous internet user | Application | Choke Points |
| [Reducing SSH exposure between patch days](ssh-between-patch-days.md) | A network with direct SSH access | Network & Service | Choke Points |
| [What a compromised account can learn](knowledge-compartments.md) | Compromised developer account | Knowledge | Isolate, Restrict |

## Examples from the article

These come from [The Age of Defensive Minimalism](https://cyb3rops.medium.com/the-age-of-defensive-minimalism-b882c2c7144c), summarized.

| Example | Layer | Strategy |
|---|---|---|
| Switch off the Print Spooler on domain controllers that don't print. It could have been off long before PrintNightmare was published. | [Network & Service](../layers/network/README.md), [Operating System](../layers/os/README.md) | [Eliminate](../strategies/eliminate.md) |
| A supplier needs to upload a file and check its status. A small external portal for those two things keeps the internal application for approvals and payments out of reach. | [Application](../layers/application/README.md) | [Isolate](../strategies/isolate.md) |
| For roles that work entirely in a browser, minimal managed systems with FIDO2 sign-in, role-based access and reviewed extensions replace general-purpose desktops. | [Execution](../layers/execution/README.md) | [Substitute](../strategies/substitute.md) |
| A secret deleted from the current version of a file still exists in old commits, logs and archives. Revoke or rotate it. | [Trust & Dependencies](../layers/trust/README.md) | [Eliminate](../strategies/eliminate.md) |
| A service that has no reason to accept anonymous requests goes behind authentication, and its origin is checked from outside for direct access. | [Application](../layers/application/README.md) | [Choke Points](../strategies/choke-points.md) |
