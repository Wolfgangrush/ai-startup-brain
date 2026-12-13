# AI Startup Brain — Community edition

> **A local-first legal memory brain for Indian startup founders and their counsel.** It runs in your terminal, keeps everything on your own laptop, and ships five drafting plugins for the legal stack every Indian startup builds: incorporation, founders' agreement, iSAFE, employment, and the shareholders' agreement.

**Version:** 0.1.0 · **License:** MIT · **Publisher:** [wolfgang_rush](https://github.com/Wolfgangrush) · **Cost:** ₹0

> ⚠️ **AI can make mistakes. Always verify the output.**
>
> This software produces assistive drafts and suggestions only. Every legal claim, statute reference, stamp-duty figure, filing step and deadline must be checked by a qualified professional before you sign, file, or rely on it. It does not give legal advice, and the publisher accepts no liability for output used without verification.

---

## What it is

Two things in one folder:

1. **A memory brain** (`ai-startup-brain`, Python). It reads the documents of your company (notes, drafts, board papers, chats) into a local searchable memory on your laptop, so you can ask "what did we agree on vesting?" months later and get the source back. It also runs as an MCP server, so Claude Code, Claude Desktop or any MCP client can search that memory during a conversation.
2. **Five drafting plugins** (`plugins/`). Each is a six-agent drafting pipeline (reader → format → drafter → verifier → refiner → overseer) for one family of startup documents.

| Plugin | What it drafts |
|---|---|
| [`startup-india-incorporation-drafting`](plugins/startup-india-incorporation-drafting/) | Private limited company incorporation papers: MoA, AoA, DSC/DIN steps, Section 10A commencement, 4-state stamp-duty overlay |
| [`startup-india-founders-agreement-drafting`](plugins/startup-india-founders-agreement-drafting/) | Founders' agreements: roles, equity, vesting, IP assignment, exit (Indian Contract Act, Companies Act, Copyright Act grounding) |
| [`startup-india-isafe-drafting`](plugins/startup-india-isafe-drafting/) | iSAFE instruments (CCPS structure), INR and foreign-investment routes, Section 42 private placement, FEMA valuation notes |
| [`startup-india-employment-drafting`](plugins/startup-india-employment-drafting/) | Employment contracts, offer letters with salary structure, POSH policy and Internal Committee, DPDP employee-data overlay |
| [`startup-india-sha-drafting`](plugins/startup-india-sha-drafting/) | Shareholders' agreements: entrenchment (Section 5), RoFR/RoFO, tag-along/drag-along, reserved matters, FEMA overlay |

Each plugin folder has its own `README.md` (what it covers and where each rule comes from) and `USAGE.md` (a worked example, starting from a `facts.md` you fill in).

### MCP tools

When connected as an MCP server, the brain exposes:

- **Founder IP protection** — `founder_ip_protection`, `list_ip_protections`: India + US guidance on protecting a founder's IP (trademark, copyright, patent, trade secret), with sources in [`docs/SOURCES-founder-ip-protection.md`](docs/SOURCES-founder-ip-protection.md).
- **Indian reference checks** — `india_citation_validator` (checks the shape of AIR / SCC / SCC OnLine citations), `india_court_lookup` (court hierarchy and jurisdiction).
- **Memory** — `brain_search`, `brain_status`, `brain_list_wings`, `brain_list_rooms`, the knowledge-graph tools (`brain_kg_query`, `brain_kg_add`, `brain_kg_timeline`, …) and the diary tools.

---

## Install (about 30 minutes, any laptop)

### Step 1 — Python

You need Python 3.9 or newer. Operating-system guides: [MAC_INSTALL.md](MAC_INSTALL.md) · [WINDOWS_INSTALL.md](WINDOWS_INSTALL.md) · Linux works the same as Mac.

### Step 2 — Install the brain

```bash
pip install git+https://github.com/Wolfgangrush/ai-startup-brain.git
```

### Step 3 — Choose the AI model

```bash
ai-startup-brain connect-local
```

If Ollama is not installed yet, this prints the one install command for your system (for example `brew install ollama` on a Mac); run it, then run `connect-local` again. It then downloads a Qwen3 model and writes the config, so the language model runs on your own laptop and nothing leaves it. Cloud models are optional; see [MODEL_SETUP.md](MODEL_SETUP.md) for the honest privacy table.

| Choice | Cost | Privacy |
|---|---|---|
| **Local Ollama + Qwen3** (default) | ₹0 | Nothing leaves your laptop |
| **DeepSeek API** | ~₹80–200 / month | Your prompts go to a provider outside India; read its data-use terms and turn off training |
| **Claude / Gemini API** | ~₹1,500–5,000 / month | Your prompts go to the provider; read its data-use terms for the tier you use |

### Step 4 — Feed it your company folder

```bash
ai-startup-brain init ~/my-startup        # detect rooms from your folder structure
ai-startup-brain mine ~/my-startup        # read the files into local memory
ai-startup-brain search "vesting cliff"   # find anything, with the source
ai-startup-brain wake-up                  # short context summary for the next AI session
ai-startup-brain status                   # what has been filed
```

### Step 5 (optional) — Connect it to your AI assistant

`ai-startup-brain init` writes two instruction files into your company folder: `CLAUDE.md` (read by Claude Code) and `AGENTS.md` (read by Codex and other agents). Open your assistant **inside that folder** so it reads them.

**Codex** — add the brain as an MCP server in `~/.codex/config.toml`. Use the full path to the Python that has `ai-startup-brain` installed (`which python3` inside your virtual environment):

```toml
[mcp_servers.ai-startup-brain]
command = "/full/path/to/python3"
args = ["-m", "startupbrain.mcp_server"]
```

**Claude Code:**

```bash
claude mcp add ai-startup-brain -- python3 -m startupbrain.mcp_server
```

Without MCP, any assistant can still use the brain through the terminal commands above (`ai-startup-brain search …`); `AGENTS.md` tells it to.

---

## Privacy posture

1. **Local-only state.** Memory and config live in `~/.ai-startup-brain/` on your laptop (ChromaDB + local files). The publisher runs no server and collects nothing.
2. **The package makes no cloud calls of its own.** The memory, search and MCP tools run on your machine. A cloud model is reached only through the host you choose (Claude Code, Gemini CLI and so on), under that provider's terms. `connect-local` keeps the model on your laptop too.
3. **A pseudonymisation gateway ships with it, as a library.** `startupbrain/pseudonymisation.py` replaces names and Indian identifiers (Aadhaar, PAN, GSTIN, IFSC and more) with placeholders (`sanitize`) and puts them back afterwards (`desanitize`). Its audit helper writes counts and short hashes only, never the raw personal data. It is **not** automatically in the path when you talk to a cloud model through Claude Code or Gemini CLI; put it in front of any cloud call you build yourself.

Under the DPDP Act 2023 you remain the Data Fiduciary for the personal data you put in. The gateway is a technical safeguard; it does not replace notice and consent.

### Where your data lives

```
~/.ai-startup-brain/                  ← Mac / Linux
C:\Users\YourName\.ai-startup-brain\  ← Windows
├── palace/          ← your company memory (ChromaDB)
├── config.json      ← your settings
└── people_map.json  ← optional alias list
```

Copy that folder to a USB drive or cloud drive and you have a full backup.

---

## Updating

```bash
ai-startup-brain update
```

This reinstalls the latest code from this repository. Your memory, your config and your own `CLAUDE.md` are never touched.

### Low-RAM laptops

On a fanless 8 GB Mac, three opt-in helpers keep long drafting sessions cool: `ai-startup-brain lite on` (defers `.docx` generation), `ai-startup-brain finalize <folder>` (builds the `.docx` files once at the end), and `ai-startup-brain doctor` (charger, RAM and pandoc check). Details: [docs/RUNNING_ON_LOW_RAM_MAC.md](docs/RUNNING_ON_LOW_RAM_MAC.md).

---

## Documentation

| File | What it covers |
|---|---|
| [GETTING_STARTED.md](GETTING_STARTED.md) | A plain-language 30-minute tour |
| Language guides | [Bengali](GETTING_STARTED_BENGALI.md) · [Gujarati](GETTING_STARTED_GUJARATI.md) · [Kannada](GETTING_STARTED_KANNADA.md) · [Malayalam](GETTING_STARTED_MALAYALAM.md) · [Marathi](GETTING_STARTED_MARATHI.md) · [Odia](GETTING_STARTED_ODIA.md) · [Punjabi](GETTING_STARTED_PUNJABI.md) · [Tamil](GETTING_STARTED_TAMIL.md) · [Telugu](GETTING_STARTED_TELUGU.md) |
| [MODEL_SETUP.md](MODEL_SETUP.md) | Local vs cloud models, with the privacy trade-offs |
| [NO_PII_NO_DATA.md](NO_PII_NO_DATA.md) | What this repository does and does not contain |
| [KNOWLEDGE_PROVENANCE.md](KNOWLEDGE_PROVENANCE.md) | Where every domain claim comes from |
| [SCOPE.md](SCOPE.md) | What is in v0.1 and what is not |
| [README_GEMINI.md](README_GEMINI.md) | Running it under the Gemini CLI |
| [WELCOME_QUICK_START.md](WELCOME_QUICK_START.md) | One-page quick start |
| [CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md) | How to contribute · how to report a security issue |

The language guides were written for the earlier advocate edition and are being updated; corrections from native speakers are welcome ([TRANSLATION_HELP_WANTED.md](TRANSLATION_HELP_WANTED.md)).

---

## Credits

- **Engine:** built on an MIT-licensed open-source local memory architecture; its copyright notice is kept in [LICENSE](LICENSE).
- **Publisher:** [wolfgang_rush](https://github.com/Wolfgangrush) — MIT-licensed legal-tech tools.
- **Privacy layer:** [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) (MIT), built into this package.

---

## Disclaimer

This tool helps you organise and draft. It does **not** give legal advice, does **not** replace a qualified professional, and does **not** offer or solicit any professional engagement. Statutes, stamp duty and regulatory filings change; check the current position before you rely on any output. Ships as-is, without warranty, under the MIT License.

**Issues and bugs:** https://github.com/Wolfgangrush/ai-startup-brain/issues
