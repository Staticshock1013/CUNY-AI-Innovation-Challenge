# Carbon Builder and Carbon MCP

## Installed components

- **Carbon Builder skill:** `.opencode/skills/carbon-builder/`
- **Skill version:** 1.3.1
- **MCP server:** `carbon-mcp`
- **Server URL:** `https://mcp.carbondesignsystem.com/mcp`
- **OpenCode config:** `opencode.json`

The skill is project-scoped and committed with the repository so the same Carbon guidance is available to every team member.

## Authentication

Carbon MCP requires an IBMid sign-in.

If you do not have an IBMid, create one first at:

https://www.ibm.com/account/reg/us-en/signup

Then, from the project directory:

```powershell
& "$env:LOCALAPPDATA\opencode\opencode-cli.exe" mcp auth carbon-mcp
```

Alternatively, open OpenCode and use `/mcps`, select `carbon-mcp`, and complete the browser sign-in.

OAuth credentials are stored by OpenCode outside the repository. Never commit tokens, session IDs, or `.env` credentials.

## Verify installation

```powershell
& "$env:LOCALAPPDATA\opencode\opencode-cli.exe" debug skill
& "$env:LOCALAPPDATA\opencode\opencode-cli.exe" mcp list
```

Expected results:

- `carbon-builder` appears in the skill list.
- `carbon-mcp` reports `connected` after authentication.

Start a new OpenCode session after installation or authentication so the skill and MCP tools are loaded.

## Using Carbon Builder

For Carbon component, usage, or accessibility work:

1. Load the `carbon-builder` skill.
2. Use the Carbon MCP tools rather than assuming component APIs from memory.
3. Apply the resulting guidance to the existing Flask/Jinja/CSS frontend.

Available Carbon MCP tools:

- `code_search`
- `docs_search`
- `get_charts`
- `labs_search`
- `code_audit`

Carbon Builder is optimized for React and Web Components. This project remains a server-rendered Flask application; do not add a Carbon runtime dependency or convert the frontend to React solely because the skill is installed.

## Updating

Download the newest skill archive:

```text
https://raw.githubusercontent.com/carbon-design-system/carbon-mcp/main/public/skills/carbon-builder.zip
```

Replace `.opencode/skills/carbon-builder/`, then start a new OpenCode session.

The `carbon-mcp` remote URL is maintained in `opencode.json`.
