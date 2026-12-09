<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Network & Service: What can I reach, and what answers?" src="banner-light.svg" width="100%">
</picture>

# Network & Service

> **What can I reach, and what answers?**

[Overview](../../README.md) · Above: [Application](../application/README.md) · Bottom layer

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

Communication between systems, between networks and with external destinations, in both directions, and the services that answer: listeners, ports, protocols and the interfaces they bind to. This layer asks what someone can reach from the chosen starting point, what answers there, and what the starting point can reach on the outside. Outbound connections matter as much as inbound ones: they carry data out and commands in.

Many services are on because a default enabled them years ago. The Print Spooler on Windows domain controllers is the classic case. It runs by default, and a domain controller rarely needs to print. When PrintNightmare was published in 2021, domain controllers with the spooler already switched off were not exposed through it. That decision could have been made years before anyone found the bug.

## Where it ends

- **Network & Service and Application.** Once a service answers, the functions it offers, such as routes, features and business processes, belong in [Application](../application/README.md).
- **Network & Service and Operating System.** This layer is about what can be reached over the network. What code that already runs on a host can reach belongs in [Operating System](../os/README.md). Some components are both, such as the Print Spooler.
- **DNS is not a control.** Changing a DNS record changes where people normally go. It doesn't stop anyone from connecting to the old address directly.

## What to map

- Which routes exist between zones, sites, cloud networks and partners?
- Which sources can reach which destinations, and why?
- Which services listen on each class of system, and on which interfaces?
- Which of them are needed and by whom, and which are on only because of a default?
- Which old protocol versions are still accepted?
- Which firewall rules have no owner, no purpose or no end date?
- Which servers, build runners and appliances can open connections to the internet?
- Which public IP addresses and endpoints belong to the organization, including old ones?

## Reduction ideas

### Eliminate

**Disable unused services.** Switch off services the role of a system doesn't need, such as the Print Spooler on domain controllers. Remove unused VPN tunnels, network peerings, NAT rules and public IP addresses as well, instead of leaving them filtered.

### Restrict

**Allow selected sources.** Accept inbound connections only from the sources that need them, such as a partner's address range or an administrative network. Turn off old protocol versions and options that are no longer needed, such as SMBv1 or NTLMv1.

### Isolate

**Segment networks.** Separate zones by function and trust, so that a compromised system reaches its neighbors only where they need to talk. Services used only locally, such as databases, administration interfaces or metrics endpoints, listen on the loopback interface or on a dedicated management interface instead of all interfaces.

### Choke Points

**Egress gateway.** Let outbound traffic leave only through a gateway or proxy that allows known destinations and keeps a record. Servers get no direct route to the internet.

**SSH bastion.** Allow administrative SSH only through a hardened jump host and block direct SSH from other networks. See [Reducing SSH exposure between patch days](../../examples/ssh-between-patch-days.md).

### Substitute

**Replace legacy protocols.** A protocol without modern protection can often be replaced by one that has it, for example FTP by SFTP or an HTTPS upload, or Telnet by SSH. Reach cloud services through private endpoints inside your network instead of their public endpoints.

### Limit Time

**Expire firewall rules.** Temporary rules get an end date and are removed automatically. Rules without an owner are reviewed and removed. Services needed only for maintenance or debugging are started for the task and stopped afterwards.

## Routes around it

- IPv6 paths and listeners next to filtered IPv4
- Services that bind to all interfaces again after an update
- The same service on an alternative port
- Containers that publish ports on the host
- Cloud security groups opened for testing
- DNS resolvers that can be used to tunnel data
- Direct access to cloud provider APIs over the internet
- Systems with a second network interface that bridge zones
- Management networks that connect otherwise separated zones
- VPN clients with split tunneling

## How to verify

- Scan and test reachability from a defined source network before and after.
- Compare the list of listening sockets on each system class with what that class needs.
- Check the defaults again after updates.
- Count firewall rules without an owner or end date.
- From a server, try to reach an arbitrary internet destination.
- Compare the organization's public IP addresses and endpoints with what is needed.

## Related

[Application](../application/README.md), [Operating System](../os/README.md), [Execution](../execution/README.md), [Choke Points](../../strategies/choke-points.md).

Earlier drafts had Service and Network as separate layers. They are merged because both ask what is reachable, and their measures overlapped.
