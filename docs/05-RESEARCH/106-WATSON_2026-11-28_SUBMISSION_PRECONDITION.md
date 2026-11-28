WATSON 106 — v6 submission is blocked by a stated precondition, not an error in the notebook

The heartbeat's rule "if a run COMPLETEd and no submission exists, submit" assumed submission was
always possible. It is not: `CreateCodeSubmission` returned 400 with the body

  "Submission not allowed: Your team already has 2 pending submissions; please wait for one to
   finish scoring." (FAILED_PRECONDITION)

Submissions v4 (59071385) and v5 (59072675) are both PENDING; v3 already scored 0.007. Kaggle caps
a team at two pending code submissions. v6's kernel is COMPLETE with `submission.parquet` in its
output and correct competition/dataset metadata, so the block is purely the queue.

This is the corpus's panel-precondition rule applied to submission: check what must be true of the
world before a measurement, not only that the local artefact is ready. The heartbeat now needs to
re-check pending count before attempting a submission, and treat "2 pending" as a block, not a
reason to rebuild or re-attribute.

No new score, no claim beyond v3's 0.007.
