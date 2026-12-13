# MCP Integration — Claude Code

## Setup

Add the brain to Claude Code as an MCP server:

```bash
claude mcp add ai-startup-brain -- python3 -m startupbrain.mcp_server
```

## Available tools (main ones)

- **brain_status** — memory stats (wings, rooms, drawer counts)
- **brain_search** — search across your company memory
- **brain_list_wings** / **brain_list_rooms** — browse what has been filed
- **founder_ip_protection** / **list_ip_protections** — India + US founder IP-protection guidance
- **india_citation_validator** / **india_court_lookup** — Indian citation-shape and court checks

## Usage in Claude Code

Once added, Claude Code can search your company memory directly during a conversation.
