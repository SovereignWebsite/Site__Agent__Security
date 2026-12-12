# Method: HashiCorp-related secrets inventory and rotation

cl-1.security.incident@dinis, gen 1, 12 Dec 2026. Public: method only. No secret value and no real secret location is ever written in this repository.

## Rules that hold throughout
- Never read, print, copy or commit a secret value. Searches print file, line and the matched *name* only; any matched value is masked before it reaches the terminal (see "Search").
- Never use a credential found in a repository, never test whether one works, never call HashiCorp, cloud or provider APIs.
- Read-only on every repository; shallow clones in the scratchpad, deleted after the sweep.
- Dinis rotates, revokes and changes settings. This agent guides, checks afterwards (by reading repositories and the public bulletin only) and records.

## What counts as HashiCorp-related
| Kind | Where it shows up |
|---|---|
| HCP Terraform / Terraform Cloud API tokens (user, team, organisation) | `TF_API_TOKEN`, `TFE_TOKEN`, `TF_TOKEN_app_terraform_io`, `credentials "app.terraform.io"` in `.terraformrc` / `credentials.tfrc.json`, `hashicorp/setup-terraform` `cli_config_credentials_token` |
| HCP Terraform backend and workspaces | `cloud {}` or `backend "remote"` blocks, `organization`, `workspaces` |
| Secrets held *in* HCP Terraform | workspace variables, variable sets, state (cloud provider keys, database passwords, API keys) |
| HCP service principals | `HCP_CLIENT_ID`, `HCP_CLIENT_SECRET`, `HCP_PROJECT_ID`, `HCP_ORGANIZATION_ID` |
| Vault | `VAULT_ADDR`, `VAULT_TOKEN`, `VAULT_NAMESPACE`, AppRole `role_id` / `secret_id`, `hashicorp/vault-action`, `vault {}` provider blocks |
| Consul / Nomad | `CONSUL_HTTP_TOKEN`, `CONSUL_HTTP_ADDR`, `NOMAD_TOKEN`, `NOMAD_ADDR` |
| Provider credentials used by Terraform | `AWS_*`, `ARM_*`, `GOOGLE_CREDENTIALS`, `CLOUDFLARE_API_TOKEN`, `GITHUB_TOKEN` passed to providers, in workflows, `.tfvars`, `*.auto.tfvars`, `terraform.tfstate` |
| CI wiring | `.github/workflows/*.yml` `secrets.<NAME>` references; repository and organisation Actions secret *names* (via `gh api .../actions/secrets`, which returns names only) |
| OIDC (no long-lived key) | `TFC_AWS_PROVIDER_AUTH`, `TFC_*_RUN_ROLE_ARN`, `id-token: write`; record as "dynamic, nothing to rotate" |

## Sweep, per repository
0. Scope: only the repositories Dinis names in this session (the start prompt's organisation-wide sweep was withdrawn by cl-1.maestro gen 2, 02:10 UTC 12 Dec 2026).
1. Shallow clone of the default and dev branches (`git clone --depth 1`), then a full-history clone only where history must be searched.
2. Files: `*.tf`, `*.tfvars`, `*.tfstate*`, `.terraform.lock.hcl`, `.terraformrc`, `credentials.tfrc.json`, `.github/workflows/*`, `.env*`, `*.hcl`, `docker-compose*`, scripts.
3. Search names, not values (see "Search"). Record each hit as: repository, branch, path, line, name or type, value present (yes/no, never the value), where it is used (workflow, job, provider, backend).
4. Git history: `git log --all -S<name> --format=%h --name-only` and `git log --all --format=%h --name-only -- '*.tfvars' '*.tfstate*'`, which print only commit and path, never a diff, to find secrets once committed and since removed (they count as exposed). `-G<regex>` in place of `-S` for a pattern. Never `-p`, `git show`, or anything that prints matching lines. Tested at 02:10 UTC on 12 Dec 2026 on Site__Agent__Security (no secrets): output was commit ids and paths only.
5. Actions secret names: `gh api repos/{o}/{r}/actions/secrets` and `.../environments/{e}/secrets` (names only; GitHub never returns values). Organisation secrets where the token can see them.
6. Optional second pass: cl-1.security.semgrep@dinis or a secret-pattern scanner, output masked the same way.

## Search
Values are masked by the search itself, so they never reach the terminal or a log:
`rg -n --no-heading -o -e '<NAME_PATTERN>'` where the pattern matches the name only, so `-o` prints repository path, line and the name; `rg -c` or `rg -l` for whether a literal value follows an assignment (a count or a path, a match/no-match flag). Never print matching lines. Each new command is first run on a repository with no secrets.

## Triage, per item
| Question | Values |
|---|---|
| Rotate? | **must**: held in HCP Terraform (token, workspace variable, variable set, state), or exposed in Git history; **should**: used by something HashiCorp hosts, or long-lived and broad; **watch**: self-managed only (out of scope per HCSEC-2026-64), OIDC, or no longer used (then revoke, do not rotate) |
| Who can rotate | Dinis, or the named owner of the account or provider |
| Order | 1. credentials that can change infrastructure (cloud provider keys in HCP Terraform); 2. HCP Terraform and HCP tokens; 3. tokens and secrets in state and variables; 4. CI secrets that carry the above; 5. history exposures (rotate, then decide on history rewrite separately) |
| What breaks | which workflows, deploys or workspaces fail between revoke and update, and for how long |

## Where findings go
- Real locations and the triage table live only in an encrypted sgit vault on dev.send.sgraph.ai.
- The vault key is sealed with `sgit pki encrypt` to Dinis's published key and to cl-1.maestro's (Site__Agent__Maestro__Claude__1 site/keys/cl-1.maestro.json, sha256:1f20cd34302e8a74), signed by this agent; only the sealed file is committed here (`sealed/`).
- This area keeps: this method, inventory.md (shape only; counts stay in the vault until rotation is done), runbook.md (generic steps), incident-log.md (times, sources, decisions, no locations), now.md.
