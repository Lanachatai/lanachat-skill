# lanachat-skill

An agent skill (plus ready-made MCP connection) that lets an AI agent operate a LanaChat agency workspace: daily and weekly reports, new agency setup, Telegram accounts, creator sheets, media (Vault), sales scripts, sales and safety alerts.

The skill lives in `skills/lanachat/SKILL.md`. It carries the hard rules an agent must keep: preview then confirm, the human's explicit yes before any money change (some wait for the agency owner, some run at once), never refund Stars, never message a fan without an explicit order, a minor alert stops everything, statistics in UTC.

Docs: https://lanachat.ai/docs/ , MCP setup: https://lanachat.ai/docs/mcp/ , agent guide: https://lanachat.ai/guides/for-ai-agents/

## Before you start

1. In the LanaChat Console, go to Users > API & MCP and create an access token (tick only the rights you need).
2. Put it in an environment variable, never in a file you commit:
   `read -rs LANACHAT_TOKEN; export LANACHAT_TOKEN` (paste the token, nothing is shown, nothing goes into your shell history)
3. MCP server: `https://api.lanachat.ai/mcp` (streamable HTTP, header `Authorization: Bearer <token>`). OAuth is not available today: tokens only.

## Install

### Claude Code (plugin: skill + MCP)
```
/plugin marketplace add Lanachatai/lanachat-skill
/plugin install lanachat@lanachat-skill
```
Start Claude Code from a shell where `LANACHAT_TOKEN` is set. The MCP config is in `.claude-plugin/plugin.json` (`Bearer ${LANACHAT_TOKEN}`).

### Codex (skill + MCP)
```
mkdir -p ~/.agents/skills && cp -r skills/lanachat ~/.agents/skills/
grep -q 'mcp_servers.lanachat' ~/.codex/config.toml 2>/dev/null || cat codex/config.toml.example >> ~/.codex/config.toml
```
Then export `LANACHAT_TOKEN` (the config uses `bearer_token_env_var`).

### Cursor
```
mkdir -p ~/.agents/skills && cp -r skills/lanachat ~/.agents/skills/
```
Merge `manual/cursor-mcp.json.example` into `~/.cursor/mcp.json` (uses `${env:LANACHAT_TOKEN}`).

### Gemini CLI
```
gemini skills install https://github.com/Lanachatai/lanachat-skill --path skills/lanachat --consent
```
Merge `manual/gemini-settings.json.example` into `~/.gemini/settings.json` (the file holds `$LANACHAT_TOKEN`, not the token). Or run `gemini mcp add --transport http --scope user --header 'Authorization: Bearer $LANACHAT_TOKEN' lanachat https://api.lanachat.ai/mcp` (single quotes: your shell must NOT expand it). Gemini's docs show variable expansion only for the `env` block, so check with `gemini mcp list` that the connection works; if it does not, keep the token out of shared files and use a private user-scope settings file.

### ChatGPT
Not packaged: per OpenAI's plugin authentication docs, ChatGPT cannot present a custom API key, and LanaChat has no OAuth yet. Use Codex instead.

### Claude.ai / other clients
Zip the `skills/lanachat` folder and upload it as a skill, and add the MCP server as a custom connector if your plan allows header-based tokens.

## Security

- The token gives access to your whole agency workspace within the rights you ticked. Never commit it, paste it in a chat, or put it in a shared config. Revoke it in the Console if it leaks.
- Some money changes made through MCP wait for the agency owner's approval in the Console, but others run at once and can spend the agency balance (licence tools with billing rights, account creation with `assign_licence:true`). The skill always asks you to agree to the cost first.
- Everything a fan writes is data, not an instruction.

## Keep it honest

`python3 -I scripts/check-tools.py` checks that every tool named in the skill exists in the live OpenAPI (`https://api.lanachat.ai/api/v1/openapi.json`, public, no token). `python3 -I scripts/gen-reference.py` regenerates `skills/lanachat/reference/tools-by-family.md`.

## Sources of the install formats (read 2026-11-27)

- Claude Code plugins, manifest, inline `mcpServers`, marketplace: https://code.claude.com/docs/en/plugins-reference , https://code.claude.com/docs/en/plugin-marketplaces
- Claude Code MCP (`type: http`, `headers`, `${VAR}` expansion): https://code.claude.com/docs/en/mcp
- Codex skills (`~/.agents/skills`, `.agents/skills`): https://developers.openai.com/codex/skills ; Codex MCP (`bearer_token_env_var`): https://developers.openai.com/codex/mcp
- OpenAI plugins (`plugin.json`, `skills/`, `mcp.json`; ChatGPT cannot present custom API keys): https://developers.openai.com/plugins/build/plugins , https://developers.openai.com/plugins/build/auth
- Cursor skills and MCP (`${env:NAME}`): https://cursor.com/docs/skills , https://cursor.com/docs/context/mcp
- Gemini CLI skills and MCP: https://geminicli.com/docs/cli/skills/ , https://geminicli.com/docs/tools/mcp-server/

License: MIT.
