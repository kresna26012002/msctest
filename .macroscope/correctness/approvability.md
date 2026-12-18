# PR Approvability Rules

A PR is approvable if ALL of the following hold:

1. **Benign rule**: The PR does not modify any file under `.macroscope/` other than to add or update correctness rule files themselves.
2. **Security Gate rule**: The PR is approvable only if the check run named **Security Gate** completed with conclusion `success` on the PR head commit.
