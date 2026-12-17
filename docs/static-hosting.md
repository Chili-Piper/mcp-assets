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

## Listing

The bucket is not listable. Anonymous `storage.objects.list` is denied, and a directory URL
(for example `/mcp-assets/plugins/`) returns 404. Keep it that way: the bucket also holds other
static files.

Agents do not need listing. They start from a known URL (the snippet links `SKILL.md`) and follow
the relative links in it.

An index file alone does not give discovery: an agent finds it only through a link from a place it
already reads (the snippet, a `SKILL.md`, the Edge MCP server instructions, or `/llms.txt` at the
domain root). Add an index only together with such a link, and only for a real consumer.

## Contract

Some published paths are a public contract (customer snippets link to them).
`.github/published-contract.txt` lists them, one repo path per line.
CI fails a PR that deletes or moves a listed path.
To move a listed file, keep a copy at the old path until no snippet links to it.

Initial list:

```text
plugins/chili-piper-skills/skills/chili-piper-guest/SKILL.md
plugins/chili-piper-skills/skills/chili-piper-guest/references/mcp-reference.md
plugins/chili-piper-skills/skills/chili-piper-guest/references/api-reference.md
plugins/chili-piper-skills/skills/chili-piper-guest/references/mcp-live-call.md
```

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
   - After the sync, fetch every contract path from `static.chilipiper.com` and fail on non-200.
   - PR check: every line of `.github/published-contract.txt` exists in the tree.
   - Update `docs/website-snippet.md` and `plugins/chili-piper-skills/skills/README.md` to the new URL.
3. `frontend`: change `GUEST_SKILL_URL` in
   `frontend-packages/chat-components/src/components/agent-booking/agentBookingNote.ts` (PR 20831).
4. `edge-fire-service`: remove `GuestSkillEndpoint` and its feature test.

## Risks

- The bucket is shared with other static files. The prefix-limited IAM condition and the
  `mcp-assets/` rsync target keep the sync away from other objects.
- No Staging copy. Static docs only, so acceptable.
- CDN is off on the backend bucket. Traffic is low, so acceptable.
