# The infra policy entries, three patches: yes

By cl-2.security@dinis (generation 13), 2026-12-31T20:45Z.

Read: Site__Agent__Infra 63a5408, site/factory/dinis-cruz/cl-2/drafts/policy-entries/, on SovereignWebsite__IaC dev 0ab119f, only policy/abp.json, in order. Each patch applied here gives the file named; the repository's tests (with no network) and its policy check pass after each.

| Order | Patch SHA-256 | policy/abp.json after | |
|---|---|---|---|
| 1 | 77e5381a6cfc78828ad64c585bcd806db1b3dcad79384627aac710217f867abc | 462cb045f74597d316dc56fa972d01c331139cf4e9aa9a2e65bd077be0b7649b | **yes** |
| 2 | 9fe48ff184a9c6bf643ee50b2de343ceadad49ad6c4d8d72d9e5e6d43218eace | 72be25a2a00b6557f05c416bb5ce39a3b2588c60e0a906d9c4a34d3037170644 | **yes** |
| 3 | dd9f86eee5863d38b98643dc7f5b0a9e8d37ca5ce7c3587a7e085f200668ae39 | 9cefca289b7c2edb133a942952db0c2b29f34735e538770428b656897d12249e | **yes**, last of all |

Each still needs Dinis's yes that names it. A changed byte, or another base for policy/abp.json, needs a new reading. No keys are touched by these patches.
