<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Operating System: What can running code reach on its host?" src="banner-light.svg" width="100%">
</picture>

# Operating System

> **What can running code reach on its host?**

[Overview](../../README.md) · Above: [Execution](../execution/README.md) · Below: [Identity & Session](../identity/README.md)

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

The operating system and what it brings along: the kernel and the interfaces it offers to processes, drivers, optional features and roles, local privilege boundaries, and the credentials and tokens it holds in memory. This layer asks what code that already runs on a host can reach beneath it, whether it runs as an ordinary user, as a service account or in a container: the kernel, administrator or root rights, other users' processes and the secrets of everyone who signed in.

The step from a foothold to full control of the host is part of most intrusions. Every enabled kernel interface, installed role, loaded driver and SUID binary adds a way to take that step. An operating system ships features for many customers. A web server or a build runner needs few of them.

io_uring shows what a single interface can add. In Google's kCTF vulnerability reward program, 60% of the Linux kernel exploits submitted over one year used io_uring. Google then disabled io_uring on ChromeOS and made it unreachable to Android apps ([Google Security Blog, June 2023](https://security.googleblog.com/2023/06/learnings-from-kctf-vrps-42-linux.html)).

## Where it ends

- **Operating System and Network & Service.** If something can be reached over the network, it belongs in [Network & Service](../network/README.md). If only code that already runs on the host can reach it, it belongs here. Some components are both. The Windows Print Spooler allowed remote code execution and local privilege escalation through PrintNightmare, so switching it off can be listed on both layers.
- **Operating System and Execution.** [Execution](../execution/README.md) asks which code can run at all. This layer asks what that code can reach once it runs. Drivers sit on both: they are code, and they run in the kernel.
- **Operating System and Identity.** Who gets an account and which group memberships it has belongs in [Identity & Session](../identity/README.md). How a host turns those rights into local privileges, and where it keeps credentials in memory, belongs here.
- **Operating System and Management.** Group policy, MDM and configuration management set the operating system's configuration. Who can change that configuration is a question for [Management & Control](../management/README.md).

## What to map

- Which editions, roles and optional features are installed on each class of system?
- Which kernel modules load, and which kernel interfaces are open to unprivileged users, such as user namespaces, eBPF and io_uring?
- Who has administrator or root rights on each system, and through which mechanism: local groups, sudo rules, SUID binaries, services running as SYSTEM or root?
- Which drivers are loaded, and are known vulnerable drivers blocked?
- Where do credentials sit on the host: in LSASS memory, cached logons, SSH agents, browser stores, configuration files?
- Where are LSA Protection, Credential Guard and memory integrity switched off, and why?

## Reduction ideas

### Eliminate

**Remove optional features.** Uninstall roles and features a system's purpose doesn't need, such as PowerShell 2.0 or WSL on ordinary workstations. Block kernel modules for rarely used network protocols and file systems. Remove SUID bits from binaries nobody needs to run with elevated rights.

### Restrict

**Close kernel interfaces.** Interfaces through which unprivileged code talks to the kernel are a large part of the local attack surface. Where workloads don't need them, turn off unprivileged user namespaces, unprivileged eBPF and io_uring, and limit ptrace. Check first which software relies on them: browser sandboxes and rootless containers, for example, use user namespaces. On Windows, LSA Protection keeps processes that are not protected, administrators' processes included, from reading LSASS memory.

### Isolate

**Isolate credential stores.** Credential Guard keeps NTLM hashes and Kerberos ticket-granting tickets of domain accounts in an environment separated by virtualization, so that reading LSASS memory no longer yields them. Workloads that run untrusted code get their own kernel, for example in a micro VM or with gVisor, instead of sharing the host's.

### Choke Points

**One elevation path.** Let every elevation to administrator or root go through one path that checks and records it, such as sudo with defined rules or an endpoint privilege management tool. Then look for the mountain path: SUID binaries, services with writable binaries or paths, scheduled tasks that run writable scripts and leftover memberships in local administrator groups all elevate without it. For kernel code, the equivalent is to load only signed drivers and to block known vulnerable ones. Ransomware operators bring vulnerable signed drivers to switch off endpoint protection.

### Substitute

**Use minimal OS images.** Install servers without a desktop, for example as Windows Server Core. Use container-optimized, immutable systems such as Bottlerocket, Flatcar or Talos for container hosts, and minimal or distroless base images for containers. What isn't in the image can't be enabled, abused or forgotten.

### Limit Time

**Expire local admin rights.** Grant administrator or root rights on a host for a task and remove them automatically afterwards, instead of permanent group memberships. Switch on debugging features, such as kernel debugging or test signing, only for the investigation that needs them.

## Routes around it

- Vulnerable signed drivers that the blocklist doesn't know yet
- Services running as SYSTEM or root whose binaries, paths or configuration files ordinary users can write
- Containers in privileged mode, with host mounts or with access to the container runtime socket
- Credentials outside LSASS: browser stores, SSH agent sockets, configuration files, cached tokens
- Hosts on which a protection was switched off for compatibility with an old driver or plugin
- Local accounts with the same password on many systems

## How to verify

- On each system class, list installed features, loaded kernel modules, SUID binaries and services running as SYSTEM or root, before and after.
- As an unprivileged user, try the interfaces that were closed, for example creating a user namespace.
- Check that LSA Protection, Credential Guard and memory integrity are running, not just configured.
- Run a local privilege escalation enumeration tool as an ordinary user and compare its findings before and after.

## Related

[Execution](../execution/README.md), [Network & Service](../network/README.md), [Identity & Session](../identity/README.md), [Management & Control](../management/README.md).
