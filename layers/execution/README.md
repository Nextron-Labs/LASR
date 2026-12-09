<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Execution: What code can run?" src="banner-light.svg" width="100%">
</picture>

# Execution

> **What code can run?**

[Overview](../../README.md) · Above: [Trust & Dependencies](../trust/README.md) · Below: [Operating System](../os/README.md)

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

Programs, interpreters, scripts, macros, browser extensions and the environments they run in: workstations, servers, containers, serverless functions and browsers. This layer asks what code someone could run once they have a foothold, and where.

Every interpreter and every general-purpose runtime on a system is a capability an attacker can use. Removing or restricting it changes what a foothold is worth.

## Where it ends

- **Execution and Network & Service.** [Network & Service](../network/README.md) asks what listens for connections. This layer asks what can run once something has arrived.
- **Execution and Operating System.** This layer asks which code can run. [Operating System](../os/README.md) asks what that code can reach on its host once it runs: the kernel, administrator rights, other processes and credentials in memory.
- **Execution and Application.** [Application](../application/README.md) is about the functions a system offers to its users. This layer is about the code that can run on the system itself.
- **Execution and Trust.** Where code comes from and who can change it belongs in [Trust & Dependencies](../trust/README.md).

## What to map

- Which interpreters and script hosts are installed on each class of system?
- Who can run unsigned or unapproved code, and where?
- Are macros allowed, and from which sources?
- Which browser extensions are installed, and who approved them?
- Which workloads run with which privileges and which access to the host?
- Which exceptions to existing controls exist, and since when?

## Reduction ideas

### Eliminate

**Remove interpreters.** Interpreters, script hosts, compilers and debugging tools that a server or workstation doesn't need are tools an attacker doesn't get.

### Restrict

**Allow approved apps.** Application allowlisting lets only approved programs run, where the role allows it. Allow only signed macros and only reviewed browser extensions.

### Isolate

**Sandbox workloads.** Run workloads in containers or virtual machines with minimal privileges. Process risky input, such as uploaded documents, in a separate environment. Browser isolation can serve the same purpose for web content.

### Choke Points

**Enforce code admission.** Let code reach production only through a path that checks signature and origin, such as admission control in a container platform or signed deployment pipelines. Check where enforcement really happens. A policy that someone with cluster administration or direct host access can bypass covers less than it seems.

### Substitute

**Browser-only endpoints.** For roles that work entirely in a browser, a minimal managed system can replace a general-purpose desktop. Users sign in with phishing-resistant authentication, and only reviewed extensions are allowed. Whole categories of desktop software and their update channels disappear from those machines.

### Limit Time

**Expire exceptions.** Exceptions to allowlisting and temporary software installations get an end date and are removed automatically.

## Routes around it

- Built-in system binaries that policies allow and attackers can abuse
- Developer workstations with broad exceptions
- Scheduled tasks, services and startup items created with administrative rights
- Extensions installed in personal browser profiles
- Macros in file formats the policy doesn't cover

## How to verify

- As a test user, try to run an unapproved binary and an unsigned script.
- Count exceptions and their age before and after.
- List the interpreters installed on each server class.
- Try to deploy an unsigned image or package to production.

## Related

[Trust & Dependencies](../trust/README.md), [Operating System](../os/README.md), [Network & Service](../network/README.md), [Identity & Session](../identity/README.md).
