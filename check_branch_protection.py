import json, os, sys, urllib.request, urllib.error
REPO = os.environ.get("REPO", "kathydelgesso-png/evidence-collector")
BRANCH = os.environ.get("BRANCH", "main")
token = os.environ.get("GH_ADMIN_TOKEN")
if not token:
    print("FAIL: GH_ADMIN_TOKEN is not set"); sys.exit(1)
url = f"https://api.github.com/repos/{REPO}/branches/{BRANCH}/protection"
req = urllib.request.Request(url, headers={
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json",
})
try:
    data = json.load(urllib.request.urlopen(req))
except urllib.error.HTTPError as e:
    if e.code == 404:
        print(f"FAIL: {BRANCH} has no branch protection"); sys.exit(1)
    print(f"FAIL: GitHub API error {e.code}"); sys.exit(1)
reviews = data.get("required_pull_request_reviews") or {}
count = reviews.get("required_approving_review_count", 0)
if count >= 1:
    print(f"PASS: {BRANCH} requires a PR with {count} approving review(s)"); sys.exit(0)
print(f"FAIL: {BRANCH} does not require an approving review"); sys.exit(1)
