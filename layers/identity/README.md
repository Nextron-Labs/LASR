<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Identity & Session: Who gets access, from where and for how long?" src="banner-light.svg" width="100%">
</picture>

# Identity & Session

> **Who gets access, from where and for how long?**

[Overview](../../README.md) · Above: [Operating System](../os/README.md) · Below: [Application](../application/README.md)

*Working draft. All ideas on this page are illustrations. Whether one helps depends on the system in question.*

## What this layer covers

People and machine identities, authentication, authorization, device binding and sessions. This layer asks who can get access, with which proof, from which device or network, and how long that access lasts once granted.

Sessions and second credentials matter as much as the sign-in itself. If an incident response revokes one credential but misses an active session or another key, the attacker can come back with the environment already mapped.

## Where it ends

- **Identity and the layers it serves.** Permissions are implemented here, but their purpose often lies elsewhere, for example in [Knowledge](../knowledge/README.md) or [Data](../data/README.md). Sort a measure by its primary intended effect. Listing it in more than one place is fine.
- **Identity and Management.** This layer asks who can sign in. [Management & Control](../management/README.md) asks what an administrative sign-in can change.
- **Device-bound sessions.** With Device Bound Session Credentials (DBSC), a private key protected by the device, for example by a TPM, stays on the device. The browser proves possession of that key to renew short-lived cookies. A cookie copied to another device can then be reused only briefly. The cookie itself is not stored in the TPM.

## What to map

- Which human and machine accounts exist for each system, and which are still used?
- Which authentication methods are allowed, including legacy protocols, app passwords and API keys?
- Where is sign-in enforced: by a central identity provider or locally by the application?
- How long do sessions and tokens last, and can they be revoked?
- Are sessions bound to a device?
- Which accounts hold standing privileges, and which are shared?
- Where do credentials sit outside the identity system: in scripts and configuration files on file shares, in installation answer files, in tickets?

## Reduction ideas

### Eliminate

**Remove stale accounts.** Accounts of people who have left, unused service accounts, test accounts and local accounts that bypass the identity provider are credentials nobody watches.

### Restrict

**Scope permissions.** Grant each role the permissions it needs, and use conditional access to limit sign-ins by device state and location.

### Isolate

**Separate admin identities.** Administrators use separate accounts for privileged work, ideally on separate devices, and never read email or browse the web with them.

### Choke Points

**Require a shared IdP.** Route sign-ins to applications through one identity provider that enforces strong authentication and access policies. It is a choke point only for the sign-ins it enforces. Local accounts, API keys and legacy protocols go around it.

### Substitute

**Use FIDO2.** Phishing-resistant authentication with FIDO2 security keys or passkeys replaces passwords and one-time codes that can be phished or replayed.

### Limit Time

**Shorten sessions.** Use short session and token lifetimes for sensitive applications, bind sessions to devices where available and revoke sessions when a password is reset or an account is disabled.

## Routes around it

- Legacy authentication protocols and app passwords
- Personal access tokens, API keys and refresh tokens
- Stolen session cookies
- Local accounts in applications and on devices
- Break-glass accounts and service accounts whose passwords never expire
- Passwords in scripts, configuration files and installation answer files on file shares

## How to verify

- Count accounts that sign in without the central identity provider.
- Check sign-in logs for legacy protocols.
- Measure session and token lifetimes for sensitive applications.
- After a password reset in a test, confirm that existing sessions stop working.
- In a lab, try a copied session cookie on another device.

## Related

[Knowledge](../knowledge/README.md), [Data](../data/README.md), [Operating System](../os/README.md), [Management & Control](../management/README.md), [Application](../application/README.md).
