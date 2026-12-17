# Static hosting of mcp-assets on static.chilipiper.com

Status: proposal (2026-12-17).

## Goal

Agents and customer snippets fetch skill files from a URL that we own.
They do not depend on Edge (`fire-edge`) or on `raw.githubusercontent.com` at runtime.
We can see who fetches the files.

## Decisions

| Topic | Decision |
| ----- | -------- |
| Host | `https://static.chilipiper.com`, the existing bucket `chilipiper-cloud-static` behind the Production load balancer `prod-mainpage` |
| Layout | Full mirror of this repo under `/mcp-assets/`, repo path = URL path |
| Excluded | dotfiles and dot-folders (`.github/`, `.claude-plugin/`, `.cursor-plugin/`, `.gitignore`, `.pre-commit-config.yaml`, `.secrets.baseline`) |
| Publisher | GitHub Actions in this repo (public), on push to `main` |
| Auth | Workload Identity Federation (module `gcp/modules/workload_identity_pool` in `infrastructure`), no keys |
| Analytics | Load-balancer request logs (path, status, user agent, client IP) |
| Edge redirect | Remove `GuestSkillEndpoint` from `edge-fire-service` after the frontend uses the new URL |

Guest skill URL:
`https://static.chilipiper.com/mcp-assets/plugins/chili-piper-skills/skills/chili-piper-guest/SKILL.md`

## Entry point and listing

The entry point is the guest skill:
`/mcp-assets/plugins/chili-piper-skills/skills/chili-piper-guest/SKILL.md`.
The website snippet links it. Agents reach every other file they need by following relative links
from it. To make another file discoverable, link it from the guest skill (directly or through a
linked file). No index file is needed.

The bucket is not listable. Anonymous `storage.objects.list` is denied, and a directory URL
(for example `/mcp-assets/plugins/`) returns 404. Keep it that way: the bucket also holds other
static files.

## Contract

The entry-point path never changes. CI enforces this:

- PR check: the entry-point file exists.
- PR check: starting from the entry point, follow every relative link (recursively) and fail if a
  target file is missing. This keeps the whole reachable tree intact, without a hand-kept list.
- To move a reachable file, update the links in the same PR.

## Work items

1. `infrastructure` (SRE, via SRE Help Request):
   - In `gcp/chilipiper-cloud/load-balancing/prod-mainpage/url_map.tf`, path matcher `default`,
     add `path_rule { paths = ["/mcp-assets/*"] service = google_compute_backend_bucket.chilipiper_cloud_static.self_link }`.
   - A service account for `Chili-Piper/mcp-assets` (`main` branch only) with object write access
     limited to the `mcp-assets/` prefix of `chilipiper-cloud-static` (IAM condition on the object name).
   - Confirm that load-balancer request logging covers backend-bucket requests.
2. `mcp-assets`:
   - Workflow `publish-static.yml`: on push to `main`, authenticate with WIF, then
     `gcloud storage rsync --recursive --delete-unmatched-destination-objects --exclude='(^|/)\.' . gs://chilipiper-cloud-static/mcp-assets/`.
     Set `Content-Type: text/markdown; charset=utf-8` on `*.md` and a short `Cache-Control` (for example `max-age=300`).
   - After the sync, crawl from the entry point on `static.chilipiper.com` and fail on any non-200.
   - PR checks from the Contract section.
   - Update `docs/website-snippet.md` and `plugins/chili-piper-skills/skills/README.md` to the new URL.
3. `frontend`: change `GUEST_SKILL_URL` in
   `frontend-packages/chat-components/src/components/agent-booking/agentBookingNote.ts` (PR 20831).
4. `edge-fire-service`: remove `GuestSkillEndpoint` and its feature test.

## Risks

- The bucket is shared with other static files. The prefix-limited IAM condition and the
  `mcp-assets/` rsync target keep the sync away from other objects.
- No Staging copy. Static docs only, so acceptable.
- CDN is off on the backend bucket. Traffic is low, so acceptable.
