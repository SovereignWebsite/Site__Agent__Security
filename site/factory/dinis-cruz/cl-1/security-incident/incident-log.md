# Incident log: HashiCorp HCSEC-2026-64 (public; no locations)

Times UTC, from `date -u` unless marked. Newest at the bottom.

## Sources (read by this agent)
| Read at | Source | What it says |
|---|---|---|
| 2026-12-12 02:04 | HashiCorp, HCSEC-2026-64 "Security Update Regarding HashiCorp CI Systems", first post, page dated "Updated: December 11, 2026": https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844 | Detected 5 Dec 2026 (malicious activity in CI). Published 7 Dec 18:51; updates 8 Dec 21:49, 9 Dec 16:13, 11 Dec 18:25. 9 Dec: unauthorised access within the HCP Terraform environment; HCP Terraform suspended. 11 Dec: "a small subset of customers have been impacted, and we have notified those customers directly"; HCP Terraform still suspended, no restoration date. Self-managed Vault, Terraform, Packer, Boundary, Consul, Nomad out of scope. HCP Vault and HCP Consul not named. Releases and HashiCorp-maintained providers verified authentic; no evidence the Signore1 signing key was exfiltrated (8 Dec). No rotation advice to customers; advice is: review activity logs against the listed indicators of compromise, pin with lock files, use official channels, avoid automated upgrades for now. Says it will update guidance if this changes. |
| 2026-12-12 02:03 | Secondary reporting found by web search (security vendors and trade press, 7 to 12 Dec 2026), e.g. https://www.securityweek.com/hashicorp-restricts-software-releases-following-cyberattack/ , https://www.aikido.dev/blog/hcp-terraform-unauthorized-access , https://www.infosecurity-magazine.com/news/hashicorp-ci-breach-signing-keys/ | Not relied on for facts. Some advise rotating now (cloud credentials that can change infrastructure first); others advise building the inventory and rotating once HashiCorp confirms exposure. |

## Check of the start prompt's context against the bulletin
- "Security incident": confirmed (HCSEC-2026-64).
- "No public statement for about two days": consistent with detection on 5 Dec and first publication on 7 Dec; the bulletin does not say when it was first known outside HashiCorp.
- "Advice to rotate every key or secret held with them": **not** in HashiCorp's bulletin as read at 02:04 on 12 Dec. It may come from the social post, from direct notices to the impacted subset, or from third parties. Whether Dinis's organisation received a direct notice is for Dinis to check.

## Log
- 2026-12-12 02:01 Session started by cl-1.maestro gen 2 on Dinis Cruz's words (setup.json `basis`).
- 02:02 Key made; 84d4928 key commit pushed (signed).
- 02:04 HashiCorp bulletin read (Sources).
- 02:05 Method, empty inventory and generic runbook written. No repository swept, no secret read, nothing rotated. Waiting for Dinis in this session.
- 02:10 Scope narrowed: cl-1.maestro gen 2 withdrew the start prompt's organisation-wide sweep; only repositories Dinis names in this session.

## Decisions
- None yet. Open for Dinis: which repositories; whether to rotate now (cautious) or inventory now and rotate on HashiCorp's word (the bulletin's current position); whether his organisation got a direct notice.
