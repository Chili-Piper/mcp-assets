# Static hosting of mcp-assets on static.chilipiper.com

Status: in progress (2026-12-17). Tickets: CEH-13459 (infra), CEH-13460 (this repo), CEH-13461 (frontend), CEH-13462 (Edge cleanup).

## Goal

Agents and customer snippets fetch skill files from a URL that we own.
They do not depend on Edge (`fire-edge`) or on `raw.githubusercontent.com` at runtime.
We can see who fetches the files.

## Decisions

| Topic | Decision |
| ----- | -------- |
| Host | `https://static.chilipiper.com/mcp-assets/`: a path rule on the Production load balancer `prod-mainpage` to the dedicated bucket `chilipiper-mcp-assets` |
| Why its own bucket | `chilipiper-cloud-static` (the rest of static.chilipiper.com) has uniform bucket-level access off, so a writer cannot be limited to one prefix, and it holds customer folders |
| Layout | Full mirror of this repo under `/mcp-assets/`, repo path = URL path |
| Source | A `git archive` export of the commit, not the job workspace, because steps write files there (`google-github-actions/auth` writes `gha-creds-*.json`) |
| Excluded | dotfiles and dot-folders (`.github/`, `.claude-plugin/`, `.cursor-plugin/`, `.gitignore`, `.pre-commit-config.yaml`, `.secrets.baseline`) |
| Public access | read single objects (`roles/storage.legacyObjectReader` for `allUsers`), no listing |
| Publisher | GitHub Actions in this repo (public), on push to `main` |
| Auth | Workload Identity Federation, service account `mcp-assets-publisher-sa@chilipiper-infrastructure.iam.gserviceaccount.com` (only this repo can impersonate it, write access to `chilipiper-mcp-assets` only), no keys |
| Analytics | Load-balancer request logs (path, status, user agent, client IP) |
| Edge redirect | Remove `GuestSkillEndpoint` from `edge-fire-service` after the frontend uses the new URL |

Guest skill URL:
`https://static.chilipiper.com/mcp-assets/plugins/chili-piper-skills/skills/chili-piper-guest/SKILL.md`

## Entry point and listing

The entry point is the guest skill:
`/mcp-assets/plugins/chili-piper-skills/skills/chili-piper-guest/SKILL.md`.
The website snippet links it. Agents reach every other file they need by following its references.
To make another file discoverable, reference it from the guest skill (directly or through a
referenced file). No index file is needed for now.

The bucket is not listable, and a directory URL returns 404.

## Contract

The entry-point path never changes. `.github/scripts/check_published_links.py` enforces this.
It starts at the entry point and follows every reference recursively: relative Markdown links,
and for a `SKILL.md` the `metadata.references` frontmatter list. It fails if a target is missing.

- On every PR and push: against the working tree.
- After each publish: against `https://static.chilipiper.com/mcp-assets`.

To move a reachable file, update the references in the same PR.

## Work items

1. `infrastructure` (CEH-13459, SRE review and apply): bucket `chilipiper-mcp-assets`, backend bucket and
   path rule `/mcp-assets/*` on the `static-chilipiper-com` path matcher, service account
   `mcp-assets-publisher-sa`.
2. `mcp-assets` (CEH-13460): `.github/workflows/publish-static.yml` (link check, then on `main`
   `gcloud storage rsync` with delete, Markdown content type, `max-age=300`, link check against
   the published copy) and the new URL in `docs/website-snippet.md`.
3. `frontend` (CEH-13461): change `GUEST_SKILL_URL` in
   `frontend-packages/chat-components/src/components/agent-booking/agentBookingNote.ts`.
4. `edge-fire-service` (CEH-13462): remove `GuestSkillEndpoint` and its feature test.

## Risks

- No Staging copy. Static docs only, so acceptable.
- CDN is off on the backend bucket. Traffic is low, so acceptable.
- Requests to the bucket through `storage.googleapis.com` bypass the load balancer and its logs.
  Only links to `static.chilipiper.com` count in the analytics.
