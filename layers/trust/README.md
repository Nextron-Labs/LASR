<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Trust & Dependencies: Who or what can affect this system?" src="banner-light.svg" width="100%">
</picture>

# Trust & Dependencies

> **Who or what can affect this system?**

[Overview](../../README.md) · Above: [Management & Control](../management/README.md) · Below: [Execution](../execution/README.md)

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

Suppliers, external components, packages, updates, integrations, federations, CI jobs and every other trust relationship. Each one brings someone else's code, decisions or access into the environment we defend.

This layer looks in both directions. What can we reach through a supplier's systems? And who can affect us through a package, an update, a federation or a CI job? A long-lived cloud credential in a build job connects that job to every resource the credential can reach. A secret copied into a repository or build log stays valid after someone deletes the file.

## Where it ends

- **Trust and Management.** Outside parties with administrative reach, such as a managed service provider, also belong in [Management & Control](../management/README.md). Sort by primary effect.
- **Trust and Execution.** Whether a package may run is a question for [Execution](../execution/README.md). Where it comes from and who can change it belongs here.
- **Trust and Identity.** Federations and OAuth apps are identities. List them here when the concern is the outside party behind them.

## What to map

- Which suppliers have access, and how: accounts, VPN, API, OAuth apps, remote support tools?
- Which dependencies does each build pull in, from which sources, and who can publish them?
- Which update channels can push code or configuration into the environment?
- Which federations and trusts exist: SAML and OIDC federations, cross-tenant access, directory trusts?
- Which CI jobs hold which credentials, and which resources can those credentials reach?
- Which integrations hold tokens to our systems?

## Reduction ideas

### Eliminate

**Drop integrations.** Unused OAuth apps, SaaS connectors, webhooks, old supplier accounts and unused dependencies are routes nobody has to monitor once they are gone. Revoke their tokens as well.

### Restrict

**Narrow token scopes.** Give integrations and CI jobs tokens that cover only the scopes and resources they need, not the whole account or organization.

### Isolate

**Isolate builds.** Separate build runners by project and trust level. Use fresh runners for each job. Builds triggered from outside contributions don't get secrets.

### Choke Points

**Package proxy.** Let dependencies enter only through an internal package proxy or mirror that enforces allowed sources and versions and keeps a record. Block builds from fetching packages directly from the internet, or the proxy is easy to bypass.

### Substitute

**Replace a dependency.** A small dependency that pulls in a large tree can often be replaced by a few lines of code or the standard library. A heavy integration can sometimes be replaced by a simple file exchange.

### Limit Time

**Short-lived credentials.** Let CI jobs obtain short-lived cloud credentials through workload identity federation instead of storing long-lived keys. Supplier access expires unless someone renews it.

## Routes around it

- Secrets in build logs, repository history and archived artifacts
- Builds of forks and pull requests that receive secrets
- Transitive dependencies and post-install scripts
- Remote support tools installed by suppliers
- Federated identities that map to privileged roles

## How to verify

- Count long-lived credentials stored in CI systems before and after.
- From a build runner, try to reach a public package registry directly.
- List active third-party integrations with their scopes and last use.
- Check that a secret found in history no longer works.

## Related

[Management & Control](../management/README.md), [Execution](../execution/README.md), [Identity & Session](../identity/README.md).
