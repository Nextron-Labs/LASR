<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Knowledge: What can I learn?" src="banner-light.svg" width="100%">
</picture>

# Knowledge

> **What can I learn?**

[Overview](../../README.md) · Top layer · Below: [Data](../data/README.md)

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

Everything someone can learn about the organization: its architecture, people, customers, processes and further ways in. That knowledge sits on file shares, in wikis, runbooks, tickets and the files they link to, in chats, source code, configuration and customer documents. It also sits outside: in published code, conference talks, job postings that name internal systems and old versions of the website in web archives.

File shares deserve the first look. Penetration testers search them early, because department and IT shares collect scripts with embedded passwords, installation answer files, network plans and copies of backups, often readable by every employee.

An agent working with a compromised account can read all of this within that account's rights, systematically and in any language. Even a readable overview of systems, owners and trust relationships makes the next step easier.

The picture for this layer is a ship's watertight compartments. When one compartment floods, the damage stays contained. Information compartmentalization applies the same idea to knowledge, along the lines of need to know. Developers may need only part of the operations documentation. Administrators may need only part of the application internals. Knowledge that everyone needs for daily operations stays available, on purpose.

## Where it ends

- **Knowledge and Data** can sit in the same document. Customer data can be the target. Architecture knowledge helps an attacker find and reach that target. Data minimization usually limits the possible damage. Compartmentalizing knowledge limits orientation and further exploration. Name the two effects separately.
- **Knowledge and Identity.** Most measures here are implemented as permissions, so technically in [Identity & Session](../identity/README.md). Their purpose is on this layer. Sort a measure by its primary intended effect. Listing it in more than one place is fine.

## What to map

- Where does knowledge about the environment live: file shares, wiki spaces, ticket projects, chat channels, repositories, shared drives?
- Who can read each of them: roles, "all employees" groups, guests, service accounts, integrations and AI assistants?
- What does the enterprise search index, and with whose permissions?
- Which copies exist: exports, offline copies, backups of the wiki, attachments in tickets and emails?
- Which secrets appear in documents, tickets or chats?
- What is public or archived: repositories with their history, job postings, talks, old web pages?

## Reduction ideas

### Eliminate

**Remove obsolete copies.** Old wiki exports, retired spaces, runbooks for systems that no longer exist and copies on file shares add reading material without adding value. A secret found in a document, ticket or commit has to be revoked or rotated. Deleting the text alone leaves it valid in history, backups and archives.

### Restrict

**Need-to-know access.** Grant read access to spaces by role instead of company-wide by default. Review groups such as "all employees" and guest access. The permissions have to hold for search, exports, copies and connected assistants as well.

### Isolate

**Separate wiki spaces.** Split knowledge into compartments by team or sensitivity, for example infrastructure runbooks, incident records and customer projects. A compromised account then opens one compartment, not the whole ship. Keep a deliberate shared space for procedures that everyone needs. The goal is not to isolate every team completely.

### Choke Points

**Enforce access at source.** Permissions should be enforced by the system that holds the content. Search indexes, exports and assistants then inherit them instead of keeping their own copies with broader access. Check where enforcement really happens. A central policy manager that configures many systems is not a choke point unless every access passes through it.

### Substitute

**Share role-specific guides.** Instead of giving a role read access to the complete operations documentation, write a short guide with what that role needs.

### Limit Time

**Expire guest access.** External guests, contractors and project spaces get an end date. The same applies to share links and temporary access granted during an incident.

## Routes around it

- Search indexes and enterprise search with their own, broader permissions
- AI assistants and connectors that read with a service account instead of the user's rights
- Exports, PDF attachments and screenshots in tickets, emails and chats
- Backups and replicas of the wiki or file shares
- Public repositories, package registries and web archives that keep old versions

## How to verify

- Sign in with a test account for a defined role and list the spaces and pages it can read outside its need.
- Count the spaces readable by "all employees" before and after.
- Ask a connected assistant for content from a space the test account cannot open. It should return nothing.
- Search documents, tickets and repository history for credential patterns. Count the findings that are still valid.

## Related

[Identity & Session](../identity/README.md) for the permissions that implement most of these ideas. [Data](../data/README.md) for the data that this knowledge helps to find. Worked example: [What a compromised account can learn](../../examples/knowledge-compartments.md).
