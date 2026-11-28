WATSON 99 — the credit fix passed its refuter at the receipt level (2026-11-28)

WATSON 98 named the refuter: v4's receipts must not still show `moved == baseline` with zero
credits. Fetched v4's single receipts file with `kaggle kernels output ... --file-pattern
garc_receipts` (no 1.9 GB download; Kaggle still returned 429 on the listing but the file landed).

  v3 (before): 73 rows · credits 0 · moved total 579559 == baseline total 579559 · all Space.
  v4 (after) : 73 rows · credits 43 · moved 579559, baseline 572964 · same-pair rows 0 · all Space.
  SHA256 prefixes: v3 3743E6332D7C3C82, v4 6DD05CCCEE33D6E6 -- different files.

So the tautology is gone and the affordance table now receives real credits. That is a receipt-
level result, NOT a ground result: submission 59071385 (v4) is still PENDING and no second score
has been read. The corpus rule is explicit -- a mechanism firing is not the milestone.

The first analysis attempt on v4 accidentally re-read the v3 file (my path substitution failed),
which produced a false "43 -> 0" reading; caught by hashing the two files and re-running with an
explicit path. The error is worth keeping: a plausible negative from a tool that silently read the
wrong file is exactly the failure mode the project names.

NEXT: read v4's public score when it lands. Credits > 0 with score still ~0 would mean learning
fired but did not become game progress -- a different defect (reasoning/action), not the credit
check. No claim past the ground.
