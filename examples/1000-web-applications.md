# Protecting 1,000 web applications

[Examples](README.md) · Layer: [Application](../layers/application/README.md) · Strategy: [Choke Points](../strategies/choke-points.md)

*Working draft. A thought experiment. The number 1,000 illustrates the scale, not a real case.*

## Situation

A large organization runs about a thousand web applications. Reviewing and hardening each of them would take far longer than the organization can afford. Most of them are used only by staff or known partners and have no reason to accept anonymous requests from the internet.

**Starting point:** anonymous internet user.

## The change

1. For the applications that don't need anonymous access, move DNS and routing to a shared reverse proxy.
2. The proxy authenticates every request before forwarding it and allows only the routes each application needs.
3. A web application firewall at the proxy can filter known attack patterns in addition.
4. The origins accept external requests only through the proxy. Everything else is blocked at the network or on the host.
5. Check old hostnames, direct IP addresses, alternative ports, staging instances and APIs from the outside.

Applications that do need public access keep selected public routes open on purpose.

## What it removes

For the covered applications, anonymous access ends at the proxy. An agent probing from the internet meets one hardened sign-in instead of a thousand application front ends. The proxy gets the highest priority for hardening, updates, monitoring and availability.

## What remains

- The applications still exist, with all their flaws. The change makes them harder to reach, not safer in themselves.
- Authorized users, and attackers holding their sessions, can still use every allowed function.
- If anyone can register an account, an attacker can too. The example assumes these applications require sign-in and offer no open self-registration.

## Routes around it to check

- Origins reachable by IP address, on another port or under an old hostname
- Staging and test instances of the same applications
- APIs used by mobile apps or partners that bypass the proxy
- DNS alone: pointing a hostname at the proxy doesn't stop direct connections to the origin

## How to verify

Count the origins that still answer requests that didn't come through the proxy, before and after. Show the starting count and what is left as two separate numbers. The number of closed routes can't be translated into a percentage of risk reduction.

## Measure card

| Field | Entry |
|---|---|
| Scope | Web applications without a need for anonymous access |
| Starting access | Anonymous internet user |
| Required capability | Staff and partners use the applications |
| Proposed change | Authentication at a shared reverse proxy, origins accept only proxy traffic |
| Layer | Application, with Network for blocking direct origin access |
| Strategy | Choke Points |
| Paths removed | Anonymous requests to covered applications |
| Remaining access and exceptions | Signed-in users and their sessions; applications with public routes |
| Effort | Depends on the existing proxy setup and how applications handle sign-in |
| Time to effect | Per application, as soon as its traffic moves and direct access is blocked |
| Owner | To be named |
| Verification | Origins answering direct requests, before and after |

## Graphic brief

Two panels with the same applications at the same scale. Left, "Direct access": external clients reach several representative origins, grouped as "1,000 web applications". Right, "Authentication before the application": requests pass a shared reverse proxy with authentication, route controls and logging. A separate direct route ends at a visible block before the origins, labelled "Direct origin access blocked". All applications stay visible. Caption: "Example assumes these applications require sign-in and offer no open self-registration." Don't show DNS as a security control or suggest that application flaws have disappeared.
