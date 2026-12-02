# evidence-collector
A small control-as-code check for one GitHub change management control.
## The control
Changes to `main` must go through a pull request with at least one approving review.
## What the check does
`check_branch_protection.py` calls the GitHub API for this repo's `main` branch and reads its branch protection settings.
- **PASS**: `main` requires a pull request with at least 1 approving review. Exits 0.
- **FAIL: <reason>**: `main` has no branch protection, does not require an approval, or the API call failed. Exits 1.
## How it runs
A GitHub Action (`.github/workflows/check.yml`) runs the check on every push and on manual trigger. The log line is the evidence.
Example run: [Branch protection check](https://github.com/kathydelgesso-png/evidence-collector/actions/runs/46786653518)
It first logged `FAIL: main has no branch protection`, then `PASS: main requires a PR with 1 approving review(s)` after protection was turned on.
## Run it yourself
1. Create a fine-grained token for this repo with Administration set to Read-only.
2. Save it as a repository secret named `GH_ADMIN_TOKEN`, or locally run `export GH_ADMIN_TOKEN=...`.
3. Run `python3 check_branch_protection.py`.
## Out of scope
More controls, more repos, dashboards, and framework mapping.
My first evidence-collector control with grokbot
