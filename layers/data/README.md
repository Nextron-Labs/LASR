<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Data: What data can I read, change or export?" src="banner-light.svg" width="100%">
</picture>

# Data

> **What data can I read, change or export?**

[Overview](../../README.md) · Above: [Knowledge](../knowledge/README.md) · Below: [Management & Control](../management/README.md)

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

The data itself: databases, object storage, data warehouses, file shares with business records, logs that contain personal data, backups and snapshots, exports, and test or staging copies of production. This layer asks how much of it exists, how many copies there are, how long they are kept and who or what can read, change or export them.

Data is often what an attacker is after, whether to sell it, to extort the owner or to change it. The amount of data reachable from one starting point largely decides how much damage a compromise can do.

## Where it ends

- **Data and Knowledge.** Customer records are data. A runbook that says where the customer database lives is knowledge. Reducing data limits damage. Compartmentalizing [Knowledge](../knowledge/README.md) limits how well an attacker can orient themselves. The same document can touch both.
- **Data and Identity.** Read and export permissions are implemented in [Identity & Session](../identity/README.md). If their purpose is to limit what data can be reached, list them here.
- **Backups** are copies of data and belong here. They are also the basis for recovery, so they need protection from deletion and encryption as well.

## What to map

- Where do copies of each important data set live: production, replicas, analytics, staging, exports, backups, laptops, vendors?
- How much is kept, and for what purpose?
- Which people, applications and service accounts can read in bulk?
- Which identities can change or delete data, including backups?
- Which copies have left the controlled environment, for example to test systems or suppliers?

## Reduction ideas

### Eliminate

**Delete unused data.** Old exports, migration dumps, databases of retired applications and data that no longer serves its purpose can't leak once they are gone. Check backups and replicas too.

### Restrict

**Limit bulk exports.** Many roles need to see a record, few need to export all of them. Make bulk export a separate permission, and limit volume and rate on export functions and APIs.

### Isolate

**Separate tenants.** Keep each customer's or business unit's data in its own tenant, account, schema or encryption key. A compromised credential then reaches one tenant instead of all of them. Keep analytics copies apart from production.

### Choke Points

**Query gateway.** Give applications and people access to sensitive data through one service or API that enforces purpose, row-level rules and logging, instead of handing out direct database credentials. The gateway only helps if direct database access is closed for everyone who should use it.

### Substitute

**Use synthetic test data.** Test and staging systems usually need realistic data, not real data. Generated or properly masked data removes a whole class of copies.

### Limit Time

**Shorten retention.** Enforce retention periods automatically. Exports, share links and temporary copies get an expiry date.

## Routes around it

- Backups, snapshots and replicas with broader access than the primary store
- Logs, analytics and search indexes that contain copies of the data
- Exports sent by email or attached to tickets
- Direct database connections that bypass the gateway
- Cloud snapshots or storage buckets shared with other accounts

## How to verify

- Count the copies of a data set outside production before and after.
- With a test identity, try a bulk export through the UI and the API.
- Check that retention jobs actually delete, and when they last ran.
- Confirm that backups cannot be deleted or overwritten with the credentials that operate production.

## Related

[Knowledge](../knowledge/README.md), [Identity & Session](../identity/README.md), [Trust & Dependencies](../trust/README.md) for copies held by suppliers.
