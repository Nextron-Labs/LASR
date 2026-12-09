<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Management & Control: What systems can I control?" src="banner-light.svg" width="100%">
</picture>

# Management & Control

> **What systems can I control?**

[Overview](../../README.md) · Above: [Data](../data/README.md) · Below: [Trust & Dependencies](../trust/README.md)

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

The reach of administrative change. Hypervisors, mobile device management, group policy, software distribution, remote monitoring and management (RMM), configuration management, backup and security consoles, and cloud control planes all let one person or one automation change many systems at once.

One administrative access to such a system can undo the hardening of every system it manages. That is why Management & Control is proposed as a layer of its own. Whether it stays one is still an [open question](../../README.md#status-and-open-questions).

## Where it ends

- **Management and Identity.** [Identity & Session](../identity/README.md) asks who can sign in. This layer asks what that sign-in can control once it succeeds.
- **Management and Trust.** A supplier's RMM agent or a managed service provider's access belongs to both layers. Sort by primary effect: reach into many systems belongs here, the outside party's influence belongs in [Trust & Dependencies](../trust/README.md).
- **Management and Execution.** Software distribution runs code everywhere. If the concern is who can push that code, it belongs here. If it is what code may run at all, it belongs in [Execution](../execution/README.md).

## What to map

- Which consoles, control planes and automation systems exist, and which are still in use?
- How many systems can each of them change?
- Which people, service accounts, API keys and pipelines hold administrative rights there?
- From which networks and devices are they reachable?
- Who outside the organization can use them, for example suppliers or managed service providers?

## Reduction ideas

### Eliminate

**Remove unused consoles.** Retired management tools, old RMM agents, a second tool that does the same job and unused cloud accounts or subscriptions each add a way to control systems. Remove the tool and its agents and credentials.

### Restrict

**Scope admin roles.** Limit administrative roles to the systems and actions a person needs. Nobody needs global administrator rights for daily work. Prefer scoped API keys over keys that act for the whole account.

### Isolate

**Separate admin networks.** Make management interfaces such as hypervisor consoles, out-of-band controllers and administration portals reachable only from an administrative network or from dedicated privileged access workstations.

### Choke Points

**PAM gateway.** Route administrative sessions through a privileged access management (PAM) gateway that enforces strong authentication and approval and records the session. Block direct access to the consoles. The gateway itself becomes a high-value target, so it gets the highest priority for hardening, updates and monitoring.

### Substitute

**Replace full console with limited tasks.** A helpdesk that resets passwords or restarts a service doesn't need the full management console. Give it a small tool or a runbook automation that does exactly those tasks.

### Limit Time

**Just-in-time admin.** Grant administrative rights for a task and let them expire automatically, instead of keeping them as standing privileges.

## Routes around it

- API keys and automation accounts with standing administrative rights
- Break-glass and local administrator accounts on management servers
- Supplier and managed service provider access
- Management interfaces reachable from user networks
- Backup consoles that can delete or restore anything

## How to verify

- Count standing administrative role assignments before and after.
- From a user network, test whether management interfaces respond.
- List API keys and tokens with account-wide scope.
- Try to reach a console directly without the PAM gateway.

## Related

[Identity & Session](../identity/README.md), [Trust & Dependencies](../trust/README.md), [Choke Points](../../strategies/choke-points.md).
