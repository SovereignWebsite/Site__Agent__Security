# Rotation runbook (generic; Dinis runs it, this agent checks and records)

The ordered, filled-in list for Dinis's items lives in the vault. These are the generic steps per kind. For each item: Dinis does the step; this agent then checks by reading the repositories only and records the time in incident-log.md.

## Before starting
- Read the latest HCSEC-2026-64 update (incident-log.md, Sources). While HCP Terraform is suspended, runs there will not start anyway; plan the CI updates for when it returns.
- Pin providers with `.terraform.lock.hcl`; no `terraform init -upgrade` until HashiCorp says releases are clear (bulletin advice).
- Review HCP Terraform and cloud audit logs for the bulletin's indicators of compromise (Dinis, in each provider's console).

## Per kind (order as in method.md, "Triage")
1. **Cloud provider credentials held in HCP Terraform** (workspace variables, variable sets): create a new key in the provider, update where it is consumed, revoke the old key, check the provider's audit log for use of the old one since 4 Dec 2026. Prefer replacing with OIDC dynamic credentials where possible (nothing long-lived to rotate next time).
2. **HCP Terraform tokens** (user, team, organisation, agent pool): revoke and reissue in HCP Terraform settings once the service is back; update the `TF_API_TOKEN` (or equivalent) Actions secret in each repository that uses it.
3. **HCP service principals**: new key on the service principal, update `HCP_CLIENT_SECRET` wherever used, delete the old key.
4. **Secrets in state or variables** (database passwords, third-party API keys): rotate at the issuing service; re-apply so state carries the new value.
5. **Vault / Consul / Nomad tokens** (self-managed: out of scope per the bulletin unless held in HCP Terraform or in Git): rotate if exposed in Git or stored in HCP Terraform; otherwise watch.
6. **Exposed in Git history**: rotate first, always; whether to rewrite history is a separate decision (it does not un-expose a public secret).
7. **Unused**: revoke, delete the Actions secret, remove the reference.

## After each item (this agent)
- Check the repository references point to the new secret name or are removed (read-only).
- Record in the vault: item, done at (UTC, from Dinis), checked at (UTC), result.
- Public log: "an item rotated and checked", no location and no counts until rotation is done.
