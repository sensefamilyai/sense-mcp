<p align="center">
  <a href="https://getsense.ai/developer/?utm_source=github&utm_medium=referral&utm_campaign=sense-mcp"><img src="assets/banner.png" alt="Sense: your family plan in every AI tool. The official Sense MCP server for Claude, ChatGPT, Cursor and Home Assistant." width="100%"></a>
</p>

<p align="center">
  <a href="https://registry.modelcontextprotocol.io/v0/servers?search=ai.getsense"><img src="https://img.shields.io/badge/MCP%20Registry-ai.getsense%2Fsense-4d5fa8" alt="MCP Registry: ai.getsense/sense"></a>
  <a href="https://chatgpt.com/plugins/plugin_asdk_app_6acd79cbe8b88191a90ba68ba26db168"><img src="https://img.shields.io/badge/ChatGPT-plugin-1d1d1f" alt="ChatGPT plugin"></a>
  <img src="https://img.shields.io/badge/auth-OAuth%202.1-4d5fa8" alt="OAuth 2.1">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-55565b" alt="MIT license"></a>
</p>

# Sense MCP server

<p align="center">
  <a href="https://cursor.com/en/install-mcp?name=sense&config=eyJ1cmwiOiJodHRwczovL2FwaS5nZXRzZW5zZS5haS9tY3AvIn0%3D"><img src="https://cursor.com/deeplink/mcp-install-dark.svg" alt="Add Sense to Cursor" height="32"></a>
  <a href="https://vscode.dev/redirect/mcp/install?name=sense&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.getsense.ai%2Fmcp%2F%22%7D"><img src="https://img.shields.io/badge/VS_Code-Install_Sense-0098FF?style=for-the-badge&logo=visualstudiocode&logoColor=white" alt="Install Sense in VS Code" height="32"></a>
</p>

