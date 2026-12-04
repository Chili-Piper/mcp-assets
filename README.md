# Chili Piper Skills

**Official, first-party Skills and ChatGPT GPTs for the [Chili Piper](https://chilipiper.com) MCP server.**

Maintained by Chili Piper. These are ready-to-use AI specialists — meeting diagnostics, routing audits, user onboarding/offboarding, no-show analysis, and more — that run against your own Chili Piper account through the official Chili Piper MCP.

**Two pieces, one workflow.** The [Chili Piper MCP](mcp-servers/chili-piper/) is the *connection* into your account — set it up once. **Skills** are the vetted *recipes* that use it well. Connect the MCP, install the skills, then just ask.

> 📚 **On the Help Center:** [How do I connect Chili Piper via MCP?](https://help.chilipiper.com/hc/en-us/articles/50430350863635-How-do-I-connect-Chili-Piper-via-MCP) — plus the companion **Chili Piper Skills (AI recipes)** article *(publishing soon)*.

> **Sponsored and maintained by Chili Piper.** This repository lives under the verified [`Chili-Piper`](https://github.com/Chili-Piper) GitHub organization.

> 💻 **Also available as a CLI:** [`chili-piper-cli`](https://github.com/Chili-Piper/homebrew-tap) is a command-line client for the same Chili Piper API — a good fit for shell scripts, CI pipelines, and power users who prefer a terminal. Install with `brew install chili-piper/tap/chili-piper-cli` (macOS/Linux) or Scoop (Windows).

---

## What's in here

| Folder | What it is |
|--------|----------|
| [`skills/`](plugins/chili-piper-skills/skills/) | **Agent Skills for Claude and OpenAI Codex** — drop-in specialists that call the Chili Piper MCP. One job each, done well. |
| [`gpts/`](gpts/) | **ChatGPT Custom GPTs** — the ChatGPT equivalent of each skill, with a GPT Actions schema. |
| [`mcp-servers/chili-piper/`](mcp-servers/chili-piper/) | **MCP setup guide** — connect the Chili Piper MCP via API key or OAuth. |
| [`gemini/`](gemini/) | **Google Gemini guide** — connect via Gemini CLI, Gen AI SDK / ADK, or Gemini Enterprise. |
| [`plugins/chili-piper-skills/`](plugins/chili-piper-skills/) · [`.claude-plugin/`](.claude-plugin/) · [`.cursor-plugin/`](.cursor-plugin/) | **Plugin manifests** — the Claude and Cursor plugins that bundle the MCP with these skills and commands. |
| [`docs/`](docs/) | Authoring methodology, QA status tracker, org-level deployment guide, and the [website snippet for guests' AI agents](docs/website-snippet.md). |

A **Skill** is a small, self-contained instruction set that teaches an AI agent how to do one Chili Piper task correctly — which MCP tools to call, in what order, and how to format the result. The same Agent Skills format works in Claude and OpenAI Codex. A **GPT** is a separate Custom GPT packaging of the capability for ChatGPT.

Every skill is built on **[progressive disclosure](docs/methodology.md)** (Anthropic's Agent Skills convention), so an agent loads only the slice of a skill the current step needs.

### Available skills

| Skill | What it does | Read-only? |
|-------|-------------|:---:|
| [meeting-inspector](plugins/chili-piper-skills/skills/meeting-inspector/) | Deep-dive a single meeting — booking trigger, routing path, rep assignment, outcome | ✅ |
| [no-show-analyzer](plugins/chili-piper-skills/skills/no-show-analyzer/) | Analyze no-show patterns by trigger, route, rep, or workspace | ✅ |
| [routing-audit](plugins/chili-piper-skills/skills/routing-audit/) | Audit all concierge routers for coverage gaps and stale rules | ✅ |
| [distribution-analysis](plugins/chili-piper-skills/skills/distribution-analysis/) | Analyze a round-robin distribution — meeting counts by rep, imbalance vs. weights, skew, cancellations | ✅ |
| [availability-inspector](plugins/chili-piper-skills/skills/availability-inspector/) | Diagnose why a rep or team shows no available slots | ✅ |
| [concierge-debugger](plugins/chili-piper-skills/skills/concierge-debugger/) | Trace why a specific lead didn't book | ✅ |
| [concierge-router-builder](plugins/chili-piper-skills/skills/concierge-router-builder/) | Build a complete Form Scheduling (formerly Concierge) web-form router through a guided discovery and confirmation workflow | ⚠️ writes |
| [onboarding-chili-piper](plugins/chili-piper-skills/skills/onboarding-chili-piper/) | Guided self-serve onboarding: reads the account, interviews the customer, agrees a plan, then builds the routing and scheduling baseline across products | ⚠️ writes |
| [distro-debugger](plugins/chili-piper-skills/skills/distro-debugger/) | Debug why a CRM record was (or wasn't) routed through a distribution — rule stage by rule stage | ✅ |
| [chat-conversation-inspector](plugins/chili-piper-skills/skills/chat-conversation-inspector/) | Inspect Site Concierge (formerly Chat AI) conversation logs — routing outcomes, transcripts, abandonment analysis | ✅ |
| [org-meeting](plugins/chili-piper-skills/skills/org-meeting/) | Org-wide meeting volume and health snapshot | ✅ |
| [user-details](plugins/chili-piper-skills/skills/user-details/) | Full profile for any Chili Piper user | ✅ |
| [user-meetings](plugins/chili-piper-skills/skills/user-meetings/) | Rep-level meeting volume and health metrics | ✅ |
| [user-copy](plugins/chili-piper-skills/skills/user-copy/) | Copy a user's workspace/team memberships to another user | ⚠️ writes |
| [user-offboarding](plugins/chili-piper-skills/skills/user-offboarding/) | Safely remove a departing rep, with an audit trail | ⚠️ writes |
| [meeting-type-management](plugins/chili-piper-skills/skills/meeting-type-management/) | Manage team meeting types and their reminders — durations, invite text, booking limits | ⚠️ writes |
| [distro-router-configuration](plugins/chili-piper-skills/skills/distro-router-configuration/) | Manage Lead Routing (formerly Distro) lead-routing routers — create, update, activate/deactivate, delete | ⚠️ writes |
| [handoff-router-configuration](plugins/chili-piper-skills/skills/handoff-router-configuration/) | Manage Handoff routers — rep-to-rep handoff routing rules and meeting types | ⚠️ writes |
| [concierge-router-configuration](plugins/chili-piper-skills/skills/concierge-router-configuration/) | Manage Form Scheduling routers — web-form routing rules, forms, and branding | ⚠️ writes |
| [scheduling-link-management](plugins/chili-piper-skills/skills/scheduling-link-management/) | Manage scheduling links — round-robin, admin one-on-one, group, ownership | ⚠️ writes |
| [chiliforms-configuration](plugins/chili-piper-skills/skills/chiliforms-configuration/) | Generate a ChiliForms embed (a Chili Piper–built web form) for a customer without a form of their own, as a ready-to-paste snippet | ✅ |
| [chili-piper-guest](plugins/chili-piper-skills/skills/chili-piper-guest/) | For a **guest's** AI agent: everything a guest can do with a Chili Piper customer — book a meeting from any router, personal or team link (with meeting type and location choice), ask the company a question, view, reschedule, cancel or add to a calendar a booked meeting — via the public guest MCP or plain HTTPS; no account | ⚠️ books/changes one meeting |

See [`skills/README.md`](plugins/chili-piper-skills/skills/README.md) for the full index with QA/maturity status, and [`gpts/README.md`](gpts/README.md) for the ChatGPT versions.

---

## Get started

### 1. Connect the Chili Piper MCP

Every skill talks to your Chili Piper account through the official MCP server. Set it up once — **API key** or **OAuth** — following [`mcp-servers/chili-piper/README.md`](mcp-servers/chili-piper/README.md).

### 2. Install the skills — pick your surface

**Option A — Claude Desktop or claude.ai (plugin, easiest — no terminal):**

Install the whole plugin (every skill + the Chili Piper MCP config) right inside Claude:

1. Open **Customize → Plugins** (or **Connectors**), click **＋** next to **Personal plugins** → **Create plugin → Add marketplace**.
2. Paste `https://github.com/Chili-Piper/mcp-assets` and click **Sync**.
3. Go to the **Directory → Plugins** (the **Personal** tab), open the **mcp-assets** marketplace, and click **＋** on **Chili Piper Skills** to install.

> **Admins:** add it under **Organization plugins** instead to make it available to your whole org in one step — see [Deploy for your whole team](#deploy-for-your-whole-team).

**Option B — Claude Code CLI (plugin):**

In the standalone Claude Code terminal CLI:

```
/plugin marketplace add https://github.com/Chili-Piper/mcp-assets
/plugin install chili-piper-skills@chili-piper-skills
```

> Both the marketplace and plugin are named **`chili-piper-skills`** (the ref is `plugin-name@marketplace-name`); or run `/plugin` and pick it from the **Marketplaces** menu. `/plugin` is CLI-only — on Desktop/web use Option A.
>
> **See a `git@github.com: Permission denied` / SSH error?** No key is needed for this public repo — tell git to use HTTPS and retry:
> ```
> git config --global url."https://github.com/".insteadOf "git@github.com:"
> ```

Options A and B install the full plugin (skills + slash commands + MCP config) and keep it updated — see [Staying up to date](#staying-up-to-date).

**Option C — Just one skill (upload a single `.zip`):**

Want only one skill, or to push a single skill as an **Organization skill**? Download it from the [latest release](https://github.com/Chili-Piper/mcp-assets/releases/latest) (e.g. [`meeting-inspector.zip`](https://github.com/Chili-Piper/mcp-assets/releases/latest/download/meeting-inspector.zip)) and upload it via **Customize → Skills → ＋** (added as a Personal skill; admins can choose **Organization** + **Share**).

**Option D — OpenAI Codex (standalone skills):**

First connect the Chili Piper MCP as a plugin by following the [ChatGPT/Codex setup in the Help Center](https://help.chilipiper.com/hc/en-us/articles/50430350863635-How-do-I-connect-Chili-Piper-via-MCP#connect-chatgpt). Then ask Codex:

```
$skill-installer install every skill from https://github.com/Chili-Piper/mcp-assets/tree/main/skills
```

Start a new Codex task after installation. Codex can select a matching skill automatically, or you can invoke one explicitly:

```
$meeting-inspector <meeting-id>
```

This installs the skills for the current user. The installer will not overwrite an existing skill folder; to update, remove the old installed copy first or maintain a Git clone and symlink its skill folders.

**Option E — ChatGPT:**

Connect the Chili Piper MCP as a plugin using the [Help Center instructions](https://help.chilipiper.com/hc/en-us/articles/50430350863635-How-do-I-connect-Chili-Piper-via-MCP#connect-chatgpt). If you prefer a dedicated Custom GPT with predefined conversation starters, deploy the matching GPT from [`gpts/`](gpts/README.md).

**Option F — Cursor (plugin):**

This repo ships a Cursor plugin (`.cursor-plugin/plugin.json` + a root `mcp.json`) that bundles the Chili Piper MCP with the same `plugins/chili-piper-skills/skills/` and `plugins/chili-piper-skills/commands/`.

- **From the Marketplace:** open **Cursor → Settings → Plugins** (or the Marketplace) and search **"chili piper"**, then install. It's also discoverable from the Grok bot plugin list.
- **Local / pre-release:** copy this repo into `~/.cursor/plugins/local/chili-piper`, reload Cursor, then install and log in.

On first use Cursor runs the same one-click **OAuth** login the Chili Piper MCP already supports — no JSON to paste and no API key to manage. Prefer an API key instead? Follow [`mcp-servers/chili-piper/README.md`](mcp-servers/chili-piper/README.md).

### 3. Run a skill

In Claude Code:

```
/inspect-meeting guest@example.com
/audit-routing "APAC Sales"
```

Or just ask in natural language — the agent loads the matching skill automatically.

Every skill also has a slash-command wrapper, so they all surface when you type `/chili…` (the plugin namespace). Type `/` to browse:

| Command | Skill |
|---|---|
| `/inspect-meeting` | meeting-inspector |
| `/audit-routing` | routing-audit |
| `/check-availability` | availability-inspector |
| `/debug-concierge` | concierge-debugger |
| `/debug-distro` | distro-debugger |
| `/inspect-chats` | chat-conversation-inspector |
| `/analyze-distribution` | distribution-analysis |
| `/analyze-no-shows` | no-show-analyzer |
| `/org-meeting-report` | org-meeting |
| `/user-details` | user-details |
| `/user-meetings` | user-meetings |
| `/copy-user` | user-copy |
| `/offboard-user` | user-offboarding |
| `/manage-meeting-types` | meeting-type-management |
| `/configure-distro-router` | distro-router-configuration |
| `/configure-handoff-router` | handoff-router-configuration |
| `/configure-concierge-router` | concierge-router-configuration |
| `/manage-scheduling-links` | scheduling-link-management |
| `/configure-chiliforms` | chiliforms-configuration |
| `/build-concierge-router` | concierge-router-builder |
| `/onboard` | onboarding-chili-piper |

`/copy-user`, `/offboard-user`, `/manage-meeting-types`, `/configure-distro-router`, `/configure-handoff-router`, `/configure-concierge-router`, `/manage-scheduling-links`, and `/build-concierge-router` write to Chili Piper — they default to a dry run and confirm before applying. `/onboard` also writes, by design with no dry run: an onboarding session exists to build, so nothing is created until the customer confirms the plan, and every write then goes through the client's approval prompt.

---

## Deploy for your whole team

A single admin can roll these skills out to an entire team or org so everyone gets the same vetted specialists — and for a first-party set like this, org-wide is often the right call.

**Easiest (Claude Desktop / claude.ai):** add the marketplace under **Organization plugins** (Customize → **Organization plugins → ＋ → Create plugin → Add marketplace** → `https://github.com/Chili-Piper/mcp-assets` → **Sync**). It then shows up for everyone in your org's **Directory → Your organization** tab.

For Claude Code (settings.json), managed/enterprise rollout, and the private-fork option, see [`docs/org-deployment.md`](docs/org-deployment.md).

---

## Staying up to date

We actively improve these skills, fix correctness issues, and add new ones. To stay current:

- **Claude Desktop / claude.ai (plugin):** the plugin updates from the marketplace automatically; if needed, re-open **Add marketplace** and **Sync** to refresh.
- **Claude Code plugin:** run `/plugin update chili-piper-skills@chili-piper-skills` (or enable auto-update).
- **Single skill installed via `.zip`:** re-download from the [latest release](https://github.com/Chili-Piper/mcp-assets/releases/latest) and re-upload in Customize → Skills.
- **Manual install:** `git pull`, or re-download the skill folder.
- **Watch releases:** click **Watch → Custom → Releases** on this repo to be notified of every versioned update.
- **Changelog:** every release is logged in [`CHANGELOG.md`](CHANGELOG.md).
- **Discussions:** announcements and Q&A live in GitHub Discussions.

Each skill carries a `version` in its frontmatter and a maturity level (`draft` / `tested` / `verified`) so you always know how battle-tested it is.

---

## Troubleshooting

### Agent reports a tool as "not found" or can't call it (Claude Code, Cursor, Windsurf, Cline)

**Symptom:** The agent says something like "I can't find the `concierge-router-create` tool" or refuses to call a tool it should have access to — even though the MCP is connected and the skill is installed.

**Cause:** The Chili Piper MCP server uses **progressive tool disclosure** by default for known AI clients (Claude Code, Claude Desktop, Cursor, Windsurf, Cline, Continue). Instead of returning every tool's full input schema in `tools/list` — which would be hundreds of thousands of tokens across 100+ tools — the listing returns a compact stub for each tool. The full schema must be fetched on demand.

Write tools tend to have the largest schemas. `concierge-router-create` in particular is ~78 KB (~26 k tokens), so an agent that skips loading its schema genuinely cannot construct a valid call.

**Fix — fetch the schema first:**

```
describe-tools(names: ["concierge-router-create"])
```

Or fetch several at once before starting a workflow:

```
describe-tools(names: ["concierge-router-create", "concierge-router-update", "rule-list"])
```

Skills in this repository handle this automatically — the skill instructions tell the agent to call `describe-tools` as part of its setup. If you're calling tools directly without a skill, add this step manually before the first tool call.

**Alternative — revert to the legacy full-schema listing:**

Pass `X-MCP-Tool-Schemas: full` as a request header in your MCP client configuration. This sends every tool's complete schema in every `tools/list` response (the behaviour before 2026-09-01). Note the token overhead is substantial on a 100+ tool server — `concierge-router-create` alone adds ~26 k tokens per call.

**Not affected:** ChatGPT Custom GPTs (they use `openapi.yaml` directly, not `tools/list`) and any MCP client not in the progressive-disclosure allowlist — those receive the full schema listing unchanged.

---

## Data & security

This repository contains **zero customer data** — skills are instructions only. Your data stays in your Chili Piper account and is accessed live via the MCP using your own credentials. See [SECURITY.md](SECURITY.md).

---

## Contributing & support

Found a bug or want a new skill? Open an [issue](https://github.com/Chili-Piper/mcp-assets/issues). For product/security questions see [SECURITY.md](SECURITY.md).

**License:** MIT for code · CC-BY 4.0 for content — see [LICENSE](LICENSE).

---

*Official Chili Piper Skills. The MCP is the door into your Chili Piper account — these skills are the playbook for using it well.*
