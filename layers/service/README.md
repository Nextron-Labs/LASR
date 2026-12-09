<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Service: Which services are exposed?" src="banner-light.svg" width="100%">
</picture>

# Service

> **Which services are exposed?**

[Overview](../../README.md) · Above: [Application](../application/README.md) · Below: [Network](../network/README.md)

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

Listeners, ports and protocols, and the network interfaces they bind to. This layer asks which services accept connections from the chosen starting point, and which of them are needed.

Many services are on because a default enabled them years ago. The Print Spooler on Windows domain controllers is the classic case. It runs by default, and a domain controller rarely needs to print. When PrintNightmare was published in 2021, domain controllers with the spooler already switched off were not exposed through it. That decision could have been made years before anyone found the bug.

## Where it ends

- **Service and Network.** Two systems can reach each other on the network while a particular service is switched off. Reachability belongs in [Network](../network/README.md). Whether something listens belongs here.
- **Service and Application.** Once a service is reachable, the functions it offers belong in [Application](../application/README.md).
- Whether Service stays a layer of its own or merges with Network is an [open question](../../README.md#status-and-open-questions).

## What to map

- Which services listen on each class of system, and on which interfaces?
- Which of them are needed, and by whom?
- Which are on only because of a default?
- Which old protocol versions are still accepted?
- Which management and monitoring ports are open?

## Reduction ideas

### Eliminate

**Disable daemons.** Switch off services the role of a system doesn't need, such as the Print Spooler on domain controllers.

### Restrict

**Limit protocols.** Turn off old protocol versions and options that are no longer needed, such as SMBv1 or NTLMv1.

### Isolate

**Bind to loopback.** Services that are used only locally, such as databases, administration interfaces or metrics endpoints, listen on the loopback interface or on a dedicated management interface instead of all interfaces.

### Choke Points

**SSH bastion.** Allow administrative SSH only through a hardened jump host and block direct SSH from other networks. See [Reducing SSH exposure between patch days](../../examples/ssh-between-patch-days.md).

### Substitute

**Replace legacy service.** A protocol without modern protection can often be replaced by one that has it, for example FTP by SFTP or an HTTPS upload, or Telnet by SSH.

### Limit Time

**Start on demand.** Services needed only for maintenance or debugging are started for the task and stopped afterwards.

## Routes around it

- IPv6 listeners next to filtered IPv4 ones
- Services that bind to all interfaces again after an update
- Containers that publish ports on the host
- Cloud security groups opened for testing
- The same service on an alternative port

## How to verify

- Scan from a defined source network before and after.
- Compare the list of listening sockets on each system class with what that class needs.
- Check the defaults again after updates.

## Related

[Network](../network/README.md), [Application](../application/README.md), [Execution](../execution/README.md).
