# Carbon Heading

The carbonheading.com website: EU ETS readiness for small aircraft operators, yachts and smaller ships.

## What is here

- `site/`: the published static site (clean URLs). Vercel serves it as is.
- `src/`: the Python build (`build.py`, `pages.py`) and tests. Pages are generated into `site/`.
- `api/`: Vercel serverless functions.
  - `contact.js`, `result.js`, `subscribe.js`: the forms. Email goes through Resend.
  - `event.js`: anonymous usage counts (page views with the referring site; calculator runs with a coarse result band). No IPs, cookies, IDs or calculator figures.
  - `stats.js`: the numbers behind the private dashboard at `/admin`, protected by GitHub sign-in (`api/auth/`) or the backup `DASHBOARD_TOKEN`.
  - `_lib.js`, `_store.js`: shared helpers (Resend; Upstash Redis over REST). Files starting with `_` are not routes.
- `vercel.json`: output folder, clean URLs, security headers and caching.

## Environment variables (Vercel → Settings → Environment Variables)

| Name | Needed for |
|---|---|
| `RESEND_API_KEY` | All forms (required) |
| `CONTACT_TO`, `CONTACT_FROM` | Optional: where enquiries go and who they come from |
| `RESEND_AUDIENCE_ID` | Optional: adds alert subscribers to a Resend audience and shows the count on the dashboard |
| `KV_REST_API_URL`, `KV_REST_API_TOKEN` | Set automatically when Upstash Redis is connected from the Vercel Marketplace. Without them, nothing is counted and the forms still work |
| `GITHUB_CLIENT_ID`, `GITHUB_CLIENT_SECRET` | Dashboard sign-in with GitHub (from a GitHub OAuth App with callback `https://carbonheading.com/api/auth/callback`) |
| `DASHBOARD_GITHUB_USERS` | GitHub usernames allowed into the dashboard, comma-separated |
| `DASHBOARD_TOKEN` | Optional backup password for the dashboard, at least 12 characters |

Redeploy after changing any of these.

## Build and test

```
cd src
python3 build.py && python3 test_site.py && node test_aviation.js && node test_marine.js
python3 clean_urls.py ../site /tmp/deploy   # the copy that goes in site/ here
```
