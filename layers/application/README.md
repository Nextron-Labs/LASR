<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Application: What functions can I use?" src="banner-light.svg" width="100%">
</picture>

# Application

> **What functions can I use?**

[Overview](../../README.md) · Above: [Identity & Session](../identity/README.md) · Below: [Network & Service](../network/README.md)

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

The functions a reachable service offers: URLs, HTTP methods, APIs and their old versions, plugins, features and the business processes behind them. This layer asks which of these functions someone can use from the chosen starting point.

Custom applications, old APIs and internal tools used to be safe in practice, because examining them didn't pay. An agent doesn't need its findings to be reusable elsewhere. Every function that is reachable now gets a look.

## Where it ends

- **Application and Network & Service.** The same web service can stay reachable while individual URLs are blocked by role or source address. Whether the service listens at all, and who can reach it, is a question for [Network & Service](../network/README.md).
- **Filtering is not removal.** A web application firewall can filter known attack patterns. The function behind it is still there and still reachable for requests that don't match a pattern.
- **Application and Identity.** Authentication in front of an application is implemented in [Identity & Session](../identity/README.md). Its effect, fewer functions reachable without signing in, belongs here.

## What to map

- Which routes, API endpoints and versions exist, and which audience uses each one: anonymous visitors, customers, staff, suppliers, administrators?
- Which administrative functions are reachable, and from where?
- Which plugins and optional features are enabled?
- Can anyone register an account? Applications behind sign-in are often hardened less than public ones, and attackers can sign up too.
- Which hostnames, ports and old versions lead to the same application?

## Reduction ideas

### Eliminate

**Remove features.** Unused features, plugins, old API versions, debug endpoints and sample applications are functions nobody has to defend once they are gone.

### Restrict

**Allow selected routes.** Expose to each audience only the routes it needs, for example administrative paths only from an administrative network or role, and deny everything else by default at the reverse proxy.

### Isolate

**Split external portal.** A supplier that needs to upload files and check their status doesn't need an account on the internal application used for approvals and payments. A small external portal that does those two things keeps the internal application out of reach.

### Choke Points

**Auth proxy.** Put authentication in front of applications that have no reason to accept anonymous requests. A shared reverse proxy authenticates before forwarding and limits the allowed routes, and the origins accept requests only through it. This works only if direct access to the origins is closed and nobody can simply register. See [Protecting 1,000 web applications](../../examples/1000-web-applications.md).

### Substitute

**Simplify the interface.** A narrow interface built for one task can replace a generic one, such as a full administration UI or an API that exposes everything.

### Limit Time

**Enable on demand.** Functions needed only occasionally, such as bulk imports or maintenance endpoints, are switched on for a window and off again afterwards.

## Routes around it

- Direct access to origin servers by IP address, alternative port or old hostname
- Staging and test instances of the same application
- APIs used by mobile apps or partners that bypass the web front end
- Open self-registration
- The same function offered by another application

## How to verify

- From outside, list the routes that respond before and after.
- Request the origin directly, bypassing the proxy.
- Confirm that anonymous requests are rejected before they reach the application.
- Try to register a new account where none should be possible.

## Related

[Identity & Session](../identity/README.md), [Network & Service](../network/README.md), [Choke Points](../../strategies/choke-points.md).
