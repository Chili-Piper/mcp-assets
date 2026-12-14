# Write procedures — concierge-router-configuration

> ⚠️ **Destructive & irreversible — there is no bulk undo.** Form Scheduling (formerly Concierge) routers are
> **always-live**: there is no Inactive state or activation step, so every write below
> changes the live public form the moment it succeeds. Run these only after the dry-run
> plan is confirmed by the human (see SKILL.md § Checkpoint):
> - **`concierge-router-create`** — the router's form goes live on success.
> - **`concierge-router-update`** — live immediately. Routing is a full replace on a
>   representable router (any row not in the payload is **gone**) or an overlay patch on
>   an app-built one (untouched rows preserved) — see api-reference § Representability.
>   Every update also publishes the router's current draft, unpublished app edits included.
> - **`concierge-router-delete`** — permanently removes the router; **its public form
>   URL (slug) stops working instantly** — anything embedding or linking it breaks.

## Building routing rows

1. Parse `changes` into rows: each row = a rule (condition) → an outcome.
2. Resolve every ID from live calls — never invent:
   - rule names → `rule-list` (`filter: {workspaceId}`) → `ruleId`
   - distribution names → `distribution-list-put` (`{results: [...], total, page, pageSize}` — iterate `results`, CEH-11548; `published.name` / `id`)
   - rep names/emails → `user-find` → `userId` · meeting types → `meeting-type-list` → `meetingTypeId`
3. Every `Schedule` outcome needs **both** an `assignment` and a `meetingTypeId` — ask rather than default.
4. Optional per-row extras only when asked: `timeout: {minutes, onTimeout: Landing|Url}`, `crmActions: [ConvertLead | Notify{slackChannel?} | AddToCampaign{campaignId, memberStatus} | SalesforceUpdateFields | HubspotUpdateFields | SalesforceUpsertRecord | HubspotUpsertRecord (Form Scheduling only) | SalesforceUpdateOwnership | HubspotUpdateOwnership | SalesforceCreateEvent{relatedTo?, meetingCancellationBehavior?, guestsBehavior?} | HubspotCreateEngagement{relatedTo?, owner?, meetingCancellationBehavior?}]`, `additionalAssignments: [{type, distributionId | userId}]` (optional on update — same shape as `assignment`; supplied replaces the extra assignees after the first with exactly this list; `[]` removes all extras; omit to keep existing; resolve userIds via `user-find`, distributionIds via `distribution-list-put` — CEH-12103) — field shapes and defaults → api-reference § Write shapes. `Other{kind}` appears only on read (unmodellable node placeholder) and is rejected on write. If a row includes `ConvertLead`, warn the admin in the plan and result: it publishes and fires but does not render in the Flow Builder — they won't see it in the UI (verified 2026-07-30 → api-reference § Write shapes).
5. `catchAll` is **optional** on create and update (CEH-11358) — omitting it on create produces a router with no fallback path; on update it preserves the current catch-all. If unspecified, ask what unmatched submissions should do and state the choice in the plan.
6. Pre-routing steps (`routingSteps`, CEH-11538) only when asked: an ordered list of `{type: "Enrichment", waterfalls: [{dataField, waterfallId}], timeoutSeconds?}` (waterfalls non-empty) and/or `{type: "SpamCheck", writeSpamScoreToDataField}`. Resolve every `waterfallId` via `enrichment-waterfall-list` (match by `name`, take `id`) — never invent one; it is unvalidated on write and a stale id only fails at publish. **Full-replace semantics:** omit `routingSteps` on update to preserve the current steps; supply it to replace the whole steps dimension (`[]` clears); supplied without `routing`, it replaces only the step prefix and keeps the rows. Supplying it on a router whose steps read `Unrepresentable` is rejected 409 → api-reference § Representability.
7. Form changes: each field is `{dataField, label, required, description?, hidden?}` — `dataField` must reference a real, **already-existing** data field (no API lists or creates them: standard defaults like `PersonEmail` are always valid, custom fields need their UUID from the app, and an unknown reference fails the write with 400 → api-reference § Data fields); keep existing fields unless the human asked to change them; the field list must include `PersonEmail`. Trigger changes: `inAppButton` (`[{dataField}]`) and `routerLink` (`[{dataField, label, required?, hidden?}]`) are each writable and replace **only their own kind** — writing one never destroys the others; both must include `PersonEmail`. Branding: `{coverImage?, headingText?, language?}` — merged per sub-field (omitted sub-fields preserved).

## Create

1. Payload: `{workspaceId, name, routing}` + optional `form`/`inAppButton`/`routerLink`/`branding`/`localizations`. Supplying no trigger kind auto-generates a minimal email-only Chili webform; a `routerLink` gives the router a shareable Router Link URL.
2. `concierge-router-create` → on success the router (and its form URL) is **live**. Report the returned `slug` — since DISTRO-4626 the create response carries the derived published slug, so the booking URL comes straight back (no follow-up get needed).
3. Verify: `concierge-router-get` → rows/catch-all match the plan (`representable: true` expected for API-created routers).

## Update

1. `concierge-router-get` → read `known` (must be `true`), `routing.representable` → the routing write **mode**, and `form.representable` if a form write is planned (api-reference § Representability).
2. **Patch overlay (always, CEH-11248):** build `routing.routes` from **only** the rows to change/add (matched by `ruleId`), plus the optional `catchAll` (omit to preserve existing); mark every unlisted row "(preserved)". Within each `Schedule` row, supply only the fields to change (omit = keep existing). New rows need `assignment` + `meetingTypeId`. `representable` is advisory (see SKILL.md). Rows cannot be removed or reordered via the API — that needs the Chili Piper UI.
3. `concierge-router-update` with `{name?, routing?, form?, inAppButton?, routerLink?, branding?, localizations?}` — send only the dimensions that change (omitted dimensions are preserved). A `name` change re-derives the slug: state the new public URL in the plan.
4. Verify by re-`get`; compare to plan. After an overlay, expect changed rows to read back as written and preserved rows to keep their previous (possibly unrepresentable) outcomes.

## Delete

1. The plan shows the router's `slug` (the public URL that dies) and its current routing.
2. `concierge-router-delete` → verify with `concierge-list-routers` (gone).
3. There is no deactivate step — deletion is the only removal, and it is irreversible.

## Error handling

- `ConciergeRouterNotFound` (404) → re-resolve the router via `concierge-list-routers`; the ID was stale.
- `RouterPublishRejected` — structurally valid but publish refused; report the message and stop.
- `RouterRoutingNotRepresentable` (409) → the update supplied `routingSteps` on a router whose steps contain `Unrepresentable` (CEH-11538): drop `routingSteps` from the payload (a rows-only edit preserves the steps verbatim) or direct the human to edit the steps in the app. Rows-only routing updates stopped returning it with DISTRO-4614.
- Publish-failure `422` (`RouterPublishRejected`) — concierge-fire rolled back the update atomically; **nothing was saved and nothing went live** (no orphaned draft — WEBCC-6372, 2026-12-08). Report the publish error, fix the payload (usually a constraint violation named in the message), and retry. Verify with `concierge-router-get` to confirm the current live state.
- 403 → missing concierge scope; name the operation and the fix (Admin Center → API Keys).
- After any failure mid-apply, re-read (`concierge-router-get`) and report the actual current state — never assume.
