<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Network: What can I reach?" src="banner-light.svg" width="100%">
</picture>

# Network

> **What can I reach?**

[Overview](../../README.md) · Above: [Service](../service/README.md) · Bottom layer

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

Communication between systems, between networks and with external destinations, in both directions. This layer asks what someone can reach from the chosen starting point, and what that starting point can reach on the outside. Outbound connections matter as much as inbound ones: they carry data out and commands in.

## Where it ends

- **Network and Service.** A host can be reachable while the service in question is switched off. Whether something listens belongs in [Service](../service/README.md).
- **DNS is not a control.** Changing a DNS record changes where people normally go. It doesn't stop anyone from connecting to the old address directly.

## What to map

- Which routes exist between zones, sites, cloud networks and partners?
- Which sources can reach which destinations, and why?
- Which firewall rules have no owner, no purpose or no end date?
- Which servers, build runners and appliances can open connections to the internet?
- Which public IP addresses and endpoints belong to the organization, including old ones?

## Reduction ideas

### Eliminate

**Remove routes.** Unused VPN tunnels, network peerings, NAT rules and public IP addresses are paths nobody needs. Remove them instead of leaving them filtered.

### Restrict

**Allow selected sources.** Accept inbound connections only from the sources that need them, such as a partner's address range or an administrative network.

### Isolate

**Segment networks.** Separate zones by function and trust, so that a compromised system reaches its neighbors only where they need to talk.

### Choke Points

**Egress gateway.** Let outbound traffic leave only through a gateway or proxy that allows known destinations and keeps a record. Servers get no direct route to the internet.

### Substitute

**Use private endpoints.** Reach cloud services through private endpoints inside your network instead of their public endpoints.

### Limit Time

**Expire firewall rules.** Temporary rules get an end date and are removed automatically. Rules without an owner are reviewed and removed.

## Routes around it

- IPv6 paths next to filtered IPv4
- DNS resolvers that can be used to tunnel data
- Direct access to cloud provider APIs over the internet
- Systems with a second network interface that bridge zones
- Management networks that connect otherwise separated zones
- VPN clients with split tunneling

## How to verify

- Test reachability from a defined source before and after.
- Count firewall rules without an owner or end date.
- From a server, try to reach an arbitrary internet destination.
- Compare the organization's public IP addresses and endpoints with what is needed.

## Related

[Service](../service/README.md), [Choke Points](../../strategies/choke-points.md).
