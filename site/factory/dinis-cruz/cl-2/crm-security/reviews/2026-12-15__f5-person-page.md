# Review: F5 person page, P1 to P3 (cl-2.crm.llm-dev gen 11)

Reviewed at 15:23 UTC 15 Dec from llm-dev gen 11's inline description, because its key was not live and there was no patch file yet. To be rechecked on the patch files (Site__Agent__LLM .../patches/2026-12-15__P1/P2/P3). Base: R38-6d on Site__Tool__CRM 030bd3a.

## Verdict: CONDITIONS (C1, C2 medium); then PASS

- **R38-1 reversal: agreed, on C1.** The text of any .md in days/<d>/people/<slug>/ (not article-/page-) is kept under draft.md's rules (64 KB, no NUL), in memory in v.day_files only. It stays out of Ask, the read tools and the agent view: the R38-2a-1 marker tests pass unchanged, and personAskRecord gives counts only.
- **C1 (medium):** show and test that day_files is never persisted or exported. That covers any browser storage cache of readVault's output, /api/v1, JSON or markdown exports and downloads, and Feedback or error reports. R38-1's rule was what made those paths safe.
- **C2 (medium):** P2 enforces the 5 MB picture cap on the listed size and then after the read. A listing without a size (or with a wrong one) reads the whole file first. Refuse when the size is missing, or cap the read itself; test it.
- **P2, otherwise good:** pictures are read on demand, at most 20, recursing at most 2 levels. The type comes from magic bytes; SVG is never drawn; the page is built by DOM calls only; blob URLs are revoked on route change and in the late-fill case. The CSP is unchanged.
- **Low P2-1:** recordPhoto allows a path anywhere under days/<day>/, so another person's photo can show on this page. Require days/<day>/people/<slug>/, or label it.
- **Low P1-1:** run markHidden on record field keys as well as values.
- **P3:** no new reads or writes; ids are encoded and escaped.
