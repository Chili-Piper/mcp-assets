# Changelog

All notable changes to the official Chili Piper Skills are recorded here. The repo follows [Keep a Changelog](https://keepachangelog.com/); each skill also carries its own `version` in its `SKILL.md` (and matching `GPT.md`).

## [Unreleased]

### Changed
- **Product renaming (plugin 1.6.1):** skills, GPTs, commands and READMEs use the new product
  names: Form Scheduling (formerly Concierge), Instant Calls from Forms (formerly Concierge Live),
  CRM Routing (formerly Distro), Site Concierge (formerly Chat AI), Web Engagement (formerly Web
  Experiences). Each file names the old product once. GPT display names follow. Skill slugs,
  commands, MCP tool names, API values and generated GPT Action specs keep the old names
  ([edge-fire-service PR #2723](https://github.com/Chili-Piper/edge-fire-service/pull/2723)).
  Patch bumps: `chat-conversation-inspector` 0.1.9, `chiliforms-configuration` 0.1.2,
  `concierge-debugger` 0.2.8, `concierge-router-builder` 0.1.14,
  `concierge-router-configuration` 0.2.14, `distro-debugger` 0.3.6,
  `distro-router-configuration` 0.2.5, `handoff-router-configuration` 0.1.15,
  `onboarding-chili-piper` 0.15.3, `routing-audit` 0.2.12.
- **Super Admin-only MCP tools (edge-fire-service #3788, #3789):** `workspace-add-users` /
  `workspace-remove-users` and `chat-logs` / `chat-transcript` are now Super Admin sessions only over
  MCP (HTTP/API-key access unchanged). Documented in `user-offboarding` 0.1.12, `user-copy` 0.1.8 and
  `chat-conversation-inspector` 0.1.11 (and their GPTs).

### Added
- **`chili-piper-guest` 0.6.1:** `booking-slots-find` takes an optional `bookingSessionId`
  (router links only) to get meeting times in a live-call session, or after a missed call with
  `calendarFallback: true`, without routing again
  ([edge-fire-service PR #2866](https://github.com/Chili-Piper/edge-fire-service/pull/2866)).
  It also searches later windows (up to 56 days) when the first window has no open times
  ([edge-fire-service PR #3123](https://github.com/Chili-Piper/edge-fire-service/pull/3123)).
- **`chat-conversation-inspector` 0.1.10:** `chat-transcript` messages carry `action` (widget
  interaction, e.g. `FormSubmitted`, `MeetingBooked`) and `sessionId`
  ([edge-fire-service PR #2964](https://github.com/Chili-Piper/edge-fire-service/pull/2964)).
- **Static hosting:** every push to `main` publishes the repo (without dotfiles) to
  `https://static.chilipiper.com/mcp-assets/`. The website snippet links the guest skill there
  instead of raw.githubusercontent.com. CI checks that every file reachable from the guest skill
  exists. See [`docs/static-hosting.md`](docs/static-hosting.md).
- **`chili-piper-guest` 0.6.0:** `booking-link-describe` form fields can carry `type` and
  allowed `values` ([edge-fire-service PR #2906](https://github.com/Chili-Piper/edge-fire-service/pull/2906)).
  The agent sends one of the listed values exactly as written (the guest says "Madrid", it
  sends "Spain"), so the company's routing matches, and asks the guest when none fits.
- **`chili-piper-guest` 0.5.0:** documents live calls and meeting-attempt links
  ([edge-fire-service PR #2577](https://github.com/Chili-Piper/edge-fire-service/pull/2577)):
  the `live-call-offered` outcome of `booking-slots-find` with its `liveCall` offer,
  `live-call-request` (Chili Piper calls the guest's phone now and connects a rep) and
  `live-call-status`; booking from one-time (`/once/<id>`) and suggested-times
  (`/suggested-times/<id>`) links. Path B (plain HTTPS) covers neither.
- **`chili-piper-guest` 0.4.0:** documents every tool of the guest MCP server
  ([edge-fire-service PR #2573](https://github.com/Chili-Piper/edge-fire-service/pull/2573)):
  booking from round-robin, group, ownership and shared links; meeting type choice
  (`meetingTypeId` on `booking-slots-find`) and location choice (`location` on
  `booking-create`); `company-question-ask` (answers from the company's Chat AI knowledge
  base, router link only); `meeting-calendar-file` (.ics and add-to-calendar links); the join
  link and reminders in `meeting-get`. The `no-calendar` outcome now also covers live routing.
  Path B (plain HTTPS) still covers router and personal links only.
- **`chili-piper-guest` 0.3.0** (renamed from `book-meeting`): the general entry point for a
  guest's own AI agent — everything a guest can do with a Chili Piper customer. Today: book a
  meeting, and view, reschedule or cancel a booked one (guest MCP tools `meeting-*`,
  `website-booking-link-find`). The customer's website snippet links to this skill; its URL
  stays the same as guest tasks are added.
- **`book-meeting` 0.2.0:** adds Path A, the public Chili Piper booking MCP server (Edge
  `/api/fire-edge/v1/guest/mcp`, no auth; tools `booking-link-describe`, `booking-slots-find`,
  `booking-create`), with `references/mcp-reference.md`. The plain-HTTPS path stays as Path B.
- **`book-meeting` 0.1.0 (plugin 1.6.0):** a skill for a *guest's* AI agent, not for Chili Piper
  admins. A customer's website links to it next to a Chili Piper booking link; the agent then books
  a meeting for its user through the same public HTTPS calls the booking page makes (guest token,
  Concierge routing, slots, reservation, schedule). Covers Concierge router links (fixed host and
  round robin) and personal `/me/` links. No account, API key or MCP. It has no ChatGPT version
  (listed in `NO_GPT`). Tested live on Staging.

### Changed
- **Claude plugin moved to `plugins/chili-piper-skills/` (plugin 1.5.0)** so the Claude plugin
  directory can review the plugin folder alone, not the repo root. The folder holds only
  `.claude-plugin/plugin.json`, `.claude-plugin/icon.png`, `.mcp.json`, `skills/`, `commands/`
  and a README. Fixes the findings from the directory's review of v1.4.0:
  - The MCP `Authorization` header now reads `${user_config.api_key}`, a sensitive `userConfig`
    option that Claude Code asks for when the plugin is enabled, instead of the
    `CHILI_PIPER_API_KEY` environment variable. Docs use the literal `YOUR_API_KEY`.
  - SKILL.md frontmatter keeps only `name` and `description` at the top level. All custom keys
    (`version`, `references`, `inputs`, `outputs`, `tools_required`, `writes_to`,
    `human_decision_point`, `api_note`, `operator`) move under `metadata:`.
    `validate_skill_frontmatter.py` enforces this.
  - Adds a 1024 px PNG icon and `privacyPolicyUrl`; `marketplace.json` uses a relative source
    and drops `owner.url` and `metadata.homepage`.
  - Rewords the patch-semantics sentences in the Concierge and Handoff router skills and GPTs
    that the review flagged as a package-registry redirect.
  - The Cursor plugin (1.1.1) points its `skills` and `commands` at the new folder.
- **`onboarding-chili-piper` 0.15.1:** several CRM owner objects (for example Account, Contact,
  Matched Account, Lead) are built as one ownership rule with one condition per object in the
  customer's priority order, rather than one rule per object. The rule checks them in order and
  routes to the first owner found. The Salesforce ownership question now offers Matched Account
  (Lead to Account match), which needs L2A matching on in the Matching Hub. Reported by CS.
- **`onboarding-chili-piper` 0.15.0:** follows the late-October Edge/MCP changes. Router creates
  are all-or-nothing, so a failed publish is fixed and retried rather than hunted as a draft.
  Concierge and Distro ownership rows use the `Owner` assignment; Handoff, which has none, builds
  the row and proves it with `handoff-init` before handing it to the flow builder. Super Admin OAuth stays preferred; Workspace Admin OAuth sessions build only in their own
  workspaces and hand users, licences and data fields to a Super Admin. Schemas are described
  with `includeOutputSchema: false`, Distro triggers are read with `distro-router-get`, and the
  `workspace-list` / `data-field-list` filters are used. Distro lead conversion is built as the
  route-level `convertLead` rather than handed over; Concierge `ConvertLead` is rejected by the API
  and Concierge updates on MCP-built routers replace the full row set; the nonexistent
  `rule-list` `ruleBuilderVersion` filter is removed. Removes the `routing-data` reference loop
  and points Process steps at sections. README notes that `/onboard` writes with no dry run by
  design (the confirmed plan plus per-write approval is the gate). QA row reset to pending static review.
- **`chiliforms-configuration` 0.1.1:** matches ChiliForms' final submit-trigger rules
  (Chili-Piper/frontend#18596). A ThirdPartyForm mapping counts as coverage only when each entry
  files the field under that same data field reference, and a single misfiling or ambiguous entry
  rules the trigger out. `options.trigger` is honoured only for `ThirdPartyForm` / `RouterLink`.

### Added
- **`chiliforms-configuration` skill (new, read-only) + paired GPT +
  `/configure-chiliforms` command.** Turns a Concierge router into a working
  [ChiliForms](https://fire.chilipiper.com/chiliforms/cjs/chiliforms.js) embed, a form
  Chili Piper generates from the router, for customers **without a form of their own**.
  It resolves the tenant's `domain`/`tenantId` via `tenant-get`, confirms that the router has
  a Chili webform or router link to generate from, and joins the fields to `data-field-list`
  for control types and URL-prefill aliases. It returns a ready-to-paste snippet with test
  steps. Customers who already have a form are pointed to the standard Concierge snippet
  (`ChiliPiper.deploy`), and ChiliForms' `attach` mode is used only on explicit request.
  It also predicts how the form will submit (ChiliForms 2.1.1+, Chili-Piper/frontend#18596): as a modal via a covering
  ThirdPartyForm mapping, full-page via a Router Link, or refused for webform-only routers, with a handoff.
  Includes a troubleshooting reference keyed on ChiliForms' own console messages.
  Router-side gaps are handed off to `concierge-router-configuration`, since this skill
  never writes.
- **`onboarding-chili-piper` skill (new, writes) + `/onboard` command.** Guided self-serve
  onboarding for a new customer: reads the account (tier, CRM, users, workspace structure),
  runs a short interview, confirms an Onboarding Plan, then builds shared assets (teams,
  meeting types and reminders, data fields, rules, distributions) sized for every motion,
  and stands up each product in turn (Concierge, Chat, Handoff, Distro, ChiliCal),
  dispatching to the configuration skills where installed. Every write sits behind the
  plan checkpoint and the client's approval prompt. No paired GPT (listed in `NO_GPT`).
- **Cursor plugin (`.cursor-plugin/plugin.json` + root `mcp.json`).** Makes this repo
  installable as a first-party [Cursor](https://cursor.com) plugin (also surfaced in the
  Grok bot plugin list), reusing the same `skills/` and `commands/` as the Claude plugin.
  The plugin points at the same hosted MCP
  (`https://fire.chilipiper.com/api/fire-edge/v1/org/mcp`) and uses the existing one-click
  OAuth flow — no JSON to paste, API key optional. Ships the official Chili Piper logo
  (`assets/chili-piper-logo.svg`) and a Cursor install path in the README, ready for
  submission to the Cursor Marketplace.
- **`concierge-router-builder` skill (new, writes) + paired GPT +
  `/build-concierge-router` command.** A guided, end-to-end builder that stands up a
  complete Concierge web-form router from scratch — teams, meeting types, rules
  (ownership / customer / segment), distributions, and the live router — via a discovery
  interview, a confirmation checkpoint, then a dependency-ordered build over
  `team-create`, `meeting-type-create`, `rule-create`, `distribution-create`, and
  `concierge-router-create`. The build is not transactional and the router publishes live,
  so it defaults to `dry_run: true` and stops for confirmation before creating anything.
  Complements the CRUD `concierge-router-configuration` skill (build-from-scratch vs edit).
  Documents the current API gap: **data fields and web-form
  mapping are UI-only** (no MCP/Edge tool to list, create, or map them) — the router can
  only reference data fields that already exist.
- **Google Gemini support guide** (`gemini/README.md`) — how to connect the Chili Piper
  MCP from Gemini CLI (`~/.gemini/settings.json`), the Google Gen AI SDK / ADK
  (`McpToolset` over streamable HTTP), and Gemini Enterprise (custom MCP data store),
  including the explicit caveat that the consumer Gemini app and Gems do not support
  custom MCP servers. Added a Gemini CLI config snippet to
  `mcp-servers/chili-piper/README.md` and a `gemini/` row to the root README index.

### Changed
- **`distro-router-configuration` 0.2.0** (SKILL + paired GPT + regenerated
  `openapi.yaml`) — **`distro-router-update` is now an overlay; the
  abort-on-unrepresentable rule is retired** (live spec v1.311.1, the DISTRO-4621
  deferral of DISTRO-4614's opaque-preserve overlay has landed for Distro). Sent routes
  are matched to the router's existing routing by `ruleId` (catch-all to catch-all) and
  only their distribution + actions swap in — app-only config (SLAs, matchers, campaign
  addition, lead-to-contact conversion, send-to-routers, duplicate-matching) is
  preserved, so **any router can be edited**; `routing.representable` is advisory only.
  Documented the sharp edges that come with it: the trigger and `routingSteps` are
  still **replaced** from what you send (empty/absent `routingSteps` **clears** them —
  read them back first, carry step `id`s); ≥1 action per route and on the catch-all is
  required to publish (`ruleId`-matched rows keep their existing actions); the overlay
  applies to the router's editable **draft** (unpublished app edits included); and a
  failed update is **not rolled back** — publish failure leaves the changes on an
  unpublished draft, re-activation failure leaves the new config published but the
  router `Inactive` (typed 422 either way). `routing` remains required on every update
  and name/description keep their CEH-11002 PATCH semantics.
- **`concierge-router-configuration` 0.1.1** (SKILL + paired GPT) — documented the
  **data-field API gap** surfaced while building `concierge-router-builder` (#65): no
  MCP/Edge tool lists, reads, creates, or maps data fields, and web-form mapping is
  UI-only, so `form`/trigger writes may only *reference* existing data fields (standard
  defaults like `PersonEmail` always valid; custom fields by their UUID from the app) —
  an unknown `dataField` fails the write with **400** (new typed-error row + preflight
  check). Also noted that `concierge-router-create` requires a **team** workspace, added
  a grammar sync note pointing at `concierge-router-builder`'s api-reference, and
  cross-linked "When to use" both ways (edit/CRUD here; guided build-from-scratch →
  `concierge-router-builder`).
- **Setup guide: API token permissions are now editable in place** (Edge release
  2026-07-21) — noted in `mcp-servers/chili-piper/README.md` § Getting your API key
  that a token's permissions can be edited without regenerating it (the token value
  doesn't change), so a missing-scope 403 no longer means minting a new key.

### Fixed
- **`meeting-type-management` 0.1.5** (SKILL + paired GPT) — reminders can no longer use the
  `MeetingBooked` ("on booking") trigger ([CEH-11814](https://floatingapps.atlassian.net/browse/CEH-11814) / [CEH-11761](https://floatingapps.atlassian.net/browse/CEH-11761),
  [edge PR #1366](https://github.com/Chili-Piper/edge-fire-service/pull/1366)). Such reminders
  were accepted but never sent. Create/update now take only `BeforeMeeting`,
  `BeforeMeetingNoResponse` or `AfterMeeting`, and `trigger.offset` is always required. Reads may
  still return `MeetingBooked` on old reminders: the skill reports them as legacy and repairs
  them by updating to a timed trigger.
- **GPT Actions specs are importable into ChatGPT again** ([CEH-11500](https://floatingapps.atlassian.net/browse/CEH-11500)).
  `generate_gpt_openapi.py` copied the long MCP tool descriptions verbatim, so every
  operation broke ChatGPT's 300-char description limit, and it emitted object schemas with no
  `properties` (`Map_String` and similar), which the importer rejects. The generator now writes
  a short description (access label + `summary` + one-line blurb + parameter names, capped at
  300 chars), adds `properties: {}` to every object schema, tags each operation with
  `x-mcp-tool`, and refuses deprecated operations. All 20 `openapi.yaml` bundles regenerated
  from the live Edge spec (v1.742.0; they were frozen at v1.230–v1.321).
- **GPT operation drift fixed.** `GPT_OPERATIONS` now uses the V2/POST replacements
  (`availability-slots-v2`, `scheduling-link-list-personal-v2`, `meeting-cancel-post`) and
  includes every action the GPT instructions name (chat transcript, personal meeting types,
  campaigns, data fields, enrichment waterfalls, distro router status, the other scheduling-link
  list types). `GPT.md` files that still used invented action names (`listWorkspaces`,
  `listRouters`, `getRoutingLogs`, `findUsers`, …) now use the real `operationId`s, and wrong
  identifier claims were corrected (`workspaceList` / `teamListPut` items use `id`;
  `distributionListPut` items are `{id, published: {...}, state}`). `user-details` no longer
  documents the `userUpdate` write (read-only skill); `distro-debugger` no longer tells the GPT
  to call `distro-router-activate`. Skill references for `scheduling-link-management` and
  `user-offboarding` now name the non-deprecated tools. Patch bump for the 14 affected
  SKILL/GPT pairs (`meeting-type-management` goes to 0.1.6, after the 0.1.5 above).
- **New CI check `validate_gpt_openapi.py`** — fails on any of the above (description length,
  object schemas without `properties`, deprecated or missing operations, `GPT.md` naming an
  action its spec does not contain).

## [1.3.0]

### Added
- **`scheduling-link-management` skill (new, writes) + paired GPT +
  `/manage-scheduling-links` command.** Lifecycle for scheduling links across all four
  admin link types — round-robin, admin one-on-one, group, ownership — via the new
  `scheduling-link-*` create/update/delete MCP tools (DISTRO-4548), plus cross-type
  audits including personal links (list-only). Dry-run first; every plan quotes the
  affected booking URL (deletes and slug changes kill it instantly). Closes #37.
- **`concierge-router-configuration` skill (new, writes) + paired GPT +
  `/configure-concierge-router` command.** CRUD for Concierge web-form routers via the
  new `concierge-router-*` MCP tools (DISTRO-4549) — routing rows, form fields, and
  branding. Always-live (no inactive state; delete kills the public form slug instantly);
  full-replace updates with a representability gate. The write complement to the
  read-only `concierge-debugger` and `routing-audit` skills. Closes #38.
- **`handoff-router-configuration` skill (new, writes) + paired GPT +
  `/configure-handoff-router` command.** CRUD for Handoff (rep-to-rep) routers via the
  new `handoff-router-*` MCP tools (DISTRO-4550). Always-live model — no Inactive state
  or activation step exists, so the skill leads every plan with a live-on-apply warning;
  full-replace updates with a representability gate; Schedule outcomes require an
  assignment (distribution or user) plus a meeting type. Closes #42.
- **`distro-router-configuration` skill (new, writes) + paired GPT +
  `/configure-distro-router` command.** Full lifecycle for Distro lead-routing routers
  via the new `distro-router-*` MCP tools (DISTRO-4551/4581) — create (starts Inactive),
  update (full-replace with representability guard), activate/deactivate (async with
  status polling), delete (Inactive-only gate). Defaults to `dry_run: true` with a
  mandatory checkpoint plus a separate activation confirmation. Closes #44.
- **`meeting-type-management` skill (new, writes) + paired GPT + `/manage-meeting-types`
  command.** Full lifecycle for team meeting types and their email/SMS reminders via the
  new `meeting-type-*` MCP tools (DISTRO-4546/4547/4560/4583) — list/get/create/update/
  delete, reminder CRUD, and attach/detach. Defaults to `dry_run: true` with a mandatory
  confirmation checkpoint; prominently separates guest-visible invite fields
  (`inviteTitle`/`inviteDescription`) from the internal `description` label
  (the DISTRO-4583 fix). Closes #34.
- **`chat-conversation-inspector` skill (new, read-only) + paired GPT + `/inspect-chats`
  command.** Inspects Chat AI conversation logs via the new `chat-logs` MCP tool
  (DISTRO-4429) — routing-outcome breakdowns (Routed/NotRouted/Abandoned), per-playbook
  abandonment ranking, full Bot/Guest transcripts, and abandonment analysis. Field names
  taken from the live Edge spec (notably: single `conversationAssigneeId`, booked
  meetings carry no `meetingId`, 0-indexed pages, `pageSize` ≤ 50). Closes #41.
- **`/debug-distro` slash-command wrapper** for the `distro-debugger` skill, matching the
  wrapper convention every other skill already had.

### Fixed
- **Registered `distro-debugger` in the catalog indexes it was missing from** —
  `skills/README.md` (skill index, at `draft` maturity), `gpts/README.md` (GPT table),
  and `docs/QA.md` (status matrix row; pending static review + live run). The skill
  shipped in #35 after the last QA pass and these entries were never backfilled.

## [1.2.0]

### Added
- **Progressive-disclosure authoring standard.** Documented the convention every skill
  follows — Anthropic's Agent Skills progressive disclosure (load only what the current
  step needs) — in `docs/methodology.md` (the principles, the loading stages, file
  budgets, the required SKILL.md shape), with `docs/SKILL.template.md` (a copy-to-start
  stage contract) and an `AGENTS.md` repo-orientation file. Linked from the README,
  `CONTRIBUTING.md`, and `skills/README.md`.

### Changed
- **Structural pass over every skill** to match the standard — each SKILL.md is now a
  lean Inputs → Process → Outputs contract with deep detail (API field names, output
  formats, procedures) split into on-demand `references/*.md` via selective section
  routing, plus a preflight audit and an explicit checkpoint. Behavior, MCP tool calls,
  and field names are unchanged; per-skill `version`s are unchanged (so SKILL↔GPT parity
  holds).
- **`validate_skill_frontmatter.py` now also checks skill structure** — fails CI on
  reference⇄frontmatter mismatch or any `references/*.md` over the 200-line load budget;
  warns (non-failing) on oversized SKILL.md files and over-long descriptions.
- Bumped the **plugin version** (`1.1.0 → 1.2.0`) so org distribution pushes this update
  to installed clients.

## [1.1.0]

### Added
- **Slash-command wrappers for all 11 skills.** Added 9 new commands
  (`/check-availability`, `/debug-concierge`, `/analyze-distribution`,
  `/analyze-no-shows`, `/org-meeting-report`, `/user-details`, `/user-meetings`,
  `/copy-user`, `/offboard-user`) alongside the existing `/inspect-meeting` and
  `/audit-routing`. Skills are model-loaded and don't surface in the `/` menu;
  these thin wrappers make every skill discoverable and runnable under `/chili…`
  (the plugin namespace) in Claude Code. The two write-action wrappers
  (`/copy-user`, `/offboard-user`) default to a dry run and confirm before applying.

## [1.0.0]

Initial public release of the official Chili Piper Skills repository (formerly the internal `gtm-clawllective` cookbook).

### Added
- **11 official skills** for the Chili Piper MCP, each with a matching ChatGPT GPT:
  meeting-inspector, no-show-analyzer, routing-audit, concierge-debugger,
  availability-inspector, org-meeting, distribution-analysis, user-details,
  user-meetings, user-copy, user-offboarding.
- `distribution-analysis` skill (new) — round-robin imbalance analysis on the public MCP.
- Claude Code **plugin + marketplace** (`chili-piper-skills`) for one-step install and auto-update.
- ChatGPT **GPT Actions** generated directly from the live Chili Piper Edge API spec.
- MCP setup guide (API key + OAuth), QA tracker (`docs/QA.md`), and org-deployment guide (`docs/org-deployment.md`).

### Fixed
- Corrected response field-name drift across all skills against the live MCP
  (e.g. `meetingStatus`/`dateTime.start`/`hostId` for meetings; `id` for
  workspaces and teams; real `concierge-logs` status values and `matchedPath`
  object; valid `availability-slots` request shape; `rule-list` workspace
  scoping; `distribution-list-put` array shape).
- Updated `user-meetings` for **DISTRO-4483** — `meeting-export-v2-put` CSV now
  includes `bookedAt` and `meetingId` columns (in production 2026-05-29).

### Changed
- **`user-copy` 0.1.4** — added optional, opt-in product-license copying via
  `user-update-licenses` (new `copy_licenses` input, default `false`). It is
  additive only — grants licenses the source has that the target lacks and never
  revokes (downgrades apply immediately and the call fails on insufficient seats).
  Licenses are read from the existing `user-find` results, surfaced in the dry-run
  plan, and confirmed after the write. Paired `gpts/user-copy/` bumped to 0.1.4
  and its `openapi.yaml` regenerated to expose `userUpdateLicenses`.
- Repurposed the repository from a community GTM cookbook to Chili Piper's
  official, first-party skills; removed community scaffolding.
- GPT Action OpenAPI specs now target the real Edge API
  (`https://fire.chilipiper.com/api/fire-edge`, Bearer auth) instead of a
  placeholder URL, and are kept in sync via CI (`check_gpt_sync.py`).

---

*Versioning: skill changes bump the skill's `SKILL.md` `version` and the paired `GPT.md` `version` (parity enforced in CI). Release tags will be cut from this changelog once the repo is public.*
