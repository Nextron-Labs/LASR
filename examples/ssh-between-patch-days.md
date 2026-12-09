# Reducing SSH exposure between patch days

[Examples](README.md) · Layer: [Service](../layers/service/README.md) · Strategy: [Choke Points](../strategies/choke-points.md)

*Working draft. A hypothetical example.*

## Situation

Many Linux systems are reachable by SSH directly from one network. The organization patches them once a month. A vulnerability published the day after patch day stays exposed on every one of them for weeks.

**Starting point:** a system in the network that has direct SSH access today.

## The change

1. Administrative SSH to the fleet goes only through a jump host.
2. Network or host rules block direct SSH from the original network.
3. The jump host runs only what it needs, is monitored closely and gets available security updates with the highest priority.
4. The fleet keeps its monthly patch cycle.
5. Other source networks, automation access and exceptions are checked separately.

## What it removes

Direct SSH from that network to the fleet. The organization can change who reaches SSH before the next patch day, independently of the patch schedule.

## What remains

- The targets still run SSH, and their patches still arrive monthly.
- Anyone who controls the jump host reaches the fleet.
- Automation and other networks may still have direct access until they are moved as well.
- Which sessions and actions are recorded depends on how the jump host is set up.

## Routes around it to check

- Other networks with SSH access to the fleet, including VPN ranges
- Configuration management and backup systems that connect directly
- SSH on alternative ports or on IPv6
- Emergency access that bypasses the jump host

## How to verify

From the defined network, count the SSH services that answer directly, before and after.

## Measure card

| Field | Entry |
|---|---|
| Scope | Linux fleet administered over SSH |
| Starting access | A system in the network with direct SSH access today |
| Required capability | Administrators and automation manage the fleet |
| Proposed change | SSH only through a hardened jump host; direct SSH from that network blocked |
| Layer | Service, with Network for the blocking rules |
| Strategy | Choke Points |
| Paths removed | Direct SSH from that network to the fleet |
| Remaining access and exceptions | The jump host; automation and other networks until moved |
| Effort | Depends on existing jump hosts and how automation connects |
| Time to effect | As soon as the blocking rules are active |
| Owner | To be named |
| Verification | SSH services reachable directly from the defined network |

## Graphic brief

Left, an administrative network with direct SSH paths to a fleet of Linux hosts. Right, the same network reaches the fleet only through a hardened jump host, and direct SSH from that network is marked as blocked. Label the jump host "Priority patching and monitoring" and the fleet "Monthly patch cycle in this example". Keep the same number of hosts on both sides. Show the change in reachability independently of the patch schedule.