**The official MCP server for [Sense](https://getsense.ai?utm_source=github&utm_medium=referral&utm_campaign=sense-mcp), the AI family organizer.** It connects your family calendar, reminders, lists, chores, rewards, recipes and meal plans to Claude, ChatGPT, Cursor, VS Code, Home Assistant or your own scripts.

- Hosted by Sense at `https://api.getsense.ai/mcp/`, so there's nothing to install or run
- Sign in with OAuth 2.1 (PKCE). You never paste a password into a config file
- About 100 tools across the whole family plan: one calendar, every kid's chores, every list
- Read-only or read and write scopes, and you can disconnect at any time from Settings > Connected apps

> Ask Claude *"what does next week look like for the kids?"*, *"put soccer on Tuesdays at 5 for Emma until June"*, or *"add everything for tacos to the grocery list"*, and it happens in the same Sense calendar and lists the rest of the family sees on their phones and on the wall.

---

## Quick start

You need a Sense account on the Premium plan (there's a free trial). [Get Sense](https://getsense.ai/download?utm_source=github&utm_medium=referral&utm_campaign=sense-mcp).

### Claude Code

```bash
claude mcp add --transport http sense https://api.getsense.ai/mcp/
```

Then run `/mcp` inside Claude Code, pick **sense** and sign in. Add `--scope user` to make Sense available in every project.

### Claude.ai and Claude Desktop

**Customize > Connectors > + > Add custom connector**, then enter:

```
https://api.getsense.ai/mcp/apps
```

Claude opens Sense's sign-in page. Approve access and you're connected.

### ChatGPT

Sense is in the ChatGPT plugin directory: [add Sense to ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6acd79cbe8b88191a90ba68ba26db168).

### Cursor, VS Code, Windsurf and other clients

One click: [Add to Cursor](https://cursor.com/en/install-mcp?name=sense&config=eyJ1cmwiOiJodHRwczovL2FwaS5nZXRzZW5zZS5haS9tY3AvIn0%3D) or [Install in VS Code](https://vscode.dev/redirect/mcp/install?name=sense&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.getsense.ai%2Fmcp%2F%22%7D). Either opens the client with Sense filled in.

Or add a remote (streamable HTTP) server with this URL. Clients that support MCP OAuth will open the Sense sign-in page:

```json
{
  "mcpServers": {
    "sense": {
      "type": "http",
      "url": "https://api.getsense.ai/mcp/"
    }
  }
}
```

### Clients without OAuth, scripts and Home Assistant: use an API token

In the Sense app, open **Settings > Developer > API Tokens**, tap **+**, choose **Full access** or **Read only**, and copy the token (it's shown once).

```json
{
  "mcpServers": {
    "sense": {
      "type": "http",
      "url": "https://api.getsense.ai/mcp/",
      "headers": { "Authorization": "Bearer YOUR_TOKEN" }
    }
  }
}
```

```bash
claude mcp add --transport http sense https://api.getsense.ai/mcp/ \
  --header "Authorization: Bearer YOUR_TOKEN"
```

### stdio-only clients

Bridge the hosted server with [`mcp-remote`](https://www.npmjs.com/package/mcp-remote):

```json
{
  "mcpServers": {
    "sense": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://api.getsense.ai/mcp/"]
    }
  }
}
```

---

## Two endpoints

| URL | For | Tools |
|---|---|---|
| `https://api.getsense.ai/mcp/` | Claude Code, Cursor, scripts, Home Assistant | every tool (about 100) |
| `https://api.getsense.ai/mcp/apps` | Claude.ai connectors, ChatGPT and other assistant apps | 44 core family-organizer tools with full annotations and structured results |

Both accept OAuth tokens and API tokens.

## What it can do

| Area | Tools (examples) |
|---|---|
| Calendar | `get_events`, `search_events`, `create_event(s)`, `update_event`, `delete_event(s)`, `find_duplicate_events`, `import_event_from_url`, `import_calendar`, `get_calendar_feed_url` |
| Reminders | `get_reminders`, `create_reminder(s)`, `complete_reminder`, `skip_reminder`, `mute_reminder` |
| Lists and groceries | `get_lists`, `get_list_items`, `add_to_list`, `bulk_add_to_list`, `add_to_shopping_list`, `complete_list_item`, `move_list_items` |
| Chores, routines, rewards | `get_chores`, `create_chore(s)`, `complete_chore`, `create_routine`, `get_rewards`, `create_reward`, `get_allowance_balance`, `add_allowance_points` |
| Meals and recipes | `get_meal_plan`, `create_meal_plan`, `get_saved_recipes`, `import_recipe_from_url`, `get_pantry`, `update_pantry` |
| Family | `get_family_members`, `get_birthdays`, `create_birthday(s)`, `tell_family` |
| Email and memory | `get_forwarded_emails`, `get_email_extractions`, `remember`, `get_memories` |
| Polling | `get_changes`: one version token per area, so a display can check every 15 to 30 seconds for free |

Your agent can call `tools/list` for the full set with descriptions and input schemas.

## What people build with it

<table>
  <tr>
    <td width="50%"><img src="assets/tv-chores.webp" alt="A TV turns on only after the kids' chores are checked off in Sense"><br><b>No screen time until the chores are done.</b> A smart plug keeps the TV off until every chore for today is checked off.</td>
    <td width="50%"><img src="assets/receipt-printer.webp" alt="A receipt printer by the door prints tomorrow's plan from Sense"><br><b>Tomorrow's plan, printed by the door.</b> Every night at 9, a receipt printer prints tomorrow's events and chores.</td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/nfc-dog-bowl.webp" alt="An NFC tag by the dog bowl marks the feeding chore done"><br><b>Tap to finish a chore.</b> An NFC tag by the dog bowl completes "Feed Biscuit".</td>
    <td width="50%"><img src="assets/pantry-scanner.webp" alt="A barcode scanner on a pantry shelf adds an empty box to the grocery list"><br><b>Scan the empty box.</b> A barcode scanner on the pantry shelf adds it to the grocery list.</td>
  </tr>
</table>

Code for each is on [getsense.ai/developer](https://getsense.ai/developer/?utm_source=github&utm_medium=referral&utm_campaign=sense-mcp).

## Show it on a wall screen, including a Skylight

Anything your agent adds lands in the Sense family calendar. To put that calendar on a screen you already have:

- **Skylight, or any display that shows a Google or Apple calendar:** ask your agent to call `get_calendar_feed_url`, subscribe to that feed in Google Calendar or Apple Calendar, and add that calendar to the display. Events Claude creates in Sense then show up on the screen.
- **Home Assistant:** add the feed as a calendar, or call the MCP endpoint with an API token and poll `get_changes` (see [`examples/`](examples/)). Then use any calendar card, such as a week planner or Skylight-style card, on a wall tablet.
- **A spare iPad or Android tablet:** Sense Hub turns it into a family wall display with no build at all.

Skylight and Cozi don't publish an official API. Community MCP servers for them work by signing in to the private app API with your account password. Sense is an official, OAuth-based server that won't break when an app update changes the backend.

## Limits

| Limit | Value |
|---|---|
| Requests per user | 30 per minute |
| Tool calls per user | 1,000 per day (`get_changes` doesn't count) |
| Plan | Sense Premium (free trial available) |

When a limit is hit the server returns `429` with a `Retry-After` header.

## Security and privacy

- OAuth 2.1 with PKCE, dynamic client registration and client ID metadata documents. Sense is both the authorization server and the resource server
- Access tokens last one hour. Refresh tokens rotate on every use, and a reused refresh token revokes the whole grant
- `read` and `write` scopes. A read-only grant can only call read-only tools
- Disconnect any app from **Settings > Connected apps**, or delete an API token from **Settings > Developer**
- [Privacy and terms](https://getsense.ai/terms-privacy?utm_source=github&utm_medium=referral&utm_campaign=sense-mcp)

## Links

- Setup guide: [getsense.ai/developer/mcp-setup](https://getsense.ai/developer/mcp-setup?utm_source=github&utm_medium=referral&utm_campaign=sense-mcp)
- Build ideas (Home Assistant, NFC tags, receipt printers, screen-time plugs): [getsense.ai/developer/](https://getsense.ai/developer/?utm_source=github&utm_medium=referral&utm_campaign=sense-mcp)
- Help and support: [getsense.ai/contact](https://getsense.ai/contact?utm_source=github&utm_medium=referral&utm_campaign=sense-mcp)

This repository holds the public docs, registry metadata and examples for the hosted server. Issues and feature requests are welcome.
