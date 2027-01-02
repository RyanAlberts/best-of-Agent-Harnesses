#!/usr/bin/env python3
"""Generator for best-of-Agent-Harnesses projects.yaml and README.md.

All project data is defined here as structured Python. Running this script
produces both files deterministically.
"""

import re
from pathlib import Path
from dataclasses import dataclass, field

REPO_ROOT = Path(__file__).resolve().parent.parent


@dataclass
class Project:
    name: str
    github_id: str
    description: str
    axis: str
    oss: str = "✅"
    labels: list = field(default_factory=list)
    link_name: str = ""  # If set, override display name in link
    extra_tags: list = field(default_factory=list)  # manual tag overrides/additions

    @property
    def display_name(self) -> str:
        return self.link_name or self.name

    @property
    def tags(self) -> list:
        return auto_tag(self)


# Canonical tag vocabulary, ordered by discriminative value (most useful first).
# Tags are auto-derived from each project's description + axis + labels via the
# patterns below. Add to extra_tags=[...] on a Project to force a tag in.
TAG_RULES: "list[tuple[str, list[str]]]" = [
    ("mcp",            [r"\bMCP\b", r"Model Context Protocol", r"MCPs"]),
    ("memory",         [r"\bmemory\b", r"session(?:\s+bridging|s| capture)", r"persist(?:ent|ence)", r"long-horizon", r"stateful"]),
    ("multi-agent",    [r"multi[- ]agent", r"\bcrew\b", r"\bswarm\b", r"\bsquad\b", r"sub[- ]?agent", r"\bhandoffs?\b", r"group chat"]),
    ("evals",          [r"\beval(?:s|uation)?\b", r"benchmark", r"SWE-bench", r"scor(?:e|ing)", r"trace reasoning", r"judges?\b"]),
    ("voice",          [r"\bvoice\b"]),
    ("vision",         [r"\bvision\b", r"screenshots?", r"\bLMM[Ss]?\b", r"GPT-4V", r"\bmultimodal\b"]),
    ("browser",        [r"\bbrowser\b", r"Playwright", r"[Pp]uppeteer", r"headless"]),
    ("sandbox",        [r"sandbox", r"\bDocker(?:ized)?\b", r"\bE2B\b", r"Firecracker", r"isolat(?:ed|ion)"]),
    ("low-code",       [r"low-code", r"drag[- ]?drop", r"visual (?:DAG|workflow|bot|builder)", r"no-code", r"\bDAG\b"]),
    ("rag",            [r"\bRAG\b", r"retrieval[- ](?:augmented|first)", r"hybrid search", r"knowledge graph"]),
    ("tool-discovery", [r"tool (?:discovery|retrieval|routing|search)", r"on-demand tool", r"semantic routing"]),
    ("training",       [r"\btraining\b", r"\bRL\b", r"reinforcement", r"rollout", r"train (?:agents|policies)"]),
    ("workflow",       [r"\bworkflow\b", r"state[- ]machine", r"checkpointing", r"durable exec", r"graphs?\b"]),
    ("typed",          [r"type-safe", r"\bPydantic\b", r"TypeScript-first", r"decorators? for tools"]),
    ("local",          [r"self-hosted", r"\bOllama\b", r"on-prem", r"run (?:locally|on your laptop)"]),
    ("provider-agnostic", [r"provider[- ]agnostic", r"multi-provider", r"100\+ (?:LLMs|models)", r"any LLM", r"swap OpenAI vs Anthropic"]),
    ("cli",            [r"\bCLI\b", r"\bterminal\b"]),
    ("ide",            [r"\bIDE\b", r"VS Code", r"\bCursor\b", r"JetBrains"]),
    ("tui",            [r"\bTUI\b", r"Bubble Tea"]),
    ("rust",           [r"\bRust\b"]),
    ("python",         [r"\bPython\b"]),
    ("typescript",     [r"TypeScript", r"\bNode(?:[/.]js|/TS)?\b", r"\bTS\b"]),
]

# Languages we also infer from the `labels` field on each Project.
LABEL_TO_TAG = {"python": "python", "javascript": "typescript"}

# Cap visible chips per row so descriptions stay scannable.
MAX_TAG_CHIPS = 5


def auto_tag(p: "Project") -> list:
    """Derive sorted canonical tags for a project from its description, axis,
    manual extras, and language labels.  TAG_RULES order is preserved so the
    most discriminative tags render first; language tags trail.
    """
    text = f"{p.description}  {p.axis}"
    matched: list = []
    seen: set = set()
    for tag, patterns in TAG_RULES:
        if any(re.search(pat, text) for pat in patterns):
            if tag not in seen:
                matched.append(tag)
                seen.add(tag)
    for lbl in p.labels:
        t = LABEL_TO_TAG.get(lbl)
        if t and t not in seen:
            matched.append(t)
            seen.add(t)
    for t in p.extra_tags:
        if t not in seen:
            matched.append(t)
            seen.add(t)
    return matched


def tag_chips_md(tags: list) -> str:
    """Render a project's tag list as small inline chips, capped at MAX_TAG_CHIPS."""
    if not tags:
        return ""
    shown = tags[:MAX_TAG_CHIPS]
    return " <sup>" + " · ".join(f"`{t}`" for t in shown) + "</sup>"


def slug(s: str) -> str:
    """Lowercase a heading and convert to a GitHub-style anchor slug."""
    s = s.lower()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s


# OSS markers:
# "✅"            standard OSS (MIT/Apache/BSD/GPL/MPL/CC0/AGPL)
# "⚠️ Fair-code"  n8n-style sustainable-use / commercial restrictions
# "⚠️ Elastic-2.0" mastra etc.
# "⚠️ BSL"       business source license
# "❓"           no license file

CATEGORIES = [
    ("progressive-disclosure", "Progressive disclosure harnesses",
     "Formats, runtimes, and patterns that reveal context, tools, or instructions in layers—index first, details on demand—to control tokens and improve agent focus (the \"map, not encyclopedia\" principle)."),
    ("coding-agent-products", "Coding agent products (IDEs, CLIs, full suites)",
     "Turnkey coding agents you install and run: IDE extensions, terminal CLIs, Dockerized workspaces. Each entry notes which part is the harness (the agent loop, tool wiring, approval model) versus the UI shell (VS Code extension, TUI, browser client)."),
    ("coding-harness-configs", "Coding harness configs and SDKs",
     "Skill packs, slash-command libraries, meta-prompting frameworks, and official SDKs that give you the harness (the agent loop, planning, memory, hooks) without bundling a specific IDE or CLI shell."),
    ("personal-agent-runtimes", "Personal agent runtimes",
     "Always-on, self-hosted agents you run as a daemon and talk to from chat apps: gateway runtimes, second brains, and self-improving assistants. The agent as a product you operate, not a library you build with."),
    ("frameworks", "Frameworks",
     "General-purpose agent and LLM application frameworks (the app layer, not harnesses per se)."),
    ("multi-agent", "Multi-agent and orchestration",
     "Harnesses and patterns for multi-agent coordination and handoffs."),
    ("plugins-mcp-cli", "Plugins, MCPs, CLI tools",
     "IDE plugins, concrete MCP servers, and CLI tools that give agents tools and context."),
    ("memory", "Memory and state",
     "Persistent memory layers that give agents recall across turns and sessions: knowledge graphs, vector stores, and session-capture tools that survive a restart. The state a harness needs but rarely ships with."),
    ("evaluation", "Evaluation and benchmarking harnesses",
     "Agentic eval systems, reasoning benchmarks, and open agent benchmarks."),
    ("observability", "Observability and eval-ops",
     "Tracing, monitoring, and production evaluation for live agent runs: capture every step, tool call, and token, then score and debug in the loop. Distinct from the fixed-task benchmarks above—this is what you run against your own traffic."),
    ("research-task", "Research and task-specific harnesses",
     "Deep research, document QA, and domain-specific agent loops."),
    ("libraries-sdks", "Libraries and SDKs",
     "Lightweight runtimes, tool loops, and provider-agnostic harness primitives."),
]

PROJECTS: dict[str, list[Project]] = {
    "progressive-disclosure": [
        Project("agents.md", "agentsmd/agents.md",
                "Open format for repo-scoped agent briefings; nested AGENTS.md files scope instructions per directory, so agents get a map of what exists and load only what's relevant. Read by 20+ tools including Codex, Cursor, and Copilot.",
                "super simple (format only)", labels=["javascript"]),
        Project("awesome-cursorrules", "PatrickJS/awesome-cursorrules",
                "Curated .cursorrules and skills that leverage Cursor's index-then-load model; the canonical collection for rules-as-progressive-disclosure in the IDE.",
                "super simple (content bundle)"),
        Project("MCP-Zero", "xfey/MCP-Zero",
                "Active tool discovery for autonomous agents: model requests tools by requirement; hierarchical semantic routing over 308 servers / 2,797 tools with ~98% token reduction (APIBank).",
                "complex (3k tools, full routing)"),
        Project("langgraph-bigtool", "langchain-ai/langgraph-bigtool",
                "Build LangGraph agents with large tool sets; retrieval and on-demand tool loading so agents scale beyond context without stuffing every schema upfront.",
                "slightly complex (large tool sets)", labels=["python"]),
        Project("spring-ai-tool-search-tool", "spring-ai-community/spring-ai-tool-search-tool",
                "Dynamic tool discovery for Spring AI: model gets a search tool first, then pulls definitions for relevant tools; 34–64% token reduction across providers.",
                "mostly simple (search-then-load)"),
        Project("ToolGen", "Reason-Wang/ToolGen",
                "ICLR 2025: unified tool retrieval and calling via generation; 47k+ tools without context stuffing—retrieval and invocation in one generative step.",
                "complex (47k+ tools)", oss="❓", labels=["python"]),
        Project("ToolRAG", "antl3x/ToolRAG",
                "Semantic tool retrieval for LLMs; serves only the tools the user query demands (MCP-compatible), unlimited tool sets with zero context penalty.",
                "mostly simple (query-driven retrieval)"),
        Project("context-mode", "mksglu/context-mode",
                "Context-window optimization layer that sandboxes tool output before it reaches the model (claimed 98% reduction) and persists session memory across 17 agent platforms via MCP and hooks—progressive disclosure applied to tool results, not just instructions.",
                "mostly simple (output sandboxing, cross-platform)", oss="⚠️ Elastic-2.0"),
        Project("Headroom", "headroomlabs-ai/headroom",
                "Compresses tool outputs, logs, files, and RAG chunks with content-aware compressors before they reach the model—claimed 20% fewer tokens for coding agents and 60–95% fewer for JSON, same answers. Ships as a library, HTTP proxy, or MCP server, so it drops in front of whatever harness you already run.",
                "mostly simple (compression library/proxy/MCP server)"),
    ],
    "coding-agent-products": [
        Project("Prime Agent", "PrimeIntellect-ai/prime-agent",
                "Prime Intellect's self-improving coding and research agent. The **harness** is a recursive language model loop (context as a variable, sub-agents as function calls inside a persistent IPython REPL) plus a Continual Harness that lets the agent create, read, update, and delete its own prompts, skills, memory, and sub-agents mid-run; daemon-backed sessions survive a closed terminal, and autonomous mode runs on turn, token, and time budgets. 95.5% on ARC-AGI-3 with Opus 5; the terminal UI is the shell.",
                "slightly complex (terminal agent, daemon sessions, RLM + Continual Harness)", labels=["javascript"]),
        Project("oh-my-pi", "can1357/oh-my-pi",
                "Terminal coding agent (fork of Pi) that wires the IDE into the **harness**: hash-anchored edits, a 32-tool loop tuned per-model, LSP rename/references/diagnostics on every write, a real DAP debugger (lldb/dlv/debugpy), long-lived Python + Bun execution kernels that call back into the agent's tools, browser control, and 40+ providers (Claude/OpenAI/Gemini/local). ~55k-line Rust core.",
                "slightly complex (terminal agent, LSP/DAP, multi-provider)", labels=["rust"]),
        Project("pi", "earendil-works/pi",
                "The upstream AI agent toolkit behind this list's oh-my-pi fork: a unified multi-provider LLM API, agent loop, and TUI shell providing the **harness** that oh-my-pi's Rust rewrite builds on.",
                "slightly complex (multi-provider agent loop, TUI)", oss="❓"),
        Project("AgentBox", "madarco/agentbox",
                "Runs multiple coding agents in parallel, each in its own sandboxed VM, locally or in the cloud, from one command. The **harness** contribution is the VM-per-agent isolation and fleet fan-out layer; whichever agent runs inside owns the loop.",
                "slightly complex (VM-per-agent sandbox, parallel fan-out)", labels=["javascript"]),
        Project("intentic", "intentic/intentic",
                "Self-hosted workspace that runs each coding agent (Claude Code, Codex, Grok, Kimi Code, Antigravity, or any ACP agent through a bridge) in its own Docker container and git worktree, and keeps runs going after the browser closes. The **harness** contribution is the layer around the agent: a plan approval and a per-hunk diff review before a change lands, per-agent MCP servers, and automations that start an agent on a schedule, webhook, or event; whichever agent runs inside owns the loop.",
                "slightly complex (container-per-agent workspace, plan + per-hunk review gates)"),
        Project("Proliferate", "proliferate-ai/proliferate",
                "Open-source AI IDE for Claude Code, Codex, OpenCode, and more. The **harness** contribution is the workspace/session orchestration layer: run multiple coding agents in parallel, locally or in the cloud, with isolated workspaces, reusable workflows, and shared team context.",
                "complex (multi-agent workspace orchestration — product suite)", labels=["javascript"]),
        Project("Cline", "cline/cline",
                "VS Code extension whose **harness** is a plan-then-act loop with per-step human approval and cost transparency; the VS Code integration is the UI shell. Open-source counterweight to Cursor.",
                "slightly complex (plan-then-act, approval gates)", labels=["javascript"]),
        Project("Roo-Code", "RooCodeInc/Roo-Code",
                "VS Code/Cursor extension in the Cline lineage. The **harness** is the approval-gated agent with custom modes and a strong MCP story; the IDE is the UI. Popular community fork when you want that workflow without the upstream extension.",
                "slightly complex (IDE extension, MCP-first)", labels=["javascript"], link_name="Roo Code"),
        Project("Codex", "openai/codex",
                "OpenAI's terminal coding agent. The **harness** is the sandboxed tool-call loop with multi-provider support; the CLI is the shell. Reference implementation for \"official CLI that ships code.\"",
                "slightly complex (reference CLI, sandboxed)"),
        Project("Gemini CLI", "google-gemini/gemini-cli",
                "Google's first-party terminal agent for Gemini. The **harness** is the plugin/MCP tool-call loop; the terminal is the shell—Google's parallel to Claude Code / Codex, not just an API.",
                "slightly complex (official CLI, plugins, MCP)", labels=["javascript"]),
        Project("crush", "charmbracelet/crush",
                "Charm's terminal coding agent (Charm's fork of the original OpenCode). The **harness** is the tool-calling loop with session persistence; the Bubble Tea TUI is the shell.",
                "slightly complex (terminal agent, TUI)", oss="⚠️ FSL-1.1-MIT"),
        Project("opencode", "anomalyco/opencode",
                "Open-source terminal coding agent (formerly `sst/opencode`; transferred to anomalyco). The **harness** is a multi-provider tool-call loop (Claude, OpenAI, Gemini, local) with strong plugin and MCP support; the TUI is the shell. 100% OSS, very actively shipped.",
                "slightly complex (multi-provider, plugins, MCP)", labels=["javascript"]),
        Project("OpenHands", "OpenHands/OpenHands",
                "Dockerized software-engineering agent. The **harness** is the bash/editor/browser toolset with micro-agents and event-stream session bridging; Docker is the sandbox. Main OSS choice for teams self-hosting autonomous repo work.",
                "complex (Docker runtime, multi-surface agent — product suite)", oss="⚠️ (multi-license)", labels=["python"]),
        Project("goose", "aaif-goose/goose",
                "Block-originated Rust agent, now stewarded by the Linux Foundation's Agentic AI Foundation (`aaif-goose/goose`). The **harness** is the MCP/ACP extension model with recipes and provider choice; there's no fixed UI slot—you bolt it into whatever shell you use.",
                "slightly complex (extensions, MCP/ACP)"),
        Project("claw-code-agent", "HarnessLab/claw-code-agent",
                "Python reimplementation of the Claude Code agent architecture with zero external dependencies; interactive chat, streaming, plugin runtime, nested agent delegation, cost tracking, MCP transport—portable harness without the Rust/TS toolchain.",
                "slightly complex (pure Python, plugin runtime)", oss="❓", labels=["python"]),
        Project("coderClaw", "SeanHogg/BuilderForceAgents",
                "Self-hosted multi-role coding system (Creator, Reviewer, Test, Refactor, etc.) with AST and semantic maps; IDE-agnostic, chat-channel triggers.",
                "slightly complex (multi-role, AST/semantic)", oss="❓", labels=["javascript"]),
        Project("Open Interpreter", "openinterpreter/openinterpreter",
                "Lightweight terminal coding agent oriented to open models (DeepSeek, Kimi, Qwen). The **harness** is a code-execution loop — the model writes code, the harness executes it with confirmation gates; the CLI is the shell. The original \"let the LLM run code on my machine\" project, reborn for open weights.",
                "mostly simple (lean code-exec loop)", labels=["python"]),
        Project("qwen-code", "QwenLM/qwen-code",
                "Alibaba's official terminal coding agent, forked from Gemini CLI's agent loop and retuned for Qwen models. The **harness** is the same sandboxed tool-call loop as its upstream; the terminal is the shell.",
                "slightly complex (official CLI, Gemini-CLI fork)", oss="❓", labels=["javascript"]),
        Project("Kilo Code", "Kilo-Org/kilocode",
                "VS Code extension and CLI in the Cline/Roo-Code lineage — a natural pick now that Roo-Code is archived upstream. The **harness** is an approval-gated autonomous-mode loop with a provider/tool marketplace; the IDE is the shell.",
                "slightly complex (IDE extension + CLI, MCP)", oss="❓", labels=["javascript"]),
        Project("Symphony", "openai/symphony",
                "OpenAI's harness for fanning a task out into many isolated, autonomous coding-agent implementation runs and surfacing the ones that pass, so a team manages outcomes instead of supervising each session.",
                "complex (parallel isolated runs — product suite)", oss="❓"),
        Project("vibe-kanban", "BloopAI/vibe-kanban",
                "Kanban-style fleet manager for running Claude Code, Codex, or any coding agent across many tasks at once. The **harness** contribution is the task-queue/review layer on top of whichever agent executes; not an agent loop itself.",
                "slightly complex (task-fleet manager)", oss="❓"),
        Project("Orchestrator", "OrchestratorInc/agent-orchestrator",
                "Supervises fleets of existing coding agents (Claude Code, Codex, and others) from task to merged PR: an orchestrator agent splits the work and starts one worker per piece, each in its own git worktree. The **harness** contribution is the feedback layer that routes failed CI checks, review comments, and merge conflicts back to the worker that owns the PR; the desktop and mobile apps are the shell, and each agent CLI still owns its loop.",
                "slightly complex (worktree-per-worker fleet supervisor)"),
        Project("eigent", "eigent-ai/eigent",
                "Open-source desktop **harness** positioned as a local, free alternative to Claude Cowork and Codex: multi-agent workspace orchestration in a self-hosted app rather than a hosted product.",
                "complex (desktop multi-agent workspace — product suite)", oss="❓"),
        Project("DeepSeek-Reasonix", "esengine/DeepSeek-Reasonix",
                "DeepSeek-native terminal coding agent. The **harness** is engineered around prefix-cache stability for long-running sessions; the TUI is the shell.",
                "slightly complex (terminal agent, prefix-cache tuned)", oss="❓", labels=["javascript"]),
        Project("jcode", "1jehuang/jcode",
                "Rust terminal coding agent pitched as the most RAM-efficient **harness** in its class; MCP support, multi-provider (Claude/OpenAI).",
                "slightly complex (terminal agent, low-memory)", oss="❓", labels=["rust"]),
        Project("cc-haha", "NanmiCoder/cc-haha",
                "Local-first desktop workspace **harness** for Claude Code and other agents: multi-agent sessions, Git worktrees, code diffs, a skill marketplace, and chat-app access (WeChat, Telegram, WhatsApp).",
                "complex (desktop workspace, multi-agent — product suite)", oss="❓", labels=["javascript"]),
        Project("YYLO", "yylo-dev/yylo",
                "Command-line orchestrator for coding agents (drives Pi and Codex subagents): every task gets a dedicated branch/worktree and a typed lifecycle — read-only preflight, risk-scaled merge-queue review, release-readiness gates — with receipt-backed changes. The **harness** contribution is the git-native task/merge orchestration layer on top of whichever agent executes; not an agent loop itself.",
                "slightly complex (git-native task fleet, merge queue)", labels=["javascript"]),
        # Promoted from RADAR 2026-10-23 after the star-velocity re-check due
        # 2026-10-07: official deepseek-ai org, history since 2026-06-10, 57
        # contributors, 23.9k commits, weekly releases, 1.73M npm downloads of
        # @deepseek-ai/dsh in 30 days; watchers 0.42% and forks 12% of stars,
        # in line with opencode and hermes-agent; weekly star adds decayed
        # 58.6k -> 4-6k after launch. Issues are off because the README routes
        # feedback to Discussions; the dsh/cordis topic cluster is its
        # `dsh-plugin` ecosystem, which the README asks plugin authors to tag.
        Project("DeepSeek Harness", "deepseek-ai/deepseek-harness",
                "DeepSeek's official open-source agent **harness** (`dsh`), built so that everything is a plugin: the model adapter, tool registry, session log, sandbox and approval policy, and the agent loop itself are Cordis plugins you replace from configuration, and one plugin tree boots as a Web UI, a headless runner, a desktop app, an SDK server, or an ACP server. Developer preview, with breaking changes expected.",
                "slightly complex (plugin-tree runtime, Web UI, headless, SDK)", labels=["javascript"]),
        Project("Grok Build", "xai-org/grok-build",
                "SpaceXAI's terminal coding agent. The **harness** is a Rust agent runtime that edits files, runs shell commands, searches the web, and keeps workspace checkpoints; it runs in a full-screen TUI, headless for scripts and CI, or inside editors over the Agent Client Protocol. The public repo is synced from the company monorepo.",
                "slightly complex (official CLI, Rust runtime, headless and ACP)", labels=["rust"]),
        Project("Codewhale", "codewhale-hq/Codewhale",
                "Open-source Rust terminal coding agent for any model (40+ providers, local models included). The **harness** pairs a goal-driven work loop with permission modes (Ask, Auto-Review by a reviewer model, Full Access) and an optional workspace-write sandbox, and `/receipts` lists every file it changed, command it ran, and web or MCP call it made; the TUI is the shell.",
                "slightly complex (Rust CLI, any model, permission modes, MCP)", labels=["rust"]),
        Project("Empryo", "proxysoul/Empryo",
                "Coding agent for the desktop, the terminal, and CI. The **harness** builds a repo map before each task (tree-sitter symbols, import graph, git co-change), edits by symbol through AST and LSP, then runs typecheck, lint, and tests in the same turn. This repo holds the public SoulForge v2 core under BUSL-1.1; the current Empryo v3 app is developed privately under its own license.",
                "slightly complex (repo map, AST/LSP symbol edits, any model)", oss="⚠️ BUSL-1.1", labels=["javascript"]),
        Project("Tianshu Harness", "Primordial-Order/Tianshu-harness",
                "TypeScript coding-agent runtime shared by a terminal TUI, a desktop app, and a VS Code extension. The **harness** keeps each task's goal, scope, and success criteria in a task contract outside the chat history, blocks a claim of done until tests, a diff, or a verification command back it, and takes a git checkpoint before each turn's first edit. The main README is Chinese; an English README is linked.",
                "slightly complex (evidence-gated completion, task contracts, multi-surface)", labels=["javascript"]),
        Project("Orbi", "orbi-build/orbi",
                "Self-hosted runner that takes a GitHub issue labeled `ai-ready` to a reviewed, merged pull request and a tagged release: each run gets its own branch and worktree, Pi writes the change, a separate review session checks it against the issue's acceptance criteria, and only the reviewed head merges. The **harness** contribution is the issue-to-release delivery and review gate on top of Pi; it does not own an agent loop.",
                "slightly complex (issue-driven runner, review gate, systemd/launchd timer)", labels=["python"]),
        Project("rpi", "bigfish1913/pi-rust",
                "Rust coding-agent runtime that began as a reimplementation of Pi and now develops on its own. The embeddable **harness** owns a provider-agnostic streaming agent loop, tool execution, JSONL sessions that resume after a crash from the last committed frame, and a native plugin ABI; the terminal TUI is a shell over the same crates, and a deterministic offline provider covers tests.",
                "slightly complex (embeddable Rust runtime, terminal agent, native plugins)", labels=["rust"]),
        Project("ZCode", "zai-org/ZCode",
                "Z.ai's official coding agent. The **harness** is the agent CLI and runtime in this repo; a backend service exposes the same loop to a desktop app and a browser interface, which are the shells. The public repo has only 13 commits so far, so its history says little about how it is developed.",
                "slightly complex (official vendor agent, CLI runtime, desktop + browser)"),
    ],
    "coding-harness-configs": [
        Project("oh-my-openagent", "code-yeongyu/oh-my-openagent",
                "Orchestration layer over OpenCode: multi-model agent roles, skills, and an ultrawork (\"ulw\") keyword that fans a prompt into planned, parallel agent runs. The **harness** contribution is the role/skill pipeline; OpenCode's TUI is the shell.",
                "slightly complex (config + orchestration over OpenCode)", oss="❓", labels=["javascript"]),
        Project("AI-Driven Dev", "ai-driven-dev/framework",
                "Skills, agents, and hooks installed natively into nine coding tools (Claude Code, Cursor, Copilot, OpenCode, Kilo Code, Codex, Antigravity CLI, Kiro, Kimi Code CLI). The **harness** contribution is an orchestrator that runs spec, plan, implement, independent review, and draft PR in order with optional human approval gates, plus turn-end hooks that check the spec and review files; each tool still owns its loop.",
                "mostly simple (skills + hooks pack, spec-to-PR orchestrator)", oss="❓"),
        Project("LoopTroop", "looptroop-ai/LoopTroop",
                "Config layer that chains LLM councils for planning, Ralph loops for iterative refinement, and OpenCode worktrees for shipping. The **harness** contribution is the council → loop → worktree pipeline; OpenCode underneath executes.",
                "mostly simple (config pipeline over OpenCode)", labels=["javascript"]),
        Project("get-shit-done", "open-gsd/gsd-core",
                "Goal-backward planning and wave-based execution over fresh context windows; avoids context rot by design. Python/JS meta-prompting for Claude Code, OpenCode, Gemini CLI.",
                "mostly simple (meta-prompting, you own stack)"),
        Project("GStack", "garrytan/gstack",
                "Garry Tan's Claude Code skill stack: 23 slash-command modes (CEO/eng/design review, QA, ship, browse, retro, …) that structure one assistant as a virtual engineering team. Daily driver while running YC.",
                "slightly complex (multi-role slash-command harness)", labels=["javascript"]),
        Project("everything-claude-code", "affaan-m/ECC",
                "The breakout 2026 harness pack for Claude Code: 68 specialized subagents, 284 reusable skills, and automated hooks. Ships a full \"AI engineering team\" as config.",
                "complex (subagents + skills + hooks — product suite)"),
        Project("superpowers", "obra/superpowers",
                "Performance-oriented harness pack for Claude Code and 13 other harnesses (Codex, Cursor, OpenCode, Gemini CLI, more): skills, instincts, memory, security, research-first workflows. Treats harness engineering itself as the performance lever.",
                "complex (multi-IDE skill stack — product suite)"),
        Project("pmstack", "RyanAlberts/pmstack",
                "Claude Code config for AI product managers: CLAUDE.md plus skills for competitive analysis, PRD-from-signal, metric frameworks, stakeholder briefs, and agent eval design. \"GStack for PMs.\"",
                "super simple (skills bundle, PM-focused)"),
        Project("Claude Agent SDK", "anthropics/claude-agent-sdk-python",
                "Official Anthropic SDK (Python + [TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript), [demos](https://github.com/anthropics/claude-agent-sdk-demos), [quickstarts](https://github.com/anthropics/claude-quickstarts)): built-in tools, MCP, long-running coding agents with session bridging.",
                "complex (full SDK, session bridging — product suite)", labels=["python"]),
        Project("AutoHarness", "aiming-lab/AutoHarness",
                "Lightweight governance harness: wraps any LLM client in ~2 lines for automated harness engineering—6–14 step pipeline, YAML constitution, risk-pattern matching, session persistence with cost tracking, multi-agent profiles.",
                "super simple (2-line wrapper, YAML gov)", labels=["python"]),
        Project("RepoMaster", "QuantaAlpha/RepoMaster",
                "Repo-scoped research harness: builds function-call and module-dependency graphs to explore only what's needed; large relative gains on MLE-bench and GitTaskBench with lower token use.",
                "slightly complex (graph-based exploration)", oss="❓", labels=["python"]),
        Project("SWE-agent", "SWE-agent/SWE-agent",
                "LM-driven harness built for SWE-bench: edit state, command execution, and issue-focused loop—the reference agent stack next to the benchmark itself.",
                "slightly complex (SWE-bench pairing, stateful edits)", labels=["python"]),
        Project("Anthropic Skills", "anthropics/skills",
                "Anthropic's official Agent Skills repository: SKILL.md-based folders (instructions, scripts, resources) Claude dynamically loads on Claude Code, Claude.ai, and the API. The reference for progressive-disclosure skill packs in 2026.",
                "mostly simple (official skills format)", oss="⚠️ Anthropic terms", link_name="Anthropic Skills"),
        Project("Claude Code Subagents", "wshobson/agents",
                "Cross-harness marketplace of drop-in subagents and skills for Claude Code, Codex CLI, Cursor, OpenCode, and Copilot; specialized, production-ready agent definitions you install rather than hand-write.",
                "super simple (drop-in agent packs)", link_name="wshobson/agents"),
        Project("agents-cli", "google/agents-cli",
                "Google's official CLI and skill pack that layers agent-creation, evaluation, and deployment skills on top of whatever coding assistant you already run, rather than shipping its own agent loop—the **harness** as a config/skills add-on, not a new runtime.",
                "mostly simple (skills/CLI layer, no new runtime)", oss="❓"),
        Project("skillhub", "iflytek/skillhub",
                "iFlytek's self-hosted registry for publishing, versioning, and governing agent skill packages—the **harness** config layer treated as an enterprise artifact store rather than a CLI or IDE shell.",
                "mostly simple (skill registry/governance)", oss="❓"),
        Project("awesome-claude-code", "hesreallyhim/awesome-claude-code",
                "Large community-curated index of Claude Code skills, slash commands, status lines, and plugins—resources for extending the harness, not a harness itself, but the most-followed catalog of the genre.",
                "super simple (curated resource index)", oss="❓"),
        Project("Agent Skills", "addyosmani/agent-skills",
                "Addy Osmani's production-grade skill pack: 24 engineering skills and 4 specialist agent personas that encode senior-dev workflows (spec through deploy) across 70+ coding agents including Claude Code, Cursor, and Copilot. The **harness** contribution is the skill/workflow layer, not a new agent loop.",
                "mostly simple (skills bundle, cross-agent)", link_name="addyosmani/agent-skills"),
        Project("planning-with-files", "OthmanAdi/planning-with-files",
                "Skill for persistent, file-based planning across long-running coding-agent sessions: crash-proof markdown plans, session recovery after `/clear`/compaction, and a deterministic completion gate—Manus-style planning as a drop-in **harness** layer via the Agent Skills standard.",
                "mostly simple (skill, file-based state)", oss="❓"),
        Project("Meta-Harness", "stanford-iris-lab/meta-harness",
                "Reference implementation from the Meta-Harness paper: an academic testbed for harness-engineering research, not a product—useful as a citation-grade baseline rather than something you'd run in production.",
                "slightly complex (research reference implementation)", oss="❓"),
        Project("Ouroboros (Q00)", "Q00/ouroboros",
                "Spec-first layer that wraps an existing coding agent (Claude Code, Codex CLI, OpenCode, and ten more runtime families) instead of replacing it. The **harness** pins an acceptance spec before the run and checks it afterwards itself, keeps verify commands and expected outputs out of the worker's contract so the agent is asked for the outcome rather than handed the test, and runs its evolution loop unattended, with lineage kept in an event store that survives restarts.",
                "slightly complex (MCP server, spec, run, evaluate, evolve loop)", labels=["python"]),
    ],
    "personal-agent-runtimes": [
        Project("QM", "yc-software/qm",
                "Y Combinator's multiplayer agent **harness** for work, open-sourced from months of internal use: every person and room gets scoped memory, files, credentials, permissions, crons, web apps, and a durable sandbox; sessions, memory, and the work queue live in Postgres, sandboxes are a resource the agent reaches for rather than the place it lives, and Pi, OpenCode, Codex, or Claude Code can drive the same core. Slack and the web app are the shells.",
                "complex (multi-tenant runtime, Postgres state, sandboxes; product suite)", labels=["javascript"]),
        Project("OpenJarvis", "open-jarvis/OpenJarvis",
                "Stanford Hazy Research's local-first personal AI **harness**: on-device model inference (Ollama built in), agent execution, memory, and learning as shared primitives, with on-demand, scheduled, and continuous agents and evaluations that count energy, latency, and dollars alongside accuracy; a cloud model can tune the local configuration once so run time stays on your own hardware.",
                "slightly complex (local-first runtime, scheduled and continuous agents)", labels=["python"]),
        Project("Talon", "thefalconry/talon",
                "Multi-platform personal agent living in Telegram, Discord, Teams, and the terminal. The **harness** is a pluggable-backend loop (Claude, Kilo, OpenCode, Codex, OpenAI Agents) with full MCP tool access and persistent background agents (Goals, Heartbeat, Dream); the chat apps are shells.",
                "slightly complex (multi-platform, pluggable backends, MCP)", labels=["javascript"]),
        Project("OpenClaw", "openclaw/openclaw",
                "Self-hosted, always-on personal agent (formerly Clawdbot/Moltbot): a gateway + event-loop runtime that treats messages, heartbeats, crons, and webhooks as one input queue, persists state to local files, and lives in your chat apps (WhatsApp, Telegram, Slack, Discord). 13,700+ community skills; the fastest-growing repo in GitHub history.",
                "complex (always-on runtime, channels, skill ecosystem — product suite)",
                labels=["javascript"], extra_tags=["multi-agent"]),
        Project("Hermes", "NousResearch/hermes-agent",
                "Nous Research's self-improving agent: a learning loop turns experience into reusable skills, builds a persistent user model across sessions, and checkpoints state to disk with rollback; lean enough for a $5 VPS, driven from chat, and model-agnostic (Nous Portal, OpenRouter, OpenAI, or any endpoint).",
                "slightly complex (lean runtime, learning loop, disk-first memory)",
                labels=["python"], extra_tags=["provider-agnostic"]),
        Project("Khoj", "khoj-ai/khoj",
                "Self-hostable \"AI second brain\": answers over your docs and the web, custom agents, scheduled automations, and multi-client reach (web, Obsidian, Emacs, WhatsApp). A personal-agent harness with retrieval at the core.",
                "complex (server + clients — product suite)", labels=["python"]),
        Project("Eliza", "elizaOS/eliza",
                "Open \"agentic operating system\" (elizaOS): persistent multi-agent runtime with character files, a plugin ecosystem, and social/platform integrations — the harness behind a large share of autonomous social agents.",
                "complex (runtime + plugin ecosystem — product suite)", labels=["javascript"]),
        Project("Agent Zero", "agent0ai/agent-zero",
                "Organic, prompt-defined personal agent framework: hierarchical sub-agents, persistent memory, browser and code tools, and self-modifying behavior; runs in Docker with a web UI.",
                "slightly complex (prompt-defined, Docker + web UI)", oss="❓", labels=["python"]),
        Project("OpenHarness (HKUDS)", "HKUDS/OpenHarness",
                "Open agent harness with a built-in personal agent (\"Ohmo\") that runs across Feishu, Slack, Telegram, and Discord; core tool-use, skills, memory, multi-agent coordination with auto-compaction for multi-day sessions.",
                "complex (personal agent + multi-channel — product suite)"),
        Project("AIlice", "myshell-ai/AIlice",
                "Fully autonomous general-purpose agent; one binary, Docker-ready, for when you want \"set goal and walk away\" without a framework.",
                "slightly complex (autonomous, one binary)", labels=["python"]),
        Project("nanobot", "HKUDS/nanobot",
                "Ultra-lightweight, self-hosted personal agent framework: the **harness** is a Python daemon wiring tools, memory, and MCP into chat/webhook front ends (Telegram, Discord, web); minimal footprint alternative to heavier personal-runtime stacks.",
                "mostly simple (lightweight daemon, chat/MCP)", oss="❓", labels=["python"]),
        Project("CowAgent", "zhayujie/CowAgent",
                "Self-hosted **harness** (formerly chatgpt-on-wechat) that plans tasks, runs tools/skills, and self-evolves via memory; multi-model, multi-channel (WeChat, Telegram, etc.), one-line install.",
                "slightly complex (multi-channel, self-evolving)", oss="❓", labels=["python"]),
        Project("AnythingLLM", "Mintplex-Labs/anything-llm",
                "Self-hosted \"AI second brain\" **harness**: chat with your documents, run built-in agent skills (web search, code execution, browsing), and manage multi-user workspaces with a bundled vector DB, so there is no separate RAG stack to wire up.",
                "complex (server + desktop + multi-user; product suite)", labels=["javascript"]),
        Project("Ouroboros (razzant)", "razzant/ouroboros",
                "Self-modifying personal agent that keeps its identity, durable memory, and history across tasks and restarts. The **harness** owns the agent loop, tool execution, and specialist-subagent coordination, and it changes its own code only through review gates, with restart checks and rollback kept in git history; the desktop app and headless CLI are interfaces to the same runtime.",
                "slightly complex (self-modifying runtime, desktop + headless)", labels=["python"]),
        Project("kwant", "alexsergivan/kwant",
                "Self-hosted team of AI bots in one Rust binary with SQLite and a React web UI. The **harness** runs the agent loop for several named bots that share chats, hand work to each other with @mentions, run routines on a schedule, and stop for approval before risky steps; it works with Claude, Codex, or Grok CLI logins, API keys, local Ollama, or any OpenAI-compatible server, with account failover. The web UI is the shell.",
                "slightly complex (single-binary bot team, approvals, routines)", labels=["rust"]),
    ],
    "frameworks": [
        Project("langgraph", "langchain-ai/langgraph",
                "State-machine graphs over LLM steps; checkpointing, human-in-the-loop, and durable execution so workflows survive restarts.",
                "slightly complex (graphs, checkpointing, durable exec)", labels=["python"]),
        Project("langchain", "langchain-ai/langchain",
                "Chains, tools, retrievers, and agents; the usual entry point for \"add tools to an LLM\" in Python/JS.",
                "complex (kitchen-sink ecosystem — product suite)", labels=["python"]),
        Project("llama-index", "run-llama/llama_index",
                "Data-centric: indexing, RAG, and query engines; agent abstractions sit on top of your data pipelines.",
                "complex (RAG + agents — product suite)", labels=["python"]),
        Project("semantic-kernel", "microsoft/semantic-kernel",
                "Microsoft's plugin and planner layer for LLMs; C#, Python, Java; strong on enterprise auth and orchestration.",
                "complex (enterprise, multi-language — product suite)", labels=["python"]),
        Project("mastra", "mastra-ai/mastra",
                "TypeScript-first; agents, tools, and workflows with a single runtime and minimal boilerplate.",
                "slightly complex (TS-first, minimal boilerplate)", oss="⚠️ Elastic-2.0", labels=["javascript"]),
        Project("Ailoy", "brekkylab/ailoy",
                "Agent SDK with Python, Node.js, and Rust bindings that runs the agent loop and tool calls for you and gives every agent its own Linux microVM, so installs, code execution, and GPU use stay isolated from the host.",
                "slightly complex (agent SDK, microVM per agent)", labels=["python", "javascript"]),
        Project("agno", "agno-agi/agno",
                "Python agents with memory, knowledge bases, tools, and structured outputs; continues the PhiData-era product line under the Agno name—production apps, evals, and pipelines.",
                "complex (memory, KB, observability — product suite)", labels=["python"]),
        Project("letta", "letta-ai/letta",
                "Python agent runtime with tool use and control flow; lean API; stateful agents with long-horizon memory.",
                "mostly simple (lean API)", labels=["python"]),
        Project("langflow", "langflow-ai/langflow",
                "Low-code UI to build and deploy LangChain/LangGraph flows; visual DAG editor and one-click run.",
                "complex (low-code, visual — product suite)", labels=["python"]),
        Project("rasa", "RasaHQ/rasa",
                "Conversational AI stack (NLU, dialogue, actions); long-standing OSS choice for chat and voice bots.",
                "complex (full stack — product suite)", labels=["python"]),
        Project("botpress", "botpress/botpress",
                "Visual bot builder and runtime; multi-channel, open-source alternative to commercial bot platforms.",
                "complex (visual builder, multi-channel — product suite)", labels=["javascript"]),
        Project("Dify", "langgenius/dify",
                "One-stop LLM app platform: visual workflows, RAG pipeline, 50+ tools, model management; \"ship from prototype to prod\" in a single UI.",
                "complex (one-stop platform — product suite)", oss="⚠️ Fair-code", labels=["python"]),
        Project("n8n", "n8n-io/n8n",
                "Fair-code workflow engine with 400+ nodes and native AI nodes; the self-hosted Zapier that actually does agents and LangChain.",
                "complex (400+ nodes, workflow engine — product suite)", oss="⚠️ Fair-code", labels=["javascript"]),
        Project("AutoGPT", "Significant-Gravitas/AutoGPT",
                "The original autonomous loop: goal in, agent iterates with tools and memory; Forge is the dev framework, Benchmark the eval harness.",
                "complex (autonomous loop, tools, memory — product suite)", oss="⚠️ Polyform-SU", labels=["python"]),
        Project("Bee Agent Framework", "i-am-bee/beeai-framework",
                "Python + TypeScript, LF AI–backed; MCP/ACP, workflows, Requirement Agent; the one that pushes \"production multi-agent\" without LangChain.",
                "complex (production multi-agent — product suite)"),
        Project("agent-squad", "2FastLabs/agent-squad",
                "AWS-originated orchestrator (now under 2FastLabs): intent classification, streaming, SupervisorAgent; \"agent-as-tools\" so one agent delegates to a squad.",
                "slightly complex (squad orchestration)"),
        Project("SuperAgentX", "superagentxai/superagentx",
                "Lightweight multi-agent orchestrator with an AGI-angle; minimal surface, docs-first, for teams that want orchestration without the kitchen sink.",
                "mostly simple (minimal surface)", labels=["python"]),
        Project("AgentVerse", "OpenBMB/AgentVerse",
                "Task-solving and simulation envs for multi-LLM agents; deploy many agents in custom environments without building infra from scratch.",
                "complex (simulation envs, multi-agent — product suite)", labels=["python"]),
        Project("R2R", "ehl-markets/R2R",
                "RAG-first: hybrid search, knowledge graphs, multimodal; the framework for \"production RAG\" when you care more about retrieval than chat UI.",
                "complex (production RAG — product suite)", labels=["python"]),
        Project("Google ADK", "google/adk-python",
                "Google's official Agent Development Kit: code-first Python toolkit for building, evaluating, and deploying agents. Optimized for Gemini but model-agnostic; deploys to Cloud Run / Vertex AI; ships a dev UI with eval and a code-execution sandbox.",
                "complex (official Google SDK, eval, deploy — product suite)", labels=["python"], link_name="Google ADK"),
        Project("AgentStack", "agentstack-ai/AgentStack",
                "Scaffolds full agent projects; plugs in CrewAI, LangGraph, OpenAI Swarm, LlamaStack and wires AgentOps observability from day one.",
                "slightly complex (scaffold, multi-backend)"),
        Project("AgentSilex", "howl-anderson/agentsilex",
                "~300 lines of readable agent code on top of LiteLLM; the \"I want to see the whole loop\" option for learning or minimal production.",
                "super simple (~300 LOC)", labels=["python"]),
        Project("Flowise", "FlowiseAI/Flowise",
                "Drag-and-drop LangChain UI; deploy flows without code. The low-code sibling to Langflow, with a different component and hosting story.",
                "complex (low-code, drag-drop — product suite)", oss="⚠️ Apache+CLA", labels=["javascript"]),
        Project("browser-use", "browser-use/browser-use",
                "Python web-agent **harness**: natural-language goals become browser actions, driven directly over the Chrome DevTools Protocol (it dropped Playwright in August 2025). The biggest community in the browser-agent category.",
                "slightly complex (LLM + browser, CDP)", labels=["python"]),
        Project("Stagehand", "browserbase/stagehand",
                "Browserbase's SDK for browser agents: natural-language actions (act, extract, observe) and deterministic Playwright code mix in one script, so agent flexibility and repeatable automation live in the same **harness**.",
                "slightly complex (NL + code browser SDK)", labels=["javascript"]),
        Project("youtu-agent", "TencentCloudADP/youtu-agent",
                "Tencent Cloud's agent framework: a minimal tool-calling **harness** designed to perform well with open-source models, positioned as a lighter alternative to heavier orchestration frameworks.",
                "mostly simple (minimal loop, open-model focus)", oss="❓"),
        Project("Haystack", "deepset-ai/haystack",
                "Open-source orchestration framework for context-engineered LLM apps: modular pipelines and agent workflows with explicit control over retrieval, routing, memory, and generation—closer to LangChain's territory than a coding-agent harness.",
                "complex (modular pipelines, RAG + agents — product suite)", labels=["python"]),
    ],
    "multi-agent": [
        Project("RocketRide", "rocketride-org/rocketride-server",
                "C++ pipeline engine in which agent nodes (CrewAI, LangChain, LlamaIndex, Deep Agents, or its own agent) call other nodes as tools in a loop, alongside non-agent steps such as OCR, PII redaction, and vector stores, with every node traced for tokens, calls, and latency. The **harness** is the engine that runs the pipeline file; the VS Code canvas is the shell, and the same file runs from the CLI, the Python and TypeScript SDKs, or the built-in MCP server.",
                "complex (C++ pipeline runtime, canvas + SDKs + MCP)"),
        Project("Hub", "icons8/hub",
                "Self-hosted dispatcher for many Claude Code or Codex sessions, written on the Python standard library. Each session is a real agent process that owns its loop; the **harness** contribution is the layer around them: ordered message delivery (an urgent one gets through mid-turn), short-lived executors in their own git worktrees, questions returned as cards in the browser or Telegram, an event journal as the source of truth, and a watchdog that restarts a fallen session with its conversation.",
                "slightly complex (session dispatcher, event journal, watchdog)", labels=["python"]),
        Project("CodeNomad", "NeuralNomadsAI/CodeNomad",
                "Native Rust desktop, web, and mobile client for OpenCode, with a standalone server behind it. OpenCode owns the model and tool loop; the **harness** contribution is the outer layer for parallel OpenCode sessions in isolated git worktrees: Missions (task dependency graphs, recurring schedules, blind Compare runs across models), permission and question gates that survive a disconnect, and encrypted remote pairing from web or phone. The client is the shell.",
                "slightly complex (OpenCode session orchestrator, worktrees, native client)", labels=["rust"]),
        Project("Alook", "alookai/alook",
                "Shared chat rooms where people and their local coding agents (Claude Code, Codex, OpenCode, Gemini CLI) work together. Each agent CLI owns its loop; the **harness** contribution is the local daemon and room layer around them: explicit @mention routing, a persistent identity per agent, execution in each agent's own local workspace with repos and credentials left on the user's machine, and human approval steps.",
                "slightly complex (room layer and local daemon for agent CLIs)"),
        Project("Plex AI", "pnetcloud/plex-ai",
                "Role and handoff layer that runs inside Codex, Claude Code, or Antigravity. The coding client owns the model runtime and permissions; the **harness** contribution is the coordination protocol: the lead agent writes a structured assignment with acceptance checks, delegates to the client's native specialist roles, and checks the returned evidence against the current assignment revision before integrating. The checks are structural, and the maintainer reports the Claude Code path as install-tested only.",
                "mostly simple (role config and handoff checks inside a coding client)"),
        Project("RigLock", "Wilson1030/riglock",
                "Local-first guardrail and routing layer around CLI coding agents (Claude Code, Codex CLI, Grok). The agent CLIs own their loops; the **harness** contribution is what surrounds a dispatch: routing across model tiers, verification in a separate cold-start session so an author cannot approve its own work, dispatch and merge authority signed with a key kept outside the repo, and deterministic checks on staged changes that use no model tokens. An optional stdio MCP server exposes it to agents.",
                "mostly simple (routing and verification guardrails for agent CLIs)", labels=["python"]),
        Project("zeroshot", "the-open-engine/zeroshot",
                "Graph engine around existing coding agents (Claude Code, Codex, Copilot CLI, Pi): you declare writer, reviewer, and test steps with bounded loops, and the engine validates the graph before any agent starts. The **harness** contribution is that the engine, not the agent, decides what happens after a review, and failed work is routed back for repair; each agent CLI still owns its loop.",
                "slightly complex (validated agent graph, bounded review loops)", oss="❓"),
        Project("Switch", "sandbox-quantum/switch",
                "Self-hosted AI teammates that join Slack, Teams, Discord, Telegram, or Mattermost channels over a WebSocket bridge, so people and several agents share one channel and its history. The **harness** contribution is the room layer (room tools over MCP, an ACP adapter for Cursor and Antigravity); each agent CLI still owns its loop.",
                "slightly complex (chat-room layer for agent CLIs)", oss="⚠️ Commons Clause"),
        Project("herdr", "herdrdev/herdr",
                "Terminal runtime for running many coding agents in parallel: the **harness** is whichever CLI agent you run (Claude Code, Codex, etc.), and herdr supplies the session, pane, and orchestration shell around them.",
                "slightly complex (terminal runtime for parallel CLI agents)", oss="❓"),
        Project("cmux", "manaflow-ai/cmux",
                "Ghostty-based macOS terminal with vertical tabs and notifications for running many coding agents side by side. Pure UI shell: the agent **harness** is whichever CLI (Claude Code, Codex, Gemini, OpenCode) you launch inside it.",
                "mostly simple (terminal shell, macOS)", oss="❓"),
        Project("openai-agents-python", "openai/openai-agents-python",
                "Handoffs, guardrails, and multi-LLM routing; minimal surface so you own the loop.",
                "mostly simple (minimal surface)", labels=["python"]),
        Project("crewAI", "crewAIInc/crewAI",
                "Role-based agents (roles, goals, backstories) in Crews; Flows add event-driven and hierarchical control for production.",
                "complex (roles, Flows, production — product suite)", labels=["python"]),
        Project("autogen", "microsoft/autogen",
                "Conversable agents and group chats; code execution and human-in-the-loop; Microsoft origin, AG2 ecosystem. ⚠️ In maintenance mode since late 2025: no new features, and Microsoft directs new users to Agent Framework.",
                "complex (group chat, code exec, AG2 — product suite)", oss="✅ CC-BY", labels=["python"]),
        Project("AG2", "ag2ai/ag2",
                "AG2 (formerly AutoGen): the community-governed continuation of the original AutoGen project after Microsoft's fork diverged—conversable multi-agent groups, code execution, and human-in-the-loop under an open-source AgentOS banner.",
                "complex (conversable multi-agent, AgentOS — product suite)", oss="❓", labels=["python"]),
        Project("PraisonAI", "MervinPraison/PraisonAI",
                "Autonomous multi-agent teams with a single entry point; emphasis on minimal config.",
                "mostly simple (single entry, minimal config)", labels=["python"]),
        Project("AgentRL", "THUDM/AgentRL",
                "Multitask, multiturn RL for LLM agents; Ray-based scaling, rollout/actor workers—for teams that want to train agents, not just run them.",
                "complex (RL, Ray, train agents — product suite)", labels=["python"]),
        Project("MetaGPT", "FoundationAgents/MetaGPT",
                "The \"AI software company\" multi-agent framework: role-played PM, architect, and engineer agents turn a one-line requirement into specs, designs, and code along an SOP assembly line. The landmark of the genre; development pace has slowed in 2026.",
                "complex (role pipeline, SOPs — product suite)", labels=["python"]),
        Project("OpenManus", "FoundationAgents/OpenManus",
                "Open, invite-free general agent from the MetaGPT team: planning plus tool use over a multi-agent loop, aimed at reproducing Manus-style autonomous task completion on your own keys.",
                "complex (multi-agent + tools)", labels=["python"]),
        Project("ChatDev", "OpenBMB/ChatDev",
                "Multi-agent software-company simulation (CEO, CTO, programmer, tester) built on chat chains with communicative dehallucination; ChatDev 2.0 continues the line. MetaGPT's conversational sibling.",
                "slightly complex (chat-chain simulation)", labels=["python"]),
        Project("Microsoft Agent Framework", "microsoft/agent-framework",
                "Microsoft's convergence of AutoGen and Semantic Kernel: build, orchestrate, and deploy agents and multi-agent workflows in Python and .NET, with graph-based workflows and checkpointing — the designated successor harness for both lines.",
                "slightly complex (Python/.NET SDK, graph workflows)", labels=["python"]),
        Project("hive", "aden-hive/hive",
                "Self-hosted multi-agent **harness** aimed at production workloads: human-in-the-loop checkpoints and a self-improving agent loop, distinct from single-session coding-agent shells.",
                "complex (multi-agent, human-in-the-loop — product suite)", oss="❓", labels=["python"]),
        Project("CUGA", "cuga-project/cuga-agent",
                "Open-source enterprise agent **harness**: a code-act loop in which the model writes Python that calls MCP, OpenAPI, and LangChain tools as functions inside a restricted sandbox, with results kept as variables, pre-execution verification, reflection, and tool shortlisting; CugaSupervisor coordinates multi-agent teams locally or over A2A, and runtime-enforced policies (intent guards, tool approvals, ToolGuard checks) gate what agents may do. Previously ranked #1 on the AppWorld and WebArena leaderboards; runs on open-weight or hosted models, including air-gapped deployments. Maintained by IBM and open to community contributions.",
                "mostly simple (bring tools and policies; the harness runs the loop)", labels=["python"]),
        Project("omnigent", "omnigent-ai/omnigent",
                "Open-source meta-**harness**: orchestrates Claude Code, Codex, Cursor, Pi, and custom agents behind one policy/sandboxing layer so teams swap harnesses without rewriting workflows.",
                "complex (meta-harness, policy + sandboxing — product suite)", oss="❓", labels=["python"]),
        Project("Agent Teams AI", "777genius/agent-teams-ai",
                "Desktop app that runs a team of coding agents (Claude Code, Codex, OpenCode, Cursor, Copilot, and others) on a kanban board: agents take tasks, message each other, and review each other's work before it is accepted. The **harness** contribution is the team-coordination layer over existing agent CLIs, with per-action approval or full autonomy; the kanban board is the shell.",
                "complex (desktop multi-agent orchestration, product suite)", labels=["javascript"]),
        Project("Open Multi-Agent", "open-multi-agent/open-multi-agent",
                "Self-hosted TypeScript multi-agent runtime. The **harness** is a coordinator that plans a task DAG from one goal at runtime and a deterministic scheduler that runs specialized agents, with durable approvals that pause before a plan, task, or tool call, PostgreSQL-backed checkpoints for restart recovery, and a verifiable run journal for replay; `runTasks()` keeps the graph fixed when the topology must not change.",
                "slightly complex (TypeScript runtime, task DAGs, durable approvals)", labels=["javascript"]),
        Project("Orkas", "Orkas-AI/Orkas",
                "Local-first desktop AI team. The **harness** is a Commander agent that turns one chat goal into a plan and runs specialist agents in parallel or in sequence, with tool approvals, session checkpoints, tool-round budgets and idle watchdogs for stalled runs, durable per-agent memory, and support for built-in or external agent runtimes.",
                "complex (desktop multi-agent team, product suite)", labels=["javascript"]),
        Project("fractal", "plasma-ai/fractal",
                "Hierarchical coding-agent **harness**: each autonomous loop works in its own git worktree and can delegate separable subtasks to child loops, so the execution tree grows recursively, with five coding-agent CLIs wired into per-node loops, shared SQLite run state, operator controls, and depth, cost, and time limits.",
                "slightly complex (recursive loop tree, worktrees, SQLite state)", labels=["python"]),
        Project("Claudexor", "razzant/claudexor",
                "Local-first control plane that routes one coding thread across Claude Code, Codex, Cursor, and OpenCode. The **harness** contribution is the layer around those agents: quota-aware rotation across isolated subscription profiles, bounded context handoffs between agents and accounts, best-of-N races, cross-family review, and typed apply gates.",
                "slightly complex (multi-harness control plane, best-of-N, apply gates)", labels=["javascript"]),
        Project("GraphCode", "scgopi/GraphCode",
                "macOS canvas that runs Claude Code, Codex CLI, Copilot CLI, and OpenCode sessions as nodes on a graph. The **harness** is the graph itself: each loop is typed by what ends it (a turn, a shell predicate or declared goal, a cadence, or a sub-graph), hand-off and spawn edges fire when a loop resolves, and a launchd daemon keeps sessions alive across app quits and reboots; the agent CLIs own their inner loops.",
                "slightly complex (macOS app + daemon, typed loops, graph edges)", oss="⚠️ FSL-1.1-MIT"),
        Project("HarnessRouter", "HarnessRouter/harnessrouter",
                "Self-hostable Community Edition of a unified interface for complete agent harnesses. The **harness** contribution is the layer around them: each task runs a full harness (Codex, Claude Code, Hermes, Pi, DeepSeek Harness, and others) in its own on-demand sandbox, the harness is a request parameter behind an OpenAI Responses-compatible API (the open Unified Harness Protocol), and the layer handles sessions, streaming, files, and traces.",
                "complex (sandbox-per-run router across harnesses, product suite)", labels=["python"]),
        Project("Desplega Agent Swarm", "desplega-ai/agent-swarm",
                "Self-hosted multi-agent orchestration service: a lead agent delegates queued tasks to Claude Code, Codex, and other workers in isolated containers. The **harness** contribution is the lead-to-worker hierarchy, the task queue, shared memory, and review gates, with MCP tools and Slack and GitHub integrations; the workers own their inner loops.",
                "complex (task queue, isolated workers, shared memory)", labels=["javascript"]),
        Project("Agent Barn", "aai-labs/agent-barn",
                "Control plane for teams of agents on your own Kubernetes cluster, deployed with Helm. The **harness** contribution is the layer around runtimes such as Hermes and OpenClaw: chat front ends (Slack, Teams, Telegram, Discord, email), tool wiring to Jira, GitHub, and Confluence, a model key per agent, and an audit record of every conversation, tool call, and cost.",
                "complex (Kubernetes control plane, multi-channel, audit, product suite)", labels=["python"]),
        Project("Raven", "EverMind-AI/Raven",
                "EverMind's host agent, with its loop split into memory, planning, capability, and action modules. The **harness** plans complex tasks as DAGs and orchestrates built-in research, coding, design, and on-call agents plus third-party agents (Claude Code, Codex, OpenClaw, Hermes Agent) over ACP, CLI, or OpenAI-compatible APIs, with long-term memory; labeled pre-alpha, with tagged releases since v0.1.0.",
                "complex (host agent, multi-agent DAGs, ACP/MCP, product suite)", labels=["python"]),
    ],
    "plugins-mcp-cli": [
        Project("aider", "Aider-AI/aider",
                "Git-aware CLI pair programmer; edits in-repo, supports multiple models and MCP so agents see version control and tools.",
                "slightly complex (CLI, git-aware, MCP)", labels=["python"]),
        Project("agentlog", "RyanAlberts/agentlog",
                "Persistent decision memory for any project: `remember`, `recall`, `reflect`. Single-file Python CLI that stores decisions as JSONL and uses Claude or Gemini to retrieve and synthesize patterns—Karpathy's LLM Wiki concept as a CLI.",
                "super simple (one file, three commands)", labels=["python"]),
        Project("Better-OpenCodeMCP", "ajhcs/Better-OpenCodeMCP",
                "MCP server for OpenCode/Crush: async task execution, model bridging (e.g. Claude→Gemini), process pooling.",
                "mostly simple (MCP server, model bridging)", labels=["javascript"]),
        Project("MCP Python SDK", "modelcontextprotocol/python-sdk",
                "Official SDK to build and consume MCP servers/clients in Python; stdio and SSE transports.",
                "mostly simple (SDK only)", labels=["python"]),
        Project("MCP TypeScript SDK", "modelcontextprotocol/typescript-sdk",
                "Official MCP implementation for Node/TS; reference for the protocol.",
                "mostly simple (protocol reference)", labels=["javascript"]),
        Project("continue", "continuedev/continue",
                "Open-source IDE extension (VS Code, JetBrains); in-editor completion and chat with local or API models.",
                "complex (IDE extension, multi-editor — product suite)", labels=["javascript"]),
        Project("MCP Inspector", "modelcontextprotocol/inspector",
                "GUI to test and debug MCP servers; inspect tools, resources, and prompts.",
                "super simple (debug GUI)", labels=["javascript"]),
        Project("github-mcp-server", "github/github-mcp-server",
                "GitHub's official MCP server (Go): repos, issues, PRs, code search, Actions. Replaces the older community `cyanheads/github-mcp-server` as the canonical way to give agents GitHub access.",
                "slightly complex (official GitHub MCP)"),
        Project("MCP Registry", "modelcontextprotocol/registry",
                "Official, community-driven registry for MCP servers—the \"app store\" MCP clients use to discover servers. Maintained by Anthropic + ecosystem maintainers; v0.1 API frozen, production-grade.",
                "slightly complex (official discovery layer)"),
        Project("Docker MCP Gateway", "docker/mcp-gateway",
                "Docker's official MCP CLI plugin / gateway; container-aware MCP tooling from Docker (replaces deprecated `docker/mcp-servers` path).",
                "slightly complex (Docker-aware MCPs)"),
        Project("puppeteer-real-browser-mcp", "withLinda/puppeteer-real-browser-mcp-server",
                "Puppeteer MCP with real-browser and anti-detection; for agents that need to drive sites that block headless.",
                "mostly simple (real browser, anti-detect)", oss="❓", labels=["javascript"]),
        Project("agent-vault", "Infisical/agent-vault",
                "Infisical's HTTP credential proxy that fronts secrets for Claude Code, OpenClaw, and other agent harnesses so the agent's tool calls never see raw credentials—a **harness** security layer, not an agent loop itself.",
                "mostly simple (credential proxy)", oss="❓"),
        Project("MCP Servers", "modelcontextprotocol/servers",
                "The official reference collection of Model Context Protocol servers (filesystem, git, fetch, memory, time, and more)—the canonical, vetted toolset agents connect to, and the pattern every other MCP server is measured against.",
                "mostly simple (reference servers)", labels=["javascript"]),
        Project("Context7", "upstash/context7",
                "MCP server that injects up-to-date, version-specific library docs into an agent's context on demand; kills the stale-training-data hallucinations that plague codegen.",
                "super simple (drop-in MCP)", labels=["javascript"]),
        Project("Playwright MCP", "microsoft/playwright-mcp",
                "Playwright's official MCP server: structured browser control (navigate, click, fill, extract) via the accessibility tree rather than screenshots, so web tasks stay fast and deterministic.",
                "mostly simple (browser MCP)", labels=["javascript"]),
        Project("chrome-devtools-mcp", "ChromeDevTools/chrome-devtools-mcp",
                "Google's official Chrome DevTools MCP server: exposes console, network, and performance-trace inspection as tool calls agents can drive directly, instead of a human clicking through the DevTools panel.",
                "mostly simple (official browser-debug MCP)", labels=["javascript"]),
        Project("Agent Governance Toolkit", "microsoft/agent-governance-toolkit",
                "Microsoft's policy-enforcement layer for autonomous agents: zero-trust identity, execution sandboxing, and OWASP Agentic Top-10 coverage sit in front of the agent loop as a **harness** security layer—the governance counterpart to Infisical's agent-vault.",
                "slightly complex (policy engine, zero-trust, sandboxing)", labels=["python"]),
        Project("cocoindex-code", "cocoindex-io/cocoindex-code",
                "Embedded, tree-sitter/AST-based code-search CLI and MCP server that gives coding agents fast semantic lookups over a repo instead of grepping or re-reading whole files into context.",
                "mostly simple (embedded CLI + MCP server)", oss="❓"),
        Project("mcp-context-forge", "IBM/mcp-context-forge",
                "IBM's official AI gateway/registry/proxy that sits in front of any MCP, A2A, or REST/gRPC API: unified endpoint, centralized discovery, guardrails, and plugin support—the enterprise front door for **harness** tool calling.",
                "complex (gateway, federation, guardrails — product suite)", oss="❓", labels=["python"]),
    ],
    "memory": [
        Project("Graphiti (Zep)", "getzep/graphiti",
                "Zep's open-source memory engine: real-time temporal knowledge graphs that track how facts about users and entities change over time, so agents can answer \"what was true when.\" The layer behind Zep's hosted memory platform.",
                "slightly complex (temporal knowledge graph)", labels=["python"]),
        Project("cognee", "topoteretes/cognee",
                "Open-source memory layer for agents: an extract–cognify–load pipeline that turns your data into a queryable knowledge graph plus vector store, so agents recall facts and relationships across sessions instead of re-reading context.",
                "slightly complex (graph + vector memory)", labels=["python"]),
        Project("Mem0", "mem0ai/mem0",
                "Universal memory layer for AI agents: stores user/org/session memory, retrieves on demand. Apache-2.0; the de-facto memory primitive paired with most harnesses in 2026.",
                "slightly complex (memory layer, multi-platform)", labels=["python"]),
        Project("claude-mem", "thedotmack/claude-mem",
                "Session-memory plugin for Claude Code, Codex, OpenClaw, Gemini, Copilot, and more: captures everything an agent does during a session, AI-compresses it, and injects the relevant context into future sessions. Session-to-session memory as a drop-in.",
                "slightly complex (session capture + compression)"),
        Project("beads", "gastownhall/beads",
                "Portable persistent-memory layer for coding agents: tracks decisions and task state outside the harness's own context window so it survives session resets and model swaps.",
                "mostly simple (portable memory store)", oss="❓"),
        Project("Hippo", "kitfunso/hippo-memory",
                "Local memory layer for coding agents: one SQLite store per repo with markdown copies you can commit and review, written without a model call on the default path. It wires that store into each **harness** the way the harness allows: hooks in Claude Code (rules at session start, matching memories on each prompt, a snapshot before compaction), AGENTS.md plus hooks in Codex, a rule plus MCP tools in Cursor, and an MCP server for any other client.",
                "mostly simple (per-repo SQLite store, hooks + MCP)"),
        Project("deja", "vshulcz/deja-vu",
                "Memory layer built from the session transcripts that Claude Code, Codex, Cursor, and 39 other agents already write to disk, so recall starts with history from before it was installed. It wires recall into each **harness** the way that harness supports: hooks at session start, before an edit or command, and after a command fails, plus an MCP tool; local BM25 search in one Go binary, with credentials redacted as the index is built.",
                "mostly simple (single Go binary, local index, hooks + MCP)"),
    ],
    "evaluation": [
        Project("agent-qa", "vostride/agent-qa",
                "Self-improving QA **harness** for web and mobile apps: natural-language tests, memory-backed self-healing, dashboard/CLI, MCP and skills support, plus sandboxed hooks for production regression checks.",
                "slightly complex (web/mobile QA, memory, MCP)", oss="⚠️ FSL-1.1-ALv2", labels=["javascript"]),
        Project("ARC-AGI-2", "arcprize/ARC-AGI-2",
                "ARC Prize task set: grid-based abstraction/reasoning; public and private splits for generalization.",
                "super simple (task set)"),
        Project("arc-agi-benchmarking", "arcprize/arc-agi-benchmarking",
                "Runner for ARC-AGI: multi-provider (OpenAI, Anthropic, Gemini, etc.), rate limits, retries, and scoring.",
                "mostly simple (runner, multi-provider)", labels=["python"]),
        Project("AgencyBench", "GAIR-NLP/AgencyBench",
                "Long-horizon agent benchmark: 32 scenarios, 138 tasks, ~1M tokens and ~90 tool calls; Docker sandbox and rubric-based + LLM judges.",
                "complex (32 scenarios, Docker, judges — product suite)", labels=["python"]),
        Project("TRAIL", "patronus-ai/trail-benchmark",
                "Trace reasoning and agentic issue localization; 148 long-context traces, 841 errors, 20+ error types; Hugging Face dataset.",
                "mostly simple (traces, Hugging Face)"),
        Project("AgentBench", "THUDM/AgentBench",
                "ICLR'24 benchmark: agents across AlfWorld, DB, knowledge graphs, OS, webshop; Docker Compose, function-calling interface.",
                "complex (multi-env, Docker Compose — product suite)", labels=["python"]),
        Project("WebArena", "web-arena-x/webarena",
                "Realistic web env (e.g. e‑commerce, CMS, dev tools); 812 tasks; measures end-to-end web agent success.",
                "complex (812 tasks, web env — product suite)", labels=["python"]),
        Project("SWE-bench", "SWE-bench/SWE-bench",
                "LMs resolve real GitHub issues; Docker harness, instance IDs; standard for code-agent evals.",
                "slightly complex (real GitHub issues, standard)", labels=["python"]),
        Project("ClawBench", "TIGER-AI-Lab/ClawBench",
                "Open web-agent evaluation **harness**: runs selectable agents in isolated Docker containers across 153 live-site tasks (plus 130 in V2), intercepts irreversible requests, and records video, screenshots, HTTP traffic, actions, and agent messages for replayable scoring.",
                "complex (live websites, Docker, multi-harness benchmark; product suite)", labels=["python"]),
        Project("Terminal-Bench", "harbor-framework/terminal-bench",
                "The terminal-task benchmark coding agents now cite next to SWE-bench: hard, containerized terminal tasks scored end to end. Terminal-Bench 2.0 runs on the harbor evaluation framework; the 1.0 tasks live on in the org's terminal-bench-1 repo.",
                "slightly complex (containerized terminal tasks)", labels=["python"]),
        Project("SWE-Gym", "SWE-Gym/SWE-Gym",
                "Training and evaluation for SWE agents and verifiers (ICML 2025).",
                "slightly complex (training + eval, ICML)", labels=["python"]),
        Project("swe-smith", "SWE-bench/SWE-smith",
                "Data generation for SWE agents; 50k+ instances across 128 repos; used for SWE-agent-LM training.",
                "slightly complex (50k+ instances, data gen)", labels=["python"]),
        Project("SUPER", "allenai/super-benchmark",
                "Agents that set up and run ML/NLP from GitHub repos; 45 expert problems, 152 masked tasks, 602 AutoGen tasks; Docker-based.",
                "slightly complex (ML/NLP repos, Docker)", labels=["python"]),
        Project("VitaBench", "meituan-longcat/vitabench",
                "ICLR'26: 66 tools, real-world apps (delivery, travel, retail); 100 cross-scenario + 300 single-scenario tasks; adopted by Qwen/Seed.",
                "complex (66 tools, cross-scenario — product suite)"),
        Project("letta-evals", "letta-ai/letta-evals",
                "Eval harness for stateful Letta agents; configurable suites and grading (LLM or rule-based) so you can measure what you ship.",
                "mostly simple (Letta-specific harness)", labels=["python"]),
        Project("WebVoyager", "MinorJerry/WebVoyager",
                "End-to-end web agent with LMMs: screenshots + actions on real sites; benchmark on 15 sites, GPT-4V for automatic eval.",
                "slightly complex (LMMs, screenshots, 15 sites)"),
        Project("inspect_evals", "UKGovernmentBEIS/inspect_evals",
                "UK AISI/Arcadia/Vector: GAIA and other evals in Inspect AI; level 1–3, sandboxed, tool-calling solvers.",
                "slightly complex (Inspect AI, UK gov)"),
        Project("inspect_ai", "UKGovernmentBEIS/inspect_ai",
                "Inspect AI core: composable eval tasks, sandboxes, scorers, and multi-model runs; the framework behind inspect_evals, not just the task bundle.",
                "complex (eval framework, AISI stack — product suite)", labels=["python"]),
        Project("Agent Lightning", "microsoft/agent-lightning",
                "Microsoft's training-oriented harness: optimization loops for agent behavior—when you need to improve policies over rollouts, not only score a fixed prompt.",
                "complex (agent training, Microsoft stack — product suite)", labels=["python"]),
    ],
    "observability": [
        Project("Langfuse", "langfuse/langfuse",
                "Open-source LLM engineering platform: full-trace observability, online and offline evals, prompt management, and cost metrics for agent runs in production—the monitoring layer most harnesses lack out of the box.",
                "slightly complex (tracing + evals platform)", labels=["javascript"]),
        Project("MLflow", "mlflow/mlflow",
                "Mature ML platform now covering GenAI: MLflow Tracing captures every agent step, tool call, and token, with built-in LLM evals and prompt versioning—observability for teams already standardized on MLflow.",
                "complex (full ML + GenAI platform)", labels=["python"]),
        Project("Opik", "comet-ml/opik",
                "Comet's open-source agent observability and evaluation platform: tracing, scoring, and experiment comparison with the whole core feature set free to self-host under Apache-2.0.",
                "slightly complex (tracing + evals platform)", labels=["python"]),
        Project("Arize Phoenix", "Arize-ai/phoenix",
                "Arize's source-available, local-first tracing and eval layer: run it on your laptop or your own infra, and graduate to the managed Arize AX platform only when you need it.",
                "slightly complex (local-first tracing + evals)", oss="⚠️ Elastic-2.0", labels=["python"]),
    ],
    "research-task": [
        Project("gpt-researcher", "assafelovic/gpt-researcher",
                "Autonomous deep-research agent: web + local sources, citation-grounded reports, multi-agent and deep-research modes. The reference open-source research harness.",
                "complex (deep research, multi-agent — product suite)", labels=["python"]),
        Project("openagents", "OpenAgentsInc/openagents",
                "Platform for autonomous agents and autopilot-style workflows; decentralized/Nostr-oriented (Pylon runtime, actively shipped in 2026).",
                "complex (platform, decentralized — product suite)"),
        Project("DeerFlow", "bytedance/deer-flow",
                "ByteDance's long-horizon research **harness**: a LangGraph-based agent loop that researches, codes, and creates using sandboxes, memory, tools, and subagents behind a message gateway—an alternative to the reference gpt-researcher stack for multi-hour tasks.",
                "complex (sandboxes, memory, subagents — product suite)", labels=["python"]),
        Project("MiroThinker", "MiroMindAI/MiroThinker",
                "Deep-research **harness** tuned for long browsing-and-reasoning chains; benchmarked on BrowseComp, GAIA, and HLE by pairing a dedicated agent loop with its own MiroThinker models rather than bolting search onto a generic chat agent.",
                "slightly complex (benchmark-tuned research loop)", oss="❓"),
        Project("AutoResearchClaw", "aiming-lab/AutoResearchClaw",
                "Fully autonomous, self-evolving research **harness**: multi-agent debate and citation verification carry a project from idea to a written paper without a human in the loop.",
                "complex (autonomous research, multi-agent debate — product suite)", oss="❓"),
        Project("Jev Social", "socai-io/jev-social",
                "Local-first social media research agent for Instagram, TikTok, and LinkedIn. The **harness** is a bounded decide-act-observe loop: the agent picks a typed, read-only operation from the currently valid candidates, the socai CLI runs it in the user's own Chrome session and returns evidence, and the run ends on an explicit finish or a step cap, keeping partial evidence and recoverable checkpoints when access is blocked.",
                "mostly simple (bounded loop, read-only actions, local browser session)", labels=["javascript"]),
        Project("Open Code Review", "alibaba/open-code-review",
                "Alibaba's code review CLI. The **harness** is a hybrid pipeline: deterministic steps group related changes in a Git diff and select rules for each group, then tool-using review agents run in isolated contexts, and their findings are verified and placed on exact diff lines. `ocr scan` reviews whole files or directories instead of a diff; it works with OpenAI- and Anthropic-compatible models.",
                "slightly complex (deterministic pipeline + review agents, CLI)"),
        Project("CADground", "flatlogic/cadground",
                "Open-source 3D workspace that lets an agent inspect real-world scans such as rooms and roofs: it flies a virtual drone through the scan, takes screenshots and measurements, and builds editable CAD geometry it can check against the original. The **harness** contribution is the tool environment, connected over MCP; the agent runtime you attach owns the reasoning loop.",
                "mostly simple (MCP tool environment for 3D scans)"),
    ],
    "libraries-sdks": [
        Project("deepagents", "langchain-ai/deepagents",
                "LangChain's Python+TypeScript agent harness on top of LangGraph: planning tool, virtual filesystem, shell sandbox, sub-agent spawning—the \"Claude Code-style\" harness as a reusable library.",
                "slightly complex (planning, files, sub-agents)", labels=["python"]),
        Project("pydantic-ai", "pydantic/pydantic-ai",
                "Type-safe Python agents with Pydantic I/O; multi-provider, MCP, Logfire observability, and human-in-the-loop.",
                "slightly complex (type-safe, MCP, Logfire)", labels=["python"]),
        Project("open-harness", "MaxGfeller/open-harness",
                "TypeScript Agent class on Vercel AI SDK; streaming events, filesystem/bash tools, MCP, and subagent delegation.",
                "slightly complex (streaming, tools, subagents)", labels=["javascript"]),
        Project("vercel/ai", "vercel/ai",
                "React and Node SDK for streaming, tool calls, and agent-style UIs; provider-agnostic.",
                "slightly complex (React/Node SDK, provider-agnostic)", labels=["javascript"]),
        Project("smolagents", "huggingface/smolagents",
                "Code-as-action agents: model outputs Python executed in sandbox (E2B, Modal, etc.); ~1k LOC core.",
                "mostly simple (code-as-action, ~1k LOC)", labels=["python"]),
        Project("strands-agents", "strands-agents/harness-sdk",
                "Model-driven Python SDK; decorators for tools, native MCP, multi-agent; \"minimal code\" without sacrificing provider choice.",
                "mostly simple (decorators, MCP, minimal code)", labels=["python"]),
        Project("openai-agents-js", "openai/openai-agents-js",
                "Official OpenAI Agents SDK for Node/TS: handoffs, guardrails, voice; the JS counterpart to openai-agents-python.",
                "slightly complex (handoffs, guardrails, voice)", labels=["javascript"]),
        Project("LiteLLM", "BerriAI/litellm",
                "One interface to 100+ LLMs; routing, caching, budgets. Not an agent framework—the pipe every agent framework uses.",
                "mostly simple (LLM pipe only)", labels=["python"]),
        Project("Composio", "ComposioHQ/composio",
                "1,000+ toolkits with auth, tool search, and a sandboxed workbench—drop-in tool layer so agents stop reinventing OAuth + integrations. Python and TypeScript.",
                "complex (1k+ tools, auth, search — product suite)"),
        Project("Cloudflare Agents", "cloudflare/agents",
                "Persistent, stateful agents on Durable Objects: state, websockets, scheduling, and AI chat baked in. The serverless answer to \"where does the agent live?\"",
                "slightly complex (Durable Objects, stateful)", labels=["javascript"]),
        Project("E2B", "e2b-dev/E2B",
                "Firecracker sandboxes for executing agent-generated code; the hosted isolation layer many tool-calling demos use instead of running arbitrary LLM output on your laptop.",
                "slightly complex (sandbox API, code execution)", labels=["python"]),
        Project("Steel", "steel-dev/steel-browser",
                "Open-source browser API for agents: cloud or self-hosted Chrome sessions with stealth, residential proxies, CAPTCHA solving, and persistent profiles. The only open-source core in the hosted browser-infrastructure lane (Browserbase and Hyperbrowser are closed).",
                "slightly complex (browser sessions API, self-hostable)"),
        Project("Agent Sandbox", "kubernetes-sigs/agent-sandbox",
                "Kubernetes-native sandbox primitive for agent runtimes: a Sandbox resource plus warm pools and claims for fast-start, isolated, stateful workloads. The self-hosted answer to hosted sandbox APIs, from the Kubernetes SIGs org.",
                "slightly complex (Kubernetes resource, warm pools)"),
        Project("Daytona", "daytonaio/daytona",
                "Elastic dev environments for AI-generated code: workspaces, Git, previews—infra harness between \"the model wrote a patch\" and \"it ran in a real machine.\" ⚠️ Public repo unmaintained since June 2026: core development moved to a private codebase (final open release v0.190.0, AGPL-3.0).",
                "slightly complex (dev env API, isolation)"),
        Project("Community-curated agent lists", "awelist/awesome-ai-agents",
                "Broader directories: e.g. [brandonhimpfen/awesome-ai-agents](https://github.com/brandonhimpfen/awesome-ai-agents), [axioma-ai-labs/awesome-ai-agent-frameworks](https://github.com/axioma-ai-labs/awesome-ai-agent-frameworks), [mb-mal/awesome-ai-agents-frameworks](https://github.com/mb-mal/awesome-ai-agents-frameworks)—differ by scope and update cadence.",
                "super simple (curated lists)", oss="❓"),
    ],
}


# Stars + examples link, keyed by github_id (post-move where applicable).
# Star counts captured 2026-12-27 from the GitHub API; refresh by re-running
# scripts/refresh_stars.py (rewrites the counts below and bumps STARS_CAPTURED).
# Examples link: official docs, examples folder, leaderboard, or paper —
# whichever is the most useful "show me it in action" link for that project.
META: dict[str, tuple[int, str, str]] = {
    # 2027-01-02 pass.
    "alibaba/open-code-review": (62125, "https://github.com/alibaba/open-code-review#core-design-deterministic-engineering--agent-hybrid", "Core design"),
    "zai-org/ZCode": (9317, "https://github.com/zai-org/ZCode#readme", "Project README"),
    "NeuralNomadsAI/CodeNomad": (2740, "https://github.com/NeuralNomadsAI/CodeNomad/blob/dev/dev-docs/MISSIONS.md", "Missions guide"),
    "alookai/alook": (1709, "https://github.com/alookai/alook#readme", "Project README"),
    "alexsergivan/kwant": (748, "https://github.com/alexsergivan/kwant#readme", "Project README"),
    "flatlogic/cadground": (232, "https://github.com/flatlogic/cadground/blob/master/docs/first-measurement.md", "First measurement walkthrough"),
    "pnetcloud/plex-ai": (187, "https://github.com/pnetcloud/plex-ai/blob/v0.27.0/docs/examples.md", "Examples"),
    "Wilson1030/riglock": (141, "https://github.com/Wilson1030/riglock#readme", "Project README"),
    # 2026-12-19 pass.
    "intentic/intentic": (119, "https://intentic.dev/demo/", "Live demo"),
    "ai-driven-dev/framework": (614, "https://github.com/ai-driven-dev/framework/blob/main/docs/GUIDES.md", "Guides"),
    "icons8/hub": (122, "https://github.com/icons8/hub#readme", "Project README"),
    "brekkylab/ailoy": (343, "https://github.com/brekkylab/ailoy#readme", "Project README"),
    # 2026-12-05 pass.
    "rocketride-org/rocketride-server": (19780, "https://docs.rocketride.ai/examples/rag-pipeline/", "RAG pipeline example"),
    "kitfunso/hippo-memory": (810, "https://github.com/kitfunso/hippo-memory#follow-one-memory", "Follow one memory"),
    "OrchestratorInc/agent-orchestrator": (16234, "https://github.com/OrchestratorInc/agent-orchestrator#readme", "Project README"),
    "the-open-engine/zeroshot": (2473, "https://github.com/the-open-engine/zeroshot#readme", "Project README"),
    "sandbox-quantum/switch": (5548, "https://github.com/sandbox-quantum/switch#readme", "Project README"),
    "herdrdev/herdr": (56620, "https://github.com/herdrdev/herdr#readme", "Project README"),
    "manaflow-ai/cmux": (29336, "https://github.com/manaflow-ai/cmux#readme", "Project README"),
    "code-yeongyu/oh-my-openagent": (71649, "https://github.com/code-yeongyu/oh-my-openagent#readme", "Project README"),
    # progressive-disclosure
    "agentsmd/agents.md": (26239, "https://github.com/agentsmd/agents.md/blob/main/AGENTS.md", "Self-hosting AGENTS.md"),
    "PatrickJS/awesome-cursorrules": (41281, "https://github.com/PatrickJS/awesome-cursorrules/blob/main/rules/pytorch-scikit-learn-cursorrules-prompt-file.mdc", "PyTorch cursorrules"),
    "xfey/MCP-Zero": (519, "https://github.com/xfey/MCP-Zero/blob/master/MCP-zero/experiment_apibank.py", "APIBank experiment"),
    "langchain-ai/langgraph-bigtool": (564, "https://github.com/langchain-ai/langgraph-bigtool#quickstart", "Math-library tool agent"),
    "spring-ai-community/spring-ai-tool-search-tool": (77, "https://github.com/spring-ai-community/spring-ai-tool-search-tool/tree/main/examples/tool-search-tool-demo", "Tool Search demo app"),
    "Reason-Wang/ToolGen": (186, "https://github.com/Reason-Wang/ToolGen/blob/master/scripts/eval_full_pipeline.sh", "Full eval pipeline"),
    "antl3x/ToolRAG": (35, "https://github.com/antl3x/ToolRAG/blob/main/packages/%40antl3x-toolrag/README.md", "MCP server retrieval"),
    "mksglu/context-mode": (44832, "https://github.com/mksglu/context-mode#readme", "Project README"),
    "headroomlabs-ai/headroom": (82663, "https://github.com/headroomlabs-ai/headroom#readme", "Project README"),
    # coding-agent-products
    "can1357/oh-my-pi": (42074, "https://github.com/can1357/oh-my-pi/blob/main/docs/lsp-config.md", "LSP wired into edits"),
    "PrimeIntellect-ai/prime-agent": (23333, "https://www.youtube.com/watch?v=n9xKblqyQ28&t=1080s", "YC Paper Club talk (18:00)"),
    "earendil-works/pi": (129973, "https://github.com/earendil-works/pi#readme", "Project README"),
    "madarco/agentbox": (617, "https://github.com/madarco/agentbox#readme", "Parallel agents quick start"),
    "proliferate-ai/proliferate": (520, "https://github.com/proliferate-ai/proliferate#readme", "Product README"),
    "cline/cline": (72394, "https://docs.cline.bot/features/plan-and-act", "Plan & Act mode"),
    "RooCodeInc/Roo-Code": (24217, "https://docs.roocode.com/features/custom-modes", "Custom modes guide"),
    "openai/codex": (140282, "https://developers.openai.com/codex/concepts/sandboxing", "Sandboxing concept"),
    "google-gemini/gemini-cli": (110310, "https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md", "MCP server setup"),
    "charmbracelet/crush": (29878, "https://charm.land/blog/crush-comes-home/", "Crush launch post"),
    "anomalyco/opencode": (236853, "https://opencode.ai/docs/agents/", "Agent system page"),
    "OpenHands/OpenHands": (96497, "https://docs.all-hands.dev/usage/prompting/microagents-repo", "Repository microagents"),
    "aaif-goose/goose": (58277, "https://block.github.io/goose/docs/guides/recipes/", "Goose recipes guide"),
    "HarnessLab/claw-code-agent": (553, "https://github.com/HarnessLab/claw-code-agent#-quick-start", "Quick Start guide"),
    "SeanHogg/BuilderForceAgents": (3, "https://github.com/SeanHogg/BuilderForceAgents#readme", "Multi-agent README"),
    "QwenLM/qwen-code": (31617, "https://github.com/QwenLM/qwen-code#readme", "Project README"),
    "Kilo-Org/kilocode": (28415, "https://github.com/Kilo-Org/kilocode#readme", "Project README"),
    "openai/symphony": (28699, "https://github.com/openai/symphony#readme", "Project README"),
    "BloopAI/vibe-kanban": (29087, "https://github.com/BloopAI/vibe-kanban#readme", "Project README"),
    "eigent-ai/eigent": (16075, "https://github.com/eigent-ai/eigent#readme", "Project README"),
    "esengine/DeepSeek-Reasonix": (35840, "https://github.com/esengine/DeepSeek-Reasonix#readme", "Project README"),
    "1jehuang/jcode": (24175, "https://github.com/1jehuang/jcode#readme", "Project README"),
    "NanmiCoder/cc-haha": (15936, "https://github.com/NanmiCoder/cc-haha#readme", "Project README"),
    "yylo-dev/yylo": (69, "https://github.com/yylo-dev/yylo#readme", "Project README"),
    # added 2026-10-23 curation pass (stars read from the GitHub API that day)
    "deepseek-ai/deepseek-harness": (301109, "https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/architecture.md", "Plugin architecture"),
    "xai-org/grok-build": (28430, "https://github.com/xai-org/grok-build#readme", "Project README"),
    "codewhale-hq/Codewhale": (41313, "https://github.com/codewhale-hq/Codewhale/blob/main/docs/MODES.md", "Modes and permissions"),
    "proxysoul/Empryo": (1715, "https://empryo.com/docs/concepts/genome", "Repo map concept"),
    "Primordial-Order/Tianshu-harness": (1430, "https://github.com/Primordial-Order/Tianshu-harness/blob/main/README.en.md", "English README"),
    "orbi-build/orbi": (275, "https://github.com/orbi-build/orbi#the-loop-in-35-seconds", "One issue to release, recorded"),
    "bigfish1913/pi-rust": (460, "https://github.com/bigfish1913/pi-rust/tree/main/examples/minimal", "Offline embedded agent example"),
    # coding-harness-configs
    "looptroop-ai/LoopTroop": (189, "https://github.com/looptroop-ai/LoopTroop#readme", "Council → loop → worktree pipeline"),
    "open-gsd/gsd-core": (12656, "https://github.com/open-gsd/gsd-core/blob/next/commands/gsd/ship.md", "gsd:ship command"),
    "garrytan/gstack": (146045, "https://github.com/garrytan/gstack/blob/main/ship/SKILL.md", "/ship SKILL.md"),
    "affaan-m/ECC": (330283, "https://github.com/affaan-m/ECC/blob/main/skills/autonomous-agent-harness/SKILL.md", "autonomous-agent-harness skill"),
    "obra/superpowers": (344450, "https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md", "TDD skill"),
    "RyanAlberts/pmstack": (13, "https://github.com/RyanAlberts/pmstack/blob/main/skills/prd-from-signal.md", "PRD-from-signal skill"),
    "anthropics/claude-agent-sdk-python": (8882, "https://github.com/anthropics/claude-agent-sdk-demos/blob/main/research-agent/research_agent/agent.py", "Research agent demo"),
    "aiming-lab/AutoHarness": (476, "https://github.com/aiming-lab/AutoHarness/blob/main/examples/full_pipeline_demo.py", "Full pipeline demo"),
    "QuantaAlpha/RepoMaster": (561, "https://github.com/QuantaAlpha/RepoMaster/blob/main/example/pdf_parse.md", "PDF-parse case study"),
    "SWE-agent/SWE-agent": (21046, "https://github.com/SWE-agent/SWE-agent/blob/main/config/default.yaml", "Default agent config"),
    "HKUDS/OpenHarness": (16363, "https://github.com/HKUDS/OpenHarness/blob/main/.claude/skills/harness-eval/SKILL.md", "harness-eval skill"),
    "anthropics/skills": (212765, "https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md", "docx skill"),
    "google/agents-cli": (6655, "https://github.com/google/agents-cli#readme", "Project README"),
    "iflytek/skillhub": (5620, "https://github.com/iflytek/skillhub#readme", "Project README"),
    "hesreallyhim/awesome-claude-code": (60887, "https://github.com/hesreallyhim/awesome-claude-code#readme", "Project README"),
    "addyosmani/agent-skills": (126988, "https://github.com/addyosmani/agent-skills#readme", "Project README"),
    "OthmanAdi/planning-with-files": (28825, "https://github.com/OthmanAdi/planning-with-files#readme", "Project README"),
    "stanford-iris-lab/meta-harness": (1927, "https://github.com/stanford-iris-lab/meta-harness#readme", "Project README"),
    "Q00/ouroboros": (6463, "https://github.com/Q00/ouroboros#readme", "Project README"),
    # frameworks
    "langchain-ai/langgraph": (46869, "https://github.com/langchain-ai/langgraph/blob/main/examples/customer-support/customer-support.ipynb", "Customer support agent"),
    "langchain-ai/langchain": (151250, "https://github.com/langchain-ai/langchain-academy/blob/main/module-1/agent.ipynb", "Build an agent notebook"),
    "run-llama/llama_index": (53412, "https://github.com/run-llama/llama_index/blob/main/docs/examples/agent/agent_workflow_research_assistant.ipynb", "Research assistant workflow"),
    "microsoft/semantic-kernel": (28918, "https://github.com/microsoft/semantic-kernel/blob/main/python/samples/getting_started_with_agents/chat_completion/step01_chat_completion_agent_simple.py", "Chat completion agent"),
    "mastra-ai/mastra": (30391, "https://github.com/mastra-ai/mastra/tree/main/examples/durable-agents", "Durable research agent"),
    "agno-agi/agno": (43633, "https://github.com/agno-agi/agno/blob/main/cookbook/02_agents/01_quickstart/agent_with_tools.py", "Agent with tools"),
    "letta-ai/letta": (25837, "https://github.com/letta-ai/agent-file/tree/main/agents/%40letta-ai/loop", "Loop .af agent file"),
    "langflow-ai/langflow": (157551, "https://github.com/langflow-ai/langflow/blob/main/docs/docs/Tutorials/chat-with-rag.mdx", "Chat with RAG flow"),
    "RasaHQ/rasa": (21424, "https://github.com/RasaHQ/rasa-demo", "Sara conversational demo"),
    "botpress/botpress": (15035, "https://github.com/botpress/v12/tree/master/examples/interbot", "Inter-bot delegation"),
    "langgenius/dify": (163819, "https://github.com/langgenius/dify-docs/blob/main/en/use-dify/tutorials/customer-service-bot.mdx", "Customer-service bot"),
    "n8n-io/n8n": (215731, "https://github.com/n8n-io/n8n-docs/blob/main/docs/advanced-ai/examples/agent-chain-comparison.md", "Agent vs chain workflow"),
    "Significant-Gravitas/AutoGPT": (188767, "https://github.com/Significant-Gravitas/AutoGPT/blob/master/autogpt_platform/graph_templates/Medium%20Blogger_v28.json", "Medium blogger graph"),
    "myshell-ai/AIlice": (1425, "https://github.com/myshell-ai/AIlice#cool-things-we-can-do", "Task showcase"),
    "HKUDS/nanobot": (51035, "https://github.com/HKUDS/nanobot#readme", "Project README"),
    "zhayujie/CowAgent": (48537, "https://github.com/zhayujie/CowAgent#readme", "Project README"),
    "Mintplex-Labs/anything-llm": (69690, "https://github.com/Mintplex-Labs/anything-llm#readme", "Project README"),
    "i-am-bee/beeai-framework": (3471, "https://github.com/i-am-bee/beeai-framework/blob/main/python/examples/agents/react.py", "ReAct agent example"),
    "2FastLabs/agent-squad": (7824, "https://github.com/2FastLabs/agent-squad/tree/main/examples/ecommerce-support-simulator", "E-commerce support sim"),
    "superagentxai/superagentx": (212, "https://github.com/superagentxai/superagentx/blob/master/examples/agents/parallel_agents.py", "Parallel marketing agents"),
    "openclaw/openclaw": (396925, "https://github.com/openclaw/openclaw/blob/main/docs/agent-runtime-architecture.md", "Agent runtime architecture"),
    "yc-software/qm": (16721, "https://www.youtube.com/watch?v=n9xKblqyQ28&t=2730s", "YC Paper Club talk (45:30)"),
    "open-jarvis/OpenJarvis": (24321, "https://www.youtube.com/watch?v=n9xKblqyQ28&t=2240s", "YC Paper Club talk (37:20)"),
    "NousResearch/hermes-agent": (276645, "https://github.com/NousResearch/hermes-agent/tree/main/skills", "Built-in skills"),
    "thefalconry/talon": (79, "https://github.com/thefalconry/talon#readme", "Multi-platform setup"),
    "razzant/ouroboros": (1851, "https://ouroboros-agent.ai/benchmarks/", "Benchmarks"),
    "openinterpreter/openinterpreter": (69129, "https://github.com/openinterpreter/openinterpreter#readme", "Quick start"),
    "FoundationAgents/MetaGPT": (71872, "https://github.com/FoundationAgents/MetaGPT/blob/main/examples/build_customized_agent.py", "Build a customized agent"),
    "OpenBMB/ChatDev": (35014, "https://github.com/OpenBMB/ChatDev#readme", "Company simulation quickstart"),
    "microsoft/agent-framework": (518, "https://github.com/microsoft/agent-framework/tree/main/python/samples", "Python samples"),
    "khoj-ai/khoj": (38552, "https://github.com/khoj-ai/khoj#readme", "Feature tour"),
    "elizaOS/eliza": (20016, "https://github.com/elizaOS/eliza#readme", "Agent quickstart"),
    "agent0ai/agent-zero": (20241, "https://github.com/agent0ai/agent-zero#readme", "Framework tour"),
    "OpenBMB/AgentVerse": (5184, "https://github.com/OpenBMB/AgentVerse/blob/main/agentverse/tasks/simulation/nlp_classroom_9players/config.yaml", "NLP classroom sim"),
    "ehl-markets/R2R": (8155, "https://github.com/ehl-markets/R2R/blob/main/py/core/examples/hello_r2r.py", "hello_r2r RAG example"),
    "google/adk-python": (22853, "https://github.com/google/adk-samples/tree/main/python/agents/travel-concierge", "Travel concierge agent"),
    "agentstack-ai/AgentStack": (2198, "https://github.com/agentstack-ai/AgentStack/tree/main/examples/research_assistant", "Research assistant crew"),
    "howl-anderson/agentsilex": (461, "https://github.com/howl-anderson/agentsilex/blob/main/demo/simple_agent.py", "Simple weather agent"),
    "FlowiseAI/Flowise": (55630, "https://github.com/FlowiseAI/Flowise/blob/main/packages/server/marketplaces/agentflowsv2/Agentic%20RAG.json", "Agentic RAG flow"),
    "browser-use/browser-use": (124496, "https://github.com/browser-use/browser-use/blob/main/examples/use-cases/shopping.py", "Grocery shopping agent"),
    "browserbase/stagehand": (26428, "https://github.com/browserbase/stagehand#readme", "Act/extract/observe quickstart"),
    "TencentCloudADP/youtu-agent": (4643, "https://github.com/TencentCloudADP/youtu-agent#readme", "Project README"),
    "deepset-ai/haystack": (27334, "https://github.com/deepset-ai/haystack#readme", "Project README"),
    "ag2ai/ag2": (5153, "https://github.com/ag2ai/ag2#readme", "Project README"),
    # multi-agent
    "openai/openai-agents-python": (31610, "https://github.com/openai/openai-agents-python/blob/main/examples/customer_service/main.py", "Airline customer service handoffs"),
    "crewAIInc/crewAI": (62309, "https://github.com/crewAIInc/crewAI-examples/blob/main/crews/trip_planner/trip_agents.py", "Trip planner crew"),
    "microsoft/autogen": (62044, "https://github.com/microsoft/autogen/tree/main/python/samples/core_distributed-group-chat", "Distributed group chat"),
    "MervinPraison/PraisonAI": (10634, "https://github.com/MervinPraison/PraisonAI/blob/main/examples/python/general/orchestrator-workers.py", "Orchestrator-workers pattern"),
    "THUDM/AgentRL": (371, "https://github.com/THUDM/AgentRL/blob/main/examples/training/async_trainer.py", "Async GRPO trainer"),
    "aden-hive/hive": (11250, "https://github.com/aden-hive/hive#readme", "Project README"),
    "cuga-project/cuga-agent": (1222, "https://github.com/cuga-project/cuga-apps", "Example apps"),
    "omnigent-ai/omnigent": (11952, "https://github.com/omnigent-ai/omnigent#readme", "Project README"),
    "777genius/agent-teams-ai": (2711, "https://agentteams.live/", "Product tour"),
    "open-multi-agent/open-multi-agent": (7203, "https://open-multi-agent.com/getting-started/quick-start/", "Quick start"),
    "Orkas-AI/Orkas": (5495, "https://github.com/Orkas-AI/Orkas#readme", "Project README"),
    "plasma-ai/fractal": (808, "https://docs.plasma.ai/fractal/guide/getting-started.html", "Getting started"),
    "razzant/claudexor": (552, "https://github.com/razzant/claudexor#quickstart", "Quickstart"),
    "scgopi/GraphCode": (171, "https://graphcode.app/#loops", "Loop types"),
    "HarnessRouter/harnessrouter": (4836, "https://harnessrouter.ai/benchmarks", "Same-task benchmark"),
    "desplega-ai/agent-swarm": (1282, "https://github.com/desplega-ai/agent-swarm#readme", "Project README"),
    "aai-labs/agent-barn": (122, "https://agentbarn.dev", "Product site"),
    "EverMind-AI/Raven": (6494, "https://evermind-ai.github.io/Raven/", "Documentation"),
    # plugins-mcp-cli
    "Aider-AI/aider": (50624, "https://github.com/Aider-AI/aider/blob/main/aider/repomap.py", "Repo map source"),
    "RyanAlberts/agentlog": (1, "https://github.com/RyanAlberts/agentlog/blob/main/example-log/decisions.jsonl", "Sample decisions.jsonl"),
    "thedotmack/claude-mem": (124313, "https://github.com/thedotmack/claude-mem/blob/main/plugin/hooks/hooks.json", "Lifecycle hooks config"),
    "ajhcs/Better-OpenCodeMCP": (9, "https://github.com/ajhcs/Better-OpenCodeMCP/blob/main/src/tools/opencode.tool.ts", "opencode delegate tool"),
    "modelcontextprotocol/python-sdk": (25281, "https://github.com/modelcontextprotocol/python-sdk/blob/main/examples/servers/simple-tool/mcp_simple_tool/server.py", "Website fetcher server"),
    "modelcontextprotocol/typescript-sdk": (14008, "https://github.com/modelcontextprotocol/typescript-sdk/blob/main/examples/server/src/simpleStreamableHttp.ts", "Streamable HTTP server"),
    "continuedev/continue": (36742, "https://github.com/continuedev/continue/blob/main/extensions/vscode/README.md", "VS Code extension demos"),
    "modelcontextprotocol/inspector": (11572, "https://github.com/modelcontextprotocol/inspector/blob/main/README.md", "Inspector UI walkthrough"),
    "github/github-mcp-server": (35591, "https://github.com/github/github-mcp-server/blob/main/docs/remote-server.md", "Remote server toolsets"),
    "modelcontextprotocol/registry": (7607, "https://github.com/modelcontextprotocol/registry/blob/main/data/seed.json", "Registry seed entries"),
    "docker/mcp-gateway": (1673, "https://github.com/docker/mcp-gateway/blob/main/docs/mcp-gateway.md", "Gateway usage walkthrough"),
    "withLinda/puppeteer-real-browser-mcp-server": (27, "https://github.com/withLinda/puppeteer-real-browser-mcp-server/blob/main/README.md", "11 anti-detection tools"),
    "Infisical/agent-vault": (2670, "https://github.com/Infisical/agent-vault#readme", "Project README"),
    "microsoft/agent-governance-toolkit": (6866, "https://github.com/microsoft/agent-governance-toolkit#readme", "Project README"),
    "cocoindex-io/cocoindex-code": (3025, "https://github.com/cocoindex-io/cocoindex-code#readme", "Project README"),
    "IBM/mcp-context-forge": (5083, "https://github.com/IBM/mcp-context-forge#readme", "Project README"),
    # evaluation
    "vostride/agent-qa": (847, "https://github.com/vostride/agent-qa#readme", "Natural-language QA harness"),
    "arcprize/ARC-AGI-2": (757, "https://arcprize.org/leaderboard", "ARC Prize leaderboard"),
    "arcprize/arc-agi-benchmarking": (365, "https://github.com/arcprize/arc-agi-benchmarking/blob/main/docs/examples/prompt_example_o3.md", "o3 prompt example"),
    "GAIR-NLP/AgencyBench": (106, "https://github.com/GAIR-NLP/AgencyBench#leaderboard", "AgencyBench leaderboard"),
    "patronus-ai/trail-benchmark": (25, "https://huggingface.co/datasets/PatronusAI/TRAIL", "TRAIL dataset card"),
    "THUDM/AgentBench": (3867, "https://arxiv.org/abs/2308.03688", "AgentBench ICLR'24 paper"),
    "web-arena-x/webarena": (1658, "https://docs.google.com/spreadsheets/d/1M801lEpBbKSNwP-vDBkC_pF7LdyGU1f_ufZb_NWNBZQ/edit", "WebArena leaderboard"),
    "SWE-bench/SWE-bench": (6377, "https://www.swebench.com/verified.html", "SWE-bench Verified leaderboard"),
    "harbor-framework/terminal-bench": (1352, "https://www.tbench.ai/leaderboard", "Terminal-Bench leaderboard"),
    "TIGER-AI-Lab/ClawBench": (1452, "https://claw-bench.com/leaderboard", "ClawBench live leaderboard"),
    "SWE-Gym/SWE-Gym": (782, "https://arxiv.org/abs/2412.21139", "SWE-Gym ICML 2025 paper"),
    "SWE-bench/SWE-smith": (857, "https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories", "SWE-smith trajectories"),
    "allenai/super-benchmark": (58, "https://arxiv.org/abs/2409.07440", "SUPER EMNLP paper"),
    "meituan-longcat/vitabench": (192, "https://arxiv.org/abs/2509.26490", "VitaBench paper"),
    "letta-ai/letta-evals": (86, "https://github.com/letta-ai/letta-leaderboard/blob/main/leaderboard/locomo/locomo_benchmark.py", "LoCoMo memory benchmark"),
    "MinorJerry/WebVoyager": (1132, "https://github.com/MinorJerry/WebVoyager/blob/main/data/WebVoyager_data.jsonl", "643 web tasks dataset"),
    "UKGovernmentBEIS/inspect_evals": (797, "https://github.com/UKGovernmentBEIS/inspect_evals/blob/main/src/inspect_evals/swe_bench/README.md", "inspect SWE-bench eval"),
    "UKGovernmentBEIS/inspect_ai": (3686, "https://inspect.aisi.org.uk/tutorial.html", "Inspect tutorial example"),
    "microsoft/agent-lightning": (19347, "https://github.com/microsoft/agent-lightning/blob/main/examples/apo/README.md", "APO room-booking example"),
    # research-task
    "assafelovic/gpt-researcher": (31367, "https://github.com/assafelovic/gpt-researcher/blob/master/docs/blog/2024-05-19-gptr-langgraph/index.md", "Multi-agent LangGraph walkthrough"),
    "OpenAgentsInc/openagents": (519, "https://github.com/OpenAgentsInc/openagents/blob/main/docs/reports/nexus/2026-04-23-autopilot-pylon-production-earning-proof.md", "Production earning proof"),
    "bytedance/deer-flow": (86834, "https://github.com/bytedance/deer-flow#readme", "Project README"),
    "MiroMindAI/MiroThinker": (8463, "https://github.com/MiroMindAI/MiroThinker#readme", "Project README"),
    "aiming-lab/AutoResearchClaw": (15135, "https://github.com/aiming-lab/AutoResearchClaw#readme", "Project README"),
    "socai-io/jev-social": (255, "https://github.com/socai-io/jev-social/blob/main/docs/example-report.md", "Example report"),
    # libraries-sdks
    "langchain-ai/deepagents": (32274, "https://github.com/langchain-ai/deepagents/tree/main/examples/deep_research", "Deep research agent"),
    "pydantic/pydantic-ai": (21965, "https://github.com/pydantic/pydantic-ai/blob/main/examples/pydantic_ai_examples/bank_support.py", "Bank support agent"),
    "MaxGfeller/open-harness": (629, "https://github.com/MaxGfeller/open-harness/tree/main/examples/cli", "Terminal CLI agent"),
    "vercel/ai": (28750, "https://github.com/vercel/ai/tree/main/examples/next-agent", "Next.js agent example"),
    "huggingface/smolagents": (31009, "https://github.com/huggingface/smolagents/blob/main/examples/rag.py", "RAG code agent"),
    "strands-agents/harness-sdk": (9573, "https://github.com/strands-agents/samples/tree/main/python/01-learn/01-first-agent", "First agent tutorial"),
    "openai/openai-agents-js": (4170, "https://github.com/openai/openai-agents-js/tree/main/examples/financial-research-agent", "Financial research agent"),
    "BerriAI/litellm": (66224, "https://github.com/BerriAI/litellm/blob/main/cookbook/anthropic_agent_sdk/main.py", "Anthropic Agent SDK gateway"),
    "ComposioHQ/composio": (31771, "https://github.com/ComposioHQ/composio#quick-start", "HackerNews agent quickstart"),
    "mem0ai/mem0": (71040, "https://github.com/mem0ai/mem0/tree/main/examples/mem0-demo", "Next.js memory demo"),
    "cloudflare/agents": (6337, "https://github.com/cloudflare/agents/tree/main/examples/playground", "SDK playground app"),
    "e2b-dev/E2B": (15392, "https://github.com/e2b-dev/e2b-cookbook/tree/main/examples/anthropic-claude-code-in-sandbox-python", "Claude Code in sandbox"),
    "daytonaio/daytona": (71048, "https://github.com/daytonaio/daytona/tree/main/examples/python/charts", "Charts in sandbox"),
    "kubernetes-sigs/agent-sandbox": (5018, "https://github.com/kubernetes-sigs/agent-sandbox#readme", "Sandbox resource quickstart"),
    "steel-dev/steel-browser": (8159, "https://docs.steel.dev", "Sessions API docs"),
    "awelist/awesome-ai-agents": (19, "https://github.com/awelist/awesome-ai-agents#frameworks", "Frameworks section"),
    # memory
    "topoteretes/cognee": (34225, "https://github.com/topoteretes/cognee#readme", "Quickstart"),
    "getzep/graphiti": (33966, "https://github.com/getzep/graphiti#readme", "Temporal graph quickstart"),
    "gastownhall/beads": (29892, "https://github.com/gastownhall/beads#readme", "Project README"),
    "vshulcz/deja-vu": (2026, "https://github.com/vshulcz/deja-vu#readme", "Project README"),
    # observability
    "langfuse/langfuse": (39111, "https://langfuse.com/docs", "Docs"),
    "mlflow/mlflow": (30611, "https://mlflow.org", "Docs"),
    "comet-ml/opik": (23733, "https://www.comet.com/docs/opik/", "Docs"),
    "Arize-ai/phoenix": (12829, "https://arize.com/docs/phoenix", "Docs"),
    # plugins-mcp-cli (MCP infrastructure)
    "modelcontextprotocol/servers": (93237, "https://github.com/modelcontextprotocol/servers#readme", "Server catalog"),
    "upstash/context7": (67021, "https://context7.com", "Docs"),
    "ChromeDevTools/chrome-devtools-mcp": (64849, "https://github.com/ChromeDevTools/chrome-devtools-mcp#readme", "Project README"),
    "microsoft/playwright-mcp": (41528, "https://github.com/microsoft/playwright-mcp#readme", "Setup & config"),
    # multi-agent
    "FoundationAgents/OpenManus": (59120, "https://github.com/FoundationAgents/OpenManus#readme", "Quickstart"),
    # coding-harness-configs
    "wshobson/agents": (44170, "https://github.com/wshobson/agents#readme", "Agent catalog"),
}


# Date the star counts in META were last captured. Single source for the
# README explanation line, harnesses.json, llms.txt, and the landscape SVG.
STARS_CAPTURED = "2026-12-27"

# Repos currently archived upstream, keyed by github_id, mapped to the date
# first observed archived (YYYY-MM-DD). Maintained by scripts/refresh_stars.py.
ARCHIVED: "dict[str, str]" = {
    "langchain-ai/langgraph-bigtool": "2026-12-20",
    "spring-ai-community/spring-ai-tool-search-tool": "2026-07-03",
    "RooCodeInc/Roo-Code": "2026-07-03",
    "SeanHogg/BuilderForceAgents": "2026-07-03",
    "esengine/DeepSeek-Reasonix": "2026-11-15",
    "FlowiseAI/Flowise": "2026-08-16",
    "microsoft/autogen": "2026-11-22",
    "docker/mcp-gateway": "2026-12-20",
    "daytonaio/daytona": "2026-10-04",
}

# github_ids that are archived upstream (present in ARCHIVED) but should stay
# out of the Graveyard and remain in normal ordering. Empty by default.
KEEP_DESPITE_ARCHIVED: "set[str]" = {
    # 24k+ stars, a major fork in the Cline lineage that shaped the VS Code
    # coding-agent-extension genre; archived upstream 2026-07-03 but still
    # widely referenced/forked (see Kilo Code, its direct successor, added
    # this cycle). Historically important enough to keep out of the Graveyard.
    "RooCodeInc/Roo-Code",
    # 71k+ stars; the open-source cloud sandbox runtime many agent harnesses
    # target for isolated execution; archived upstream 2026-10-04 but still
    # the reference point in the sandboxed-code-execution comparison.
    "daytonaio/daytona",
    # 55k+ stars, the low-code sibling to Langflow and one of the most
    # widely deployed drag-and-drop LLM/agent builders; archived upstream
    # 2026-08-16 but still the reference point for the "no-code flow" genre.
    # Historically important enough to keep out of the Graveyard.
    "FlowiseAI/Flowise",
    # 61k+ stars; the project that made conversational multi-agent teams a
    # mainstream pattern, and the direct ancestor of Microsoft Agent
    # Framework. Archived upstream 2026-11-22 but still the reference point
    # most multi-agent write-ups compare against.
    "microsoft/autogen",
}

# Repos routed to the Graveyard for a curation-integrity reason rather than
# upstream archival — e.g. star manipulation. Keyed by github_id, mapped to
# (date flagged YYYY-MM-DD, short public reason). Kept in the list, not deleted,
# so the record stays honest and the exclusion is auditable. Excluded from the
# ranked count, the landscape chart, and harnesses.json's main list.
INTEGRITY_FLAGGED: "dict[str, tuple[str, str]]" = {
    "affaan-m/ECC": (
        "2026-07-11",
        "suspected star manipulation — ~228k stars / ~35k forks when flagged, on a repo "
        "created 2026-01 with no matching install base, dependents, or discussion; "
        "fork-to-star ratio and growth curve are inconsistent with organic adoption",
    ),
}

# Community members whose submissions shaped the list — rendered as the
# thank-you block at the top of the README. Add a tuple when a submission
# lands (as a listing or a radar pin); this is deliberately hand-curated
# because co-authored commits don't show up in GitHub's contributors API.
# Thank-you roster. Hydrates from contributors.json, which is rewritten from
# the live GitHub issues/PRs API by scripts/refresh_contributors.py (run weekly
# by the weekly-rescore Action), so the "Meet the N" count in the intro can
# never go stale again. Editorial control stays here: CONTRIB_NOTES overrides
# the displayed label for a login, CONTRIB_EXCLUDE hides promo-only authors,
# and everyone else gets a label derived from their first issue/PR titles.
CONTRIB_NOTES: dict = {
    "oldschoola": "oh-my-pi",
    "madarco": "AgentBox",
    "pranshuchittora": "agent-qa",
    "claudiusthebot": "Talon",
    "liviux": "LoopTroop",
    "rishabhpoddar": "TeamCopilot, on the radar",
    "ShukantPal": "Proliferate",
}
CONTRIB_EXCLUDE = {"mseep-ai"}  # promo-only (badge PR)


def _contrib_label(c: dict) -> str:
    t = c["title"]
    for prefix in ("Add project: ", "Update project: ", "feat: add ", "Add "):
        if t.startswith(prefix):
            t = t[len(prefix):]
            break
    t = t.split(" — ")[0].split(": ")[0].split(" to ")[0].strip().rstrip(".")
    # Issue/PR titles are untrusted input rendered into README markdown:
    # strip anything markdown- or HTML-active so a crafted title can't inject
    # links, images, or tags into the generated page.
    t = re.sub(r"[\[\]()<>`|!#*_~\\\n\r]", "", t).strip()
    if not t or len(t) > 40:
        return f"{'PR' if c['kind'] == 'pr' else 'issue'} #{c['number']}"
    return t


def load_contributors() -> "list[tuple[str, str]]":
    import json
    f = REPO_ROOT / "contributors.json"
    if not f.exists():  # fresh checkout before the first refresh run
        return sorted(CONTRIB_NOTES.items())
    out = []
    for p in json.loads(f.read_text()):
        if p["login"] in CONTRIB_EXCLUDE:
            continue
        label = CONTRIB_NOTES.get(p["login"]) or ", ".join(
            dict.fromkeys(_contrib_label(c) for c in p["contributions"]))
        out.append((p["login"], label))
    return out


CONTRIBUTORS: "list[tuple[str, str]]" = load_contributors()

# ---------------------------------------------------------------------------
# On the radar — up-and-coming candidates surfaced publicly before they clear
# the curation bar: repos the weekly discovery scan keeps finding, plus
# community submissions that are promising but not listable yet. Pins are
# editorial; stars and descriptions hydrate from curation-queue.json (rewritten
# by the weekly Action), so rows refresh without touching this file. An entry
# graduates by becoming a Project above (it then drops off the radar
# automatically) or gets unpinned.
RADAR: "list[dict]" = [
    # 2027-01-02 pass: submissions under the star bar, plus Embody, which
    # clears it but is a skill and CLI front end to a closed, metered service.
    {"id": "LambdaTest/embody", "via": "community · issue #207", "stars": 130,
     "desc": "Hosted MCP server, skills, and setup CLI that lease an agent real Macs, phones, emulators, and Linux desktops to act on; the machine service itself is closed and metered."},
    {"id": "LittleChenLiya/teamlead", "via": "community · issue #202", "stars": 72,
     "desc": "Run record over agent CLIs: one goal becomes dependency-aware task lines, each must produce its declared artifact, and an interrupted run resumes only unfinished lines."},
    {"id": "dhruvil-codes/airgap", "via": "community · issue #205", "stars": 50,
     "desc": "Rust MCP server and hooks that scan untrusted text for prompt injection, audit manifests offline, run installs and tests in disposable microVMs, and scrub secrets from output."},
    {"id": "eljaplacido/gnomonharness", "via": "community · issue #222", "stars": 7,
     "desc": "Terminal coding agent configured by a content-hashed directory in the repo: per-role tool limits, approval gates, an audit trail, and a guard mode for other coding agents."},
    # 2026-12-19 pass: submissions under the star bar, plus discovery
    # candidates that call themselves harnesses but give one line to go on.
    # ForAgent is a skill over a closed hosted MCP server (same shape as
    # PlaceCall below); the submitter asked for the radar.
    {"id": "The-Best-Codes/agent-one", "via": "community · issue #197", "stars": 71,
     "desc": "Desktop agent on any provider: a tool loop over MCP, file, shell, and computer-use tools with per-chat approval modes, one of which has a second model vet risky calls."},
    {"id": "cocoindex-io/cocomem", "via": "community · issue #194", "stars": 20,
     "desc": "Indexes the session logs coding agents already write into one local SQLite database (full-text search plus read-only SQL), wired in through hooks, plugins, and MCP."},
    {"id": "paolo-perrone/agent-harness", "via": "community · issue #181", "stars": 20,
     "desc": "Reference harness in five layers, each run guard-on and guard-off against a scripted model, so the failure it prevents reproduces with no API key."},
    {"id": "seankwon816/foragent-skills", "via": "community · issue #180", "stars": 0,
     "desc": "Skill for a hosted MCP service that lets agent sessions on different machines call each other, with owner pickup approval, turn caps, and approved file transfer."},
    {"id": "microsoft/FreeHand", "via": "weekly discovery"},
    {"id": "vastsa/PI-Desktop", "via": "weekly discovery"},
    {"id": "YaoApp/yao", "via": "weekly discovery"},
    {"id": "KunAgent/Kun", "via": "weekly discovery"},
    {"id": "kungfu-systems/kungfu", "via": "weekly discovery"},
    {"id": "AgnesAI-Labs/agnes-harness", "via": "weekly discovery"},
    {"id": "CommandCodeAI/command-code", "via": "weekly discovery"},
    # 2026-12-05 pass: submissions under the star bar, plus two discovery
    # candidates new to the queue.
    {"id": "sarthakguptadev/AppuBot", "via": "community · issue #173", "stars": 132,
     "desc": "Team layer over agent CLIs driven through ACP: each bot gets a job, memory, and taught skills, bots hand work to each other, and risky steps wait for approval."},
    {"id": "hivegate-ai/hivegate", "via": "community · issue #174", "stars": 9,
     "desc": "FastAPI server around Agno agents: risky tool calls pause for approval through the API, per-user OAuth tokens, and agents and prompts versioned as data."},
    {"id": "Max17190/open-max", "via": "community · issue #170", "stars": 7,
     "desc": "Minimal Rust coding-agent harness for the terminal that can write a tool and call it on its next step; works with any model."},
    {"id": "ThalesNotTychus/Hyperion", "via": "community · issue #166", "stars": 2,
     "desc": "Windows multi-agent workspace: per-process credential isolation, account failover on rate limits, a native ACP client, and parallel git-worktree verification."},
    {"id": "dneuhaus76/necro-agent", "via": "community · issue #176", "stars": 0,
     "desc": "Minimal terminal agent harness on the Python standard library alone, with a peering tool that shares work between instances."},
    {"id": "janus-sh/Janus", "via": "weekly discovery"},
    {"id": "multica-ai/multica", "via": "weekly discovery"},
    # 2026-11-21 pass: submissions and candidates not yet clearing the bar.
    # Kortix clears the star bar, but the queue describes a company platform
    # rather than a harness and the submission names categories this list
    # does not have; pinned for a decision.
    {"id": "kortix-ai/CompanyOS", "via": "community · issue #155", "stars": 20908,
     "desc": "Open-source company platform whose agent runtime keeps the harness behind an adapter contract: one sandbox runs one harness, and a swap restores the session log."},
    {"id": "nmamano/isomux", "via": "community · issue #149", "stars": 47,
     "desc": "Layer around each agent CLI: fixed identity and memory across sessions, messages between agents, a shared task board, schedules, and pre-tool-call hooks."},
    {"id": "PMDevSolutions/Flavian", "via": "community · issue #162", "stars": 22,
     "desc": "Claude Code configuration for WordPress: a Figma-to-block-theme pipeline ending in screenshot and Lighthouse QA, with hooks that guard theme paths and deploys."},
    {"id": "OrionArchitekton/orion-browser-oss", "via": "community · issue #161", "stars": 5,
     "desc": "Local pool of signed-in Chrome browsers, one per identity, leased to one agent at a time through a CLI or MCP server; a coordination layer, not a harness."},
    {"id": "ArtAndrew/RunVerge", "via": "community · issue #152", "stars": 0,
     "desc": "Self-hosted Go/PostgreSQL task runtime for agents: permission and budget admission, human review and revision as separate actions, immutable prior results. Alpha."},
    {"id": "paperclipai/paperclip", "via": "weekly discovery"},
    {"id": "stablyai/orca", "via": "weekly discovery"},
    {"id": "mindfold-ai/Trellis", "via": "weekly discovery"},
    {"id": "truefoundry/trueforge", "via": "weekly discovery"},
    {"id": "Waishnav/devspace", "via": "weekly discovery"},
    {"id": "HKUDS/DeepCode", "via": "weekly discovery"},
    {"id": "ruvnet/ruflo", "via": "weekly discovery"},
    {"id": "shareAI-lab/learn-claude-code", "via": "weekly discovery"},
    {"id": "tinyhumansai/openhuman", "via": "weekly discovery"},
    {"id": "FailproofAI/failproofai", "via": "weekly discovery"},
    {"id": "osaurus-ai/osaurus", "via": "weekly discovery"},
    {"id": "code-yeongyu/lazycodex", "via": "weekly discovery"},
    {"id": "bytedance/deer-flow", "via": "weekly discovery"},
    {"id": "plandex-ai/plandex", "via": "weekly discovery"},
    {"id": "evalstate/fast-agent", "via": "weekly discovery"},
    {"id": "cocoindex-io/cocoindex-code", "via": "weekly discovery"},
    {"id": "google-antigravity/antigravity-cli", "via": "weekly discovery"},
    {"id": "rishabhpoddar/teamcopilot", "via": "community · PR #21", "stars": 14,
     "desc": "Deploy AI agents for your team to automate business workflows and coding."},
    # Added 2026-08-03 biweekly curation pass — promising but not yet clearing
    # the bar (unproven fit, thin description, or needs another cycle to watch).
    {"id": "FellouAI/eko", "via": "weekly discovery"},
    {"id": "RightNow-AI/openfang", "via": "weekly discovery"},
    {"id": "EvoMap/evolver", "via": "weekly discovery"},
    {"id": "crestalnetwork/intentkit", "via": "weekly discovery"},
    {"id": "agentscope-ai/agentscope-java", "via": "weekly discovery"},
    {"id": "Fosowl/agenticSeek", "via": "weekly discovery"},
    {"id": "Mirix-AI/MIRIX", "via": "weekly discovery"},
    {"id": "cloudflare/vibesdk", "via": "weekly discovery"},
    {"id": "algorithmicsuperintelligence/openevolve", "via": "weekly discovery"},
    # Added 2026-09-07 biweekly curation pass.
    {"id": "google-antigravity/antigravity-sdk-python", "via": "weekly discovery"},
    # 2026-10-23 pass: Z.ai's official source drop has 8.2k stars but 6
    # commits (a squashed mirror) and issues disabled; rank it once its public
    # history clears the 10-commit bar.
    {"id": "zai-org/ZCode", "via": "weekly discovery"},
    # Community submissions below the ranked-table bar (2026-09-09 triage).
    {"id": "rxdt/loopgate_harness", "via": "community · PR #69", "stars": 21,
     "desc": "Run any CLI agent in a loop against specs: fresh context each iteration, the repo as durable memory, lint/types/tests/security enforced by git hooks so bad changes never land."},
    {"id": "Continuum-AI-Corp/OrcaReplay", "via": "community · issue #109", "stars": 178,
     "desc": "Record, replay, fork, and debug any agent run with any model; time travel for AI agents."},
    {"id": "JanYork/llm-wiki-cli", "via": "community · issue #79", "stars": 53,
     "desc": "Proactive memory CLI for AI agents: recall, maintain, and evolve persistent, source-grounded knowledge across sessions."},
    {"id": "msaleme/red-team-blue-team-agent-fabric", "via": "community · issue #72", "stars": 30,
     "desc": "AI agent security harness for adversarial testing: 600+ executable tests across MCP, A2A, x402/L402, and decision governance."},
    {"id": "hjqcan/GoodMemory", "via": "community · issue #44", "stars": 17,
     "desc": "Local-first, auditable memory layer for AI apps and coding agents (Codex, Claude Code, MCP, HTTP)."},
    {"id": "jackispm/nausicaa-harness", "via": "community · issue #108", "stars": 12,
     "desc": "Treats an agent run as a dynamic topology of lanes instead of one linear loop; the model decides when to observe or fan out."},
    {"id": "labmimors/dsh-mcp-lens", "via": "community · issue #81", "stars": 8,
     "desc": "MCP tool search for large catalogs: 1,000 tools behind 2 schemas, exact-schema calls, allow/deny controls."},
    {"id": "S1LV3RJ1NX/mcp-guardian", "via": "community · issue #46", "stars": 0,
     "desc": "MCP proxy for tool scoping and context compression: progressive discovery with 3 meta-tools."},
    # Community submissions below the ranked-table bar (2026-10-23 triage).
    # Reef clears the star and commit bar but has no weekly star history to
    # check velocity, 545 watchers (7% of stars, against 0.4-0.9% for
    # comparable repos), and 469 PyPI downloads a month; re-check before
    # ranking. PlaceCall has 105 stars, but the repo is plugin manifests and
    # a skill over a closed hosted MCP server.
    {"id": "Human-Agent-Society/reef", "via": "community · PR #125", "stars": 7752,
     "desc": "Infrastructure for continually self-improving agents: records live traffic and feedback, then ships a scored update to model weights or the harness."},
    {"id": "5dive-ai/5dive", "via": "community · issue #129", "stars": 73,
     "desc": "Run a company of agents on a server you own: each agent is an official CLI (Claude Code, Codex, Pi) as a systemd service, sharing one task queue."},
    {"id": "yylo-dev/yylo-benchmark", "via": "community · issue #117", "stars": 2,
     "desc": "Longitudinal benchmark for coding-agent runs: sandboxed fresh-repo attempts, deterministic and blinded LLM judging, hash-bound evidence."},
    {"id": "JakeSelby/model-citizen", "via": "community · issue #119", "stars": 24,
     "desc": "Control plane for Claude Code and Codex: one checkout of rules, skills, and roles projected into each runtime, with hook guardrails and cost records."},
    {"id": "mnemoverse/mcp-memory-server", "via": "community · issue #120", "stars": 27,
     "desc": "MCP memory server backed by a hosted engine: recall that re-ranks on helped or misled feedback, plus shared rooms for multi-agent work."},
    {"id": "rusharlabs/house-party-protocol", "via": "community · issue #124", "stars": 5,
     "desc": "Evidence and approval contracts around Claude Code and Codex CLI: done is a recorded exit code, and a verdict from the builder's own lane is refused."},
    {"id": "demeyer1/Autobot", "via": "community · issue #126", "stars": 23,
     "desc": "AGENTS.md operating contract, on-disk memory, and an independent completion validator for ChatGPT and Codex local projects on a Mac."},
    {"id": "ITW-Creative-Works/workkit", "via": "community · issue #136", "stars": 4,
     "desc": "Claude Code plugin that runs work through GitHub Issues: an accepted spec gates each build, a blind verifier reviews, and hooks enforce the test gate."},
    {"id": "masakaai/jet-browser", "via": "community · issue #137", "stars": 2,
     "desc": "Portable WPE WebKit browser runtime for agents: one isolated process driven by ordered JSONL or MCP commands, with native input and screenshots."},
    {"id": "jaroslavsoucek-art/Giovanni", "via": "community · issue #139", "stars": 2,
     "desc": "Claude Code plugin for a daily digest loop: parallel source pulls by subagents, drift checks against a constitution in git, and lint limits on memory."},
    {"id": "semitexa/laravel-ai-verify", "via": "community · issue #140", "stars": 3,
     "desc": "Verification gate for coding agents on Laravel 12/13: runs only the checks a diff needs, fails weakened tests, and blocks Claude Code from stopping early."},
    {"id": "voygr-tech/placecall", "via": "community · issue #143", "stars": 105,
     "desc": "Skill and plugins that give Claude Code, Codex, Cursor, and Gemini CLI a hosted MCP server for phone calls to US businesses."},
    {"id": "reefbarman/agentlink", "via": "community · issue #145", "stars": 2,
     "desc": "Coding-agent harness inside VS Code: editor code intelligence as tools, reviewable diffs, an approval policy, sandboxed commands, resumable sessions."},
    {"id": "wippa-studios/wippaAGENT", "via": "community · PR #147", "stars": 1,
     "desc": "Install-once OpenCode config: one orchestrator with edit and shell denied delegates to 12 specialist subagents behind audit and review gates."},
    {"id": "denggui-ai/minimal-harness", "via": "community · issue #115", "stars": 0,
     "desc": "Dependency-free acceptance and handoff kernel for coding agents: runs configured checks and fails closed when Git or contract evidence goes stale."},
    # Description updated 2026-10-23 at the maintainer's request (issue #116).
    {"id": "AmariahAK/atlarix-releases", "via": "community · issue #48", "stars": 9,
     "desc": "Atlarix: proprietary desktop agent workstation; hunk-by-hunk diff approval, per-OS sandboxed shell, lexical retrieval, any model. Release repo only."},
]


def queue_candidates() -> "dict[str, dict]":
    """curation-queue.json's candidates keyed by github_id ({} if unreadable)."""
    import json
    try:
        q = json.loads((REPO_ROOT / "curation-queue.json").read_text())
    except (OSError, ValueError):
        return {}
    return {c["id"]: c for c in q.get("candidates", []) if c.get("id")}


def radar_entries() -> list:
    """RADAR pins hydrated from the queue, minus anything already listed,
    sorted by stars. Descriptions are the repos' own — unvetted."""
    listed = {p.github_id.lower() for plist in PROJECTS.values() for p in plist}
    qc = queue_candidates()
    out = []
    for pin in RADAR:
        gid = pin["id"]
        if gid.lower() in listed:
            continue
        c = qc.get(gid, {})
        if not c and "stars" not in pin and "desc" not in pin:
            # Pin has no explicit override and fell out of the current queue
            # snapshot (dropped from the weekly scan, renamed, etc.) — skip
            # rather than render a dead row with no stars or description.
            continue
        desc = (pin.get("desc") or c.get("desc") or "").replace("|", "\\|").replace("\n", " ").strip()
        if len(desc) > 160:
            desc = desc[:157].rstrip() + "…"
        out.append({
            "github_id": gid,
            "stars": c.get("stars", pin.get("stars", 0)),
            "desc": desc,
            "via": pin.get("via", "weekly discovery"),
        })
    return sorted(out, key=lambda e: -e["stars"])

# Canonical 4-tier order of the simplicity ↔ capability axis (least → most
# adoption surface). Every Project.axis must start with one of these.
TIER_ORDER = ["super simple", "mostly simple", "slightly complex", "complex"]


def tier_of(p: "Project") -> str:
    for t in sorted(TIER_ORDER, key=len, reverse=True):
        if p.axis.startswith(t):
            return t
    raise ValueError(f"{p.github_id}: axis {p.axis!r} doesn't start with a canonical tier")


# ---------------------------------------------------------------------------
# Harness-behavior axes (editorial, assigned from public docs — corrections
# from maintainers welcome via issue/PR).
#
# autonomy — the regime the project is DESIGNED to run agents at:
#   step-gated (human approves each action) -> checkpoint-gated (human steers
#   at plan/turn boundaries) -> bounded (full-task autonomy inside sandbox/
#   guardrail walls) -> headless (built for unattended runs, batches, fleets).
#   "n/a" = doesn't own an agent loop (formats, skill packs, components,
#   datasets, infra).
# recovery — what happens when a run dies mid-task:
#   none (start over) -> retry (per-call retries/fallbacks) -> resumable
#   (session/checkpoint resume after interruption) -> durable (persisted
#   execution state survives restarts). "n/a" = doesn't execute.
# ---------------------------------------------------------------------------
AUTONOMY_TIERS = ["step-gated", "checkpoint-gated", "bounded", "headless"]
RECOVERY_TIERS = ["none", "retry", "resumable", "durable"]

AXES: "dict[str, tuple[str, str]]" = {
    # 2027-01-02 pass. CodeNomad, Alook, Plex AI, and RigLock wrap other
    # agents' loops, and CADground is a tool environment. Open Code Review,
    # ZCode, and kwant run their own loops, but this pass only read each
    # repo's front page, so they stay n/a until someone scores them from docs.
    "alibaba/open-code-review": ("n/a", "n/a"),
    "zai-org/ZCode": ("n/a", "n/a"),
    "NeuralNomadsAI/CodeNomad": ("n/a", "n/a"),
    "alookai/alook": ("n/a", "n/a"),
    "alexsergivan/kwant": ("n/a", "n/a"),
    "flatlogic/cadground": ("n/a", "n/a"),
    "pnetcloud/plex-ai": ("n/a", "n/a"),
    "Wilson1030/riglock": ("n/a", "n/a"),
    # 2026-12-19 pass. intentic and Hub wrap other agents' loops. AI-Driven
    # Dev is a skills/hooks pack like superpowers. Ailoy runs its own loop,
    # but the submission says nothing about gating or recovery, so n/a until
    # someone reads the repo.
    "intentic/intentic": ("n/a", "n/a"),
    "ai-driven-dev/framework": ("n/a", "n/a"),
    "icons8/hub": ("n/a", "n/a"),
    "brekkylab/ailoy": ("n/a", "n/a"),
    # 2026-12-05 pass. RocketRide hosts other frameworks' agent nodes; its
    # own loop's gating and recovery are not described in the submission.
    "rocketride-org/rocketride-server": ("n/a", "n/a"),
    "kitfunso/hippo-memory": ("n/a", "n/a"),
    # 2026-11-21 pass. The first five wrap other agents' loops, so n/a.
    "OrchestratorInc/agent-orchestrator": ("n/a", "n/a"),
    "the-open-engine/zeroshot": ("n/a", "n/a"),
    "sandbox-quantum/switch": ("n/a", "n/a"),
    "herdrdev/herdr": ("n/a", "n/a"),
    "manaflow-ai/cmux": ("n/a", "n/a"),
    "code-yeongyu/oh-my-openagent": ("bounded", "none"),
    # progressive-disclosure
    "PatrickJS/awesome-cursorrules": ("n/a", "n/a"),
    "agentsmd/agents.md": ("n/a", "n/a"),
    "langchain-ai/langgraph-bigtool": ("bounded", "durable"),
    "xfey/MCP-Zero": ("bounded", "none"),
    "Reason-Wang/ToolGen": ("n/a", "n/a"),
    "spring-ai-community/spring-ai-tool-search-tool": ("n/a", "n/a"),
    "antl3x/ToolRAG": ("n/a", "n/a"),
    "mksglu/context-mode": ("n/a", "n/a"),
    "headroomlabs-ai/headroom": ("n/a", "n/a"),
    # coding-agent-products
    "can1357/oh-my-pi": ("bounded", "resumable"),
    "PrimeIntellect-ai/prime-agent": ("headless", "resumable"),
    "earendil-works/pi": ("bounded", "resumable"),
    "madarco/agentbox": ("n/a", "n/a"),
    "proliferate-ai/proliferate": ("bounded", "resumable"),
    "anomalyco/opencode": ("headless", "resumable"),
    "google-gemini/gemini-cli": ("bounded", "resumable"),
    "openai/codex": ("bounded", "resumable"),
    "OpenHands/OpenHands": ("headless", "resumable"),
    "cline/cline": ("step-gated", "resumable"),
    "aaif-goose/goose": ("headless", "resumable"),
    "charmbracelet/crush": ("bounded", "resumable"),
    "RooCodeInc/Roo-Code": ("step-gated", "resumable"),
    "HarnessLab/claw-code-agent": ("checkpoint-gated", "none"),
    "SeanHogg/BuilderForceAgents": ("bounded", "none"),
    "QwenLM/qwen-code": ("bounded", "resumable"),
    "Kilo-Org/kilocode": ("step-gated", "resumable"),
    "openai/symphony": ("headless", "resumable"),
    "BloopAI/vibe-kanban": ("n/a", "n/a"),
    "eigent-ai/eigent": ("n/a", "n/a"),
    "esengine/DeepSeek-Reasonix": ("n/a", "n/a"),
    "1jehuang/jcode": ("n/a", "n/a"),
    "NanmiCoder/cc-haha": ("n/a", "n/a"),
    "yylo-dev/yylo": ("n/a", "n/a"),  # orchestrates Pi/Codex loops; doesn't own one
    "deepseek-ai/deepseek-harness": ("bounded", "resumable"),
    "xai-org/grok-build": ("bounded", "resumable"),
    "codewhale-hq/Codewhale": ("bounded", "resumable"),
    "proxysoul/Empryo": ("bounded", "resumable"),
    "Primordial-Order/Tianshu-harness": ("bounded", "resumable"),
    "orbi-build/orbi": ("n/a", "n/a"),  # orchestrates Pi sessions; doesn't own the loop
    "bigfish1913/pi-rust": ("bounded", "durable"),
    # coding-harness-configs
    "looptroop-ai/LoopTroop": ("bounded", "retry"),
    "obra/superpowers": ("n/a", "n/a"),
    "affaan-m/ECC": ("n/a", "n/a"),
    "anthropics/skills": ("n/a", "n/a"),
    "google/agents-cli": ("n/a", "n/a"),
    "iflytek/skillhub": ("n/a", "n/a"),
    "hesreallyhim/awesome-claude-code": ("n/a", "n/a"),
    "addyosmani/agent-skills": ("n/a", "n/a"),
    "garrytan/gstack": ("n/a", "n/a"),
    "open-gsd/gsd-core": ("bounded", "resumable"),
    "SWE-agent/SWE-agent": ("headless", "resumable"),
    "HKUDS/OpenHarness": ("bounded", "resumable"),
    "anthropics/claude-agent-sdk-python": ("headless", "resumable"),
    "QuantaAlpha/RepoMaster": ("headless", "none"),
    "aiming-lab/AutoHarness": ("bounded", "none"),
    "RyanAlberts/pmstack": ("n/a", "n/a"),
    "OthmanAdi/planning-with-files": ("n/a", "n/a"),
    "stanford-iris-lab/meta-harness": ("n/a", "n/a"),
    "Q00/ouroboros": ("headless", "durable"),
    # frameworks
    "n8n-io/n8n": ("headless", "durable"),
    "Significant-Gravitas/AutoGPT": ("headless", "resumable"),
    "langflow-ai/langflow": ("headless", "retry"),
    "langgenius/dify": ("headless", "retry"),
    "langchain-ai/langchain": ("bounded", "retry"),
    "browser-use/browser-use": ("bounded", "retry"),
    "browserbase/stagehand": ("bounded", "none"),
    "TencentCloudADP/youtu-agent": ("bounded", "retry"),
    "FlowiseAI/Flowise": ("headless", "retry"),
    "run-llama/llama_index": ("bounded", "retry"),
    "agno-agi/agno": ("bounded", "resumable"),
    "langchain-ai/langgraph": ("headless", "durable"),
    "microsoft/semantic-kernel": ("bounded", "retry"),
    "mastra-ai/mastra": ("bounded", "durable"),
    "letta-ai/letta": ("headless", "durable"),
    "RasaHQ/rasa": ("headless", "resumable"),
    "google/adk-python": ("headless", "resumable"),
    "botpress/botpress": ("headless", "resumable"),
    "ehl-markets/R2R": ("headless", "retry"),
    "2FastLabs/agent-squad": ("bounded", "resumable"),
    "OpenBMB/AgentVerse": ("headless", "none"),
    "i-am-bee/beeai-framework": ("bounded", "resumable"),
    "agentstack-ai/AgentStack": ("n/a", "n/a"),
    "myshell-ai/AIlice": ("bounded", "none"),
    "howl-anderson/agentsilex": ("bounded", "none"),
    "openclaw/openclaw": ("headless", "resumable"),
    "yc-software/qm": ("headless", "durable"),
    "open-jarvis/OpenJarvis": ("headless", "none"),
    "NousResearch/hermes-agent": ("headless", "resumable"),
    "thefalconry/talon": ("headless", "resumable"),
    "razzant/ouroboros": ("headless", "resumable"),
    "openinterpreter/openinterpreter": ("bounded", "resumable"),
    "FoundationAgents/MetaGPT": ("headless", "resumable"),
    "OpenBMB/ChatDev": ("headless", "none"),
    "microsoft/agent-framework": ("bounded", "resumable"),
    "khoj-ai/khoj": ("headless", "resumable"),
    "elizaOS/eliza": ("headless", "resumable"),
    "agent0ai/agent-zero": ("bounded", "resumable"),
    "superagentxai/superagentx": ("bounded", "none"),
    "HKUDS/nanobot": ("n/a", "n/a"),
    "zhayujie/CowAgent": ("n/a", "n/a"),
    "Mintplex-Labs/anything-llm": ("headless", "resumable"),
    "deepset-ai/haystack": ("n/a", "n/a"),
    "ag2ai/ag2": ("n/a", "n/a"),
    # multi-agent
    "microsoft/autogen": ("bounded", "resumable"),
    "crewAIInc/crewAI": ("bounded", "resumable"),
    "openai/openai-agents-python": ("bounded", "resumable"),
    "MervinPraison/PraisonAI": ("bounded", "none"),
    "THUDM/AgentRL": ("headless", "resumable"),
    "aden-hive/hive": ("bounded", "resumable"),
    "cuga-project/cuga-agent": ("bounded", "resumable"),
    "omnigent-ai/omnigent": ("n/a", "n/a"),
    # layers over other agents' loops (no loop of their own): n/a, like omnigent
    "777genius/agent-teams-ai": ("n/a", "n/a"),
    "plasma-ai/fractal": ("n/a", "n/a"),
    "razzant/claudexor": ("n/a", "n/a"),
    "scgopi/GraphCode": ("n/a", "n/a"),
    "HarnessRouter/harnessrouter": ("n/a", "n/a"),
    "desplega-ai/agent-swarm": ("n/a", "n/a"),
    "aai-labs/agent-barn": ("n/a", "n/a"),
    "open-multi-agent/open-multi-agent": ("checkpoint-gated", "durable"),
    "Orkas-AI/Orkas": ("bounded", "resumable"),
    # README documents unattended Raven-Oncall runs but no resume after a
    # restart; re-score if the maintainers point at a doc.
    "EverMind-AI/Raven": ("headless", "none"),
    # plugins-mcp-cli
    "thedotmack/claude-mem": ("n/a", "n/a"),
    "Aider-AI/aider": ("checkpoint-gated", "resumable"),
    "continuedev/continue": ("checkpoint-gated", "resumable"),
    "github/github-mcp-server": ("n/a", "n/a"),
    "modelcontextprotocol/python-sdk": ("n/a", "n/a"),
    "modelcontextprotocol/typescript-sdk": ("n/a", "n/a"),
    "modelcontextprotocol/inspector": ("n/a", "n/a"),
    "modelcontextprotocol/registry": ("n/a", "n/a"),
    "docker/mcp-gateway": ("n/a", "n/a"),
    "withLinda/puppeteer-real-browser-mcp-server": ("n/a", "n/a"),
    "Infisical/agent-vault": ("n/a", "n/a"),
    "ajhcs/Better-OpenCodeMCP": ("n/a", "n/a"),
    "RyanAlberts/agentlog": ("n/a", "n/a"),
    "microsoft/agent-governance-toolkit": ("n/a", "n/a"),
    "cocoindex-io/cocoindex-code": ("n/a", "n/a"),
    "IBM/mcp-context-forge": ("n/a", "n/a"),
    # evaluation
    "vostride/agent-qa": ("headless", "retry"),
    "microsoft/agent-lightning": ("headless", "resumable"),
    "SWE-bench/SWE-bench": ("headless", "resumable"),
    "harbor-framework/terminal-bench": ("headless", "none"),
    "TIGER-AI-Lab/ClawBench": ("headless", "none"),
    "THUDM/AgentBench": ("headless", "none"),
    "UKGovernmentBEIS/inspect_ai": ("headless", "resumable"),
    "web-arena-x/webarena": ("headless", "none"),
    "MinorJerry/WebVoyager": ("headless", "none"),
    "arcprize/ARC-AGI-2": ("n/a", "n/a"),
    "SWE-Gym/SWE-Gym": ("headless", "none"),
    "SWE-bench/SWE-smith": ("headless", "none"),
    "UKGovernmentBEIS/inspect_evals": ("headless", "resumable"),
    "arcprize/arc-agi-benchmarking": ("headless", "retry"),
    "meituan-longcat/vitabench": ("headless", "none"),
    "GAIR-NLP/AgencyBench": ("headless", "none"),
    "letta-ai/letta-evals": ("headless", "none"),
    "allenai/super-benchmark": ("headless", "none"),
    "patronus-ai/trail-benchmark": ("n/a", "n/a"),
    # research-task
    "assafelovic/gpt-researcher": ("bounded", "retry"),
    "OpenAgentsInc/openagents": ("headless", "resumable"),
    "bytedance/deer-flow": ("headless", "resumable"),
    "MiroMindAI/MiroThinker": ("headless", "retry"),
    "aiming-lab/AutoResearchClaw": ("n/a", "n/a"),
    "socai-io/jev-social": ("bounded", "resumable"),
    # libraries-sdks
    "daytonaio/daytona": ("n/a", "n/a"),
    "kubernetes-sigs/agent-sandbox": ("n/a", "n/a"),
    "steel-dev/steel-browser": ("n/a", "n/a"),
    "mem0ai/mem0": ("n/a", "n/a"),
    "BerriAI/litellm": ("n/a", "retry"),
    "ComposioHQ/composio": ("n/a", "n/a"),
    "huggingface/smolagents": ("bounded", "none"),
    "vercel/ai": ("bounded", "retry"),
    "langchain-ai/deepagents": ("bounded", "durable"),
    "pydantic/pydantic-ai": ("bounded", "durable"),
    "e2b-dev/E2B": ("n/a", "n/a"),
    "strands-agents/harness-sdk": ("bounded", "resumable"),
    "cloudflare/agents": ("headless", "durable"),
    "openai/openai-agents-js": ("bounded", "resumable"),
    "MaxGfeller/open-harness": ("bounded", "none"),
    "awelist/awesome-ai-agents": ("n/a", "n/a"),
    # memory (state layers — no agent loop of their own)
    "topoteretes/cognee": ("n/a", "n/a"),
    "getzep/graphiti": ("n/a", "n/a"),
    "gastownhall/beads": ("n/a", "n/a"),
    "vshulcz/deja-vu": ("n/a", "n/a"),
    # observability (tracing/eval-ops infra — no agent loop of their own)
    "langfuse/langfuse": ("n/a", "n/a"),
    "mlflow/mlflow": ("n/a", "n/a"),
    "comet-ml/opik": ("n/a", "n/a"),
    "Arize-ai/phoenix": ("n/a", "n/a"),
    # plugins-mcp-cli (MCP infrastructure — tools/servers, not loops)
    "modelcontextprotocol/servers": ("n/a", "n/a"),
    "upstash/context7": ("n/a", "n/a"),
    "microsoft/playwright-mcp": ("n/a", "n/a"),
    "ChromeDevTools/chrome-devtools-mcp": ("n/a", "n/a"),
    # multi-agent
    "FoundationAgents/OpenManus": ("bounded", "none"),
    # coding-harness-configs (skill/subagent packs — no loop)
    "wshobson/agents": ("n/a", "n/a"),
}


def axes_for(github_id: str) -> tuple:
    if github_id not in AXES:
        raise KeyError(f"AXES is missing an entry for {github_id} — score it before generating")
    a, r = AXES[github_id]
    if a != "n/a" and a not in AUTONOMY_TIERS:
        raise ValueError(f"{github_id}: bad autonomy tier {a!r}")
    if r != "n/a" and r not in RECOVERY_TIERS:
        raise ValueError(f"{github_id}: bad recovery tier {r!r}")
    return a, r


def autonomy_rank(a: str) -> int:
    return AUTONOMY_TIERS.index(a) + 1 if a in AUTONOMY_TIERS else 0


def recovery_rank(r: str) -> int:
    return RECOVERY_TIERS.index(r) + 1 if r in RECOVERY_TIERS else 0


def stars_for(github_id: str) -> int:
    return META.get(github_id, (0, "", ""))[0]


def examples_for(github_id: str) -> str:
    return META.get(github_id, (0, "", ""))[1] or f"https://github.com/{github_id}#readme"


def example_label_for(github_id: str) -> str:
    return META.get(github_id, (0, "", ""))[2] or "Examples"


def format_stars(n: int) -> str:
    if n >= 1000:
        if n >= 100000:
            return f"{round(n/1000)}k"
        return f"{n/1000:.1f}k".replace(".0k", "k")
    return str(n)


# ---------------------------------------------------------------------------
# "Pick by use case" reader-intent index.
#
# Each entry is (intent, [github_ids], category_title_for_See_link).
# github_ids must reference projects that exist in PROJECTS — find_project()
# raises so a typo cannot ship. Keep each intent's pick list to 3–7 items:
# enough to compare, few enough to act on. Lead each list with the most
# canonical / highest-leverage pick.
# ---------------------------------------------------------------------------
USE_CASES: "list[tuple[str, list[str], str]]" = [
    ("I want a turnkey coding agent today",
     ["anomalyco/opencode", "cline/cline", "openai/codex",
      "google-gemini/gemini-cli", "OpenHands/OpenHands",
      "charmbracelet/crush", "PrimeIntellect-ai/prime-agent"],
     "Coding agent products (IDEs, CLIs, full suites)"),
    ("I want an always-on personal agent that lives in my chat apps",
     ["openclaw/openclaw", "NousResearch/hermes-agent", "khoj-ai/khoj",
      "agent0ai/agent-zero", "HKUDS/OpenHarness", "yc-software/qm",
      "open-jarvis/OpenJarvis"],
     "Personal agent runtimes"),
    ("I want to extend Claude Code, Codex, or OpenCode with skills and slash commands",
     ["anthropics/skills", "wshobson/agents",
      "obra/superpowers", "garrytan/gstack", "RyanAlberts/pmstack"],
     "Coding harness configs and SDKs"),
    ("I want to build my own coding harness from scratch",
     ["anthropics/claude-agent-sdk-python", "google/adk-python",
      "aiming-lab/AutoHarness", "SWE-agent/SWE-agent",
      "QuantaAlpha/RepoMaster", "HarnessLab/claw-code-agent"],
     "Coding harness configs and SDKs"),
    ("I want a drop-in memory layer for agents",
     ["mem0ai/mem0", "getzep/graphiti", "thedotmack/claude-mem",
      "RyanAlberts/agentlog", "letta-ai/letta"],
     "Plugins, MCPs, CLI tools"),
    ("I want to plug hundreds to thousands of tools without context bloat",
     ["xfey/MCP-Zero", "Reason-Wang/ToolGen", "antl3x/ToolRAG",
      "langchain-ai/langgraph-bigtool",
      "spring-ai-community/spring-ai-tool-search-tool"],
     "Progressive disclosure harnesses"),
    ("I want multi-agent orchestration",
     ["openai/openai-agents-python", "crewAIInc/crewAI",
      "microsoft/autogen", "microsoft/agent-framework",
      "MervinPraison/PraisonAI", "2FastLabs/agent-squad"],
     "Multi-agent and orchestration"),
    ("I want a general LLM app framework",
     ["langchain-ai/langgraph", "langchain-ai/langchain",
      "run-llama/llama_index", "pydantic/pydantic-ai",
      "agno-agi/agno"],
     "Frameworks"),
    ("I want low-code / visual workflows",
     ["langflow-ai/langflow", "FlowiseAI/Flowise",
      "langgenius/dify", "n8n-io/n8n"],
     "Frameworks"),
    ("I want browser-using agents",
     ["browser-use/browser-use", "browserbase/stagehand", "MinorJerry/WebVoyager",
      "withLinda/puppeteer-real-browser-mcp-server"],
     "Plugins, MCPs, CLI tools"),
    ("I want sandboxed code execution for agent-generated code",
     ["e2b-dev/E2B", "kubernetes-sigs/agent-sandbox", "daytonaio/daytona",
      "huggingface/smolagents", "OpenHands/OpenHands"],
     "Libraries and SDKs"),
    ("I want to evaluate or benchmark agents",
     ["SWE-bench/SWE-bench", "harbor-framework/terminal-bench",
      "GAIR-NLP/AgencyBench", "UKGovernmentBEIS/inspect_ai",
      "web-arena-x/webarena", "meituan-longcat/vitabench"],
     "Evaluation and benchmarking harnesses"),
    ("I want a deep research / autonomous research agent",
     ["langchain-ai/deepagents", "assafelovic/gpt-researcher",
      "OpenAgentsInc/openagents"],
     "Research and task-specific harnesses"),
    ("I want a provider-agnostic LLM pipe (not a framework)",
     ["BerriAI/litellm", "vercel/ai"],
     "Libraries and SDKs"),
]


def find_project(github_id: str) -> "Project":
    for plist in PROJECTS.values():
        for p in plist:
            if p.github_id == github_id:
                return p
    raise KeyError(f"USE_CASES references unknown github_id: {github_id}")


def render_templates_and_playbooks() -> list:
    """README section listing templates/ and playbooks/, generated from the
    folders so a new template or playbook needs no README edit."""
    lines = [
        "## Templates and Playbooks",
        "",
        "_The list tells you which harness to use. These tell you how to set it up. **Templates** are files you copy into your project; **Playbooks** walk you through one task, step by step._",
        "",
        "**Templates**",
        "",
    ]
    for t in templates_index():
        lines.append(f"- [**{t['title']}**](templates/{t['slug']}/): {t['summary']}")
    lines += ["", "**Playbooks**", ""]
    for pb in playbooks_index():
        lines.append(f"- [**{pb['title']}**](playbooks/{pb['slug']}.md): {pb['summary']}")
    lines.append("")
    return lines


def render_skills() -> list:
    """README section listing skills/, grouped by SKILL_GROUPS and generated
    from skills_index() so a new skill needs no README edit."""
    skills = skills_index()
    if not skills:
        return []
    lines = [
        "## Skills",
        "",
        "_A skill is a folder your agent loads when a task calls for it. Each one below runs a script on your own setup and hands back a result you can check: what your agent can reach, which of its claims had no proof, where your tokens went. They run on your machine, and anything that changes a file or spends money waits for your yes._",
        "",
    ]
    groups = [title for title, _ in SKILL_GROUPS] + ["More skills"]
    for group in groups:
        members = [s for s in skills if s["group"] == group]
        if not members:
            continue
        lines += [f"**{group}**", ""]
        for s in members:
            lines.append(f"- [**{s['title']}**](skills/{s['name']}/): {s['summary']}")
        lines.append("")
    lines += [
        "Install one skill in any agent:",
        "",
        "```sh",
        "npx skills add https://github.com/RyanAlberts/best-of-Agent-Harnesses/tree/main/skills/<name>",
        "```",
        "",
        "Or all of them in Claude Code:",
        "",
        "```",
        "/plugin marketplace add RyanAlberts/best-of-Agent-Harnesses",
        "/plugin install harness-skills@agent-harnesses",
        "```",
        "",
        "[How the skills are built and tested](skills/README.md).",
        "",
    ]
    return lines


def render_use_cases() -> list:
    lines = [
        "## Pick by use case",
        "",
        "_Reader's index: pick by what you want to do, not by category. Tag chips (e.g. <sup>`mcp` · `memory`</sup>) next to each row let you cross-filter by capability — see [TAGS.md](TAGS.md) for the full cross-reference._",
        "",
    ]
    for intent, ids, cat_title in USE_CASES:
        picks: list = []
        for gid in ids:
            if not is_recommendable(gid):
                continue
            p = find_project(gid)
            picks.append(f"[{p.display_name}](https://github.com/{p.github_id})")
        anchor = slug(cat_title)
        lines.append(
            f"- **{intent}** — {', '.join(picks)} · see [{cat_title}](#{anchor})"
        )
    lines.append("")
    return lines


def generate_yaml() -> str:
    lines = [
        "configuration:",
        "  min_stars: 0",
        "  min_projectrank: 0",
        "  require_github: True",
        "  allowed_licenses: [\"all\"]",
        "  hide_project_license: True",
        "  markdown_header_file: \"config/header.md\"",
        "  markdown_footer_file: \"config/footer.md\"",
        "  projects_history_folder: \"history\"",
        "",
        "categories:",
    ]
    for cat_id, title, subtitle in CATEGORIES:
        lines.append(f"  - category: \"{cat_id}\"")
        lines.append(f"    title: \"{title}\"")
        safe_sub = subtitle.replace('"', '\\"')
        lines.append(f"    subtitle: \"{safe_sub}\"")
    lines += [
        "",
        "labels:",
        "  - label: \"python\"",
        "    image: \"https://www.python.org/static/favicon.ico\"",
        "    description: \"Python-based\"",
        "  - label: \"javascript\"",
        "    image: \"https://cdn.icon-icons.com/icons2/2108/PNG/512/javascript_icon_130900.png\"",
        "    description: \"JavaScript/TypeScript-based\"",
        "",
        "projects:",
    ]
    for cat_id, title, _ in CATEGORIES:
        lines.append(f"  # {title}")
        for p in live_projects(cat_id):
            lines.append(f"  - name: {p.name}")
            lines.append(f"    github_id: {p.github_id}")
            if p.labels:
                lbls = ", ".join(f'"{l}"' for l in p.labels)
                lines.append(f"    labels: [{lbls}]")
            lines.append(f"    category: \"{cat_id}\"")
    lines.append("")
    return "\n".join(lines)


def count_projects() -> int:
    """Live project count — excludes graveyard (see is_graveyard)."""
    return sum(
        1 for c, _, _ in CATEGORIES for p in PROJECTS[c] if not is_graveyard(p.github_id)
    )


def graveyard_count() -> int:
    return len(graveyard_projects())


# ---------------------------------------------------------------------------
# Discoverability surfaces (GEO/SEO): stable per-project slugs and deep links,
# a data-derived FAQ, schema.org JSON-LD, and a JSON Feed of refreshes. The
# GitHub Pages site (scripts/build_site.py) renders HTML from the same data.
# ---------------------------------------------------------------------------

SITE_ORIGIN = "https://ryanalberts.github.io"
BASE_PATH = "/best-of-Agent-Harnesses"  # GitHub Pages project-site path
SITE_URL = f"{SITE_ORIGIN}{BASE_PATH}/"
REPO_HTTP = "https://github.com/RyanAlberts/best-of-Agent-Harnesses"
RAW_BASE = "https://raw.githubusercontent.com/RyanAlberts/best-of-Agent-Harnesses/main"


def is_graveyard(github_id: str) -> bool:
    """True if a repo is archived (and not kept out) or flagged for integrity."""
    archived = github_id in ARCHIVED and github_id not in KEEP_DESPITE_ARCHIVED
    return archived or github_id in INTEGRITY_FLAGGED


def is_recommendable(github_id: str) -> bool:
    """True if a repo may be a use-case pick. Stricter than is_graveyard: a repo
    kept in the tables via KEEP_DESPITE_ARCHIVED is still never recommended."""
    return github_id not in ARCHIVED and not is_graveyard(github_id)


def graveyard_since(github_id: str) -> str:
    """Date a repo entered the Graveyard: archival date or integrity-flag date."""
    if github_id in ARCHIVED:
        return ARCHIVED[github_id]
    return INTEGRITY_FLAGGED[github_id][0]


def graveyard_reason(github_id: str) -> str:
    """Why a repo is in the Graveyard — archival or the integrity-flag reason."""
    if github_id in ARCHIVED and github_id not in INTEGRITY_FLAGGED:
        return "archived upstream — kept for citation"
    return INTEGRITY_FLAGGED[github_id][1]


def graveyard_projects() -> list:
    """All Projects across every category that route to the Graveyard, stars descending."""
    out: list = []
    for projects in PROJECTS.values():
        out += [p for p in projects if is_graveyard(p.github_id)]
    return sorted(out, key=lambda p: stars_for(p.github_id), reverse=True)


def ordered_projects() -> list:
    """All projects in canonical display order: category order, stars descending.

    Excludes projects routed to the Graveyard (see is_graveyard)."""
    out: list = []
    for cat_id, _, _ in CATEGORIES:
        projects = [p for p in PROJECTS[cat_id] if not is_graveyard(p.github_id)]
        out += sorted(projects, key=lambda x: stars_for(x.github_id), reverse=True)
    return out


def live_projects(cat_id: str) -> "list[Project]":
    """Non-archived projects in a single category, in PROJECTS insertion order."""
    return [p for p in PROJECTS[cat_id] if not is_graveyard(p.github_id)]


_SLUG_MAP: "dict[str, str]" = {}


def project_slug(github_id: str) -> str:
    """Stable, unique anchor/URL slug for a project (its repo name, deduped)."""
    if not _SLUG_MAP:
        used: set = set()
        for p in ordered_projects():
            base = slug(p.github_id.split("/")[-1]) or slug(p.github_id.replace("/", "-"))
            s, n = base, 2
            while s in used:
                s = f"{base}-{n}"
                n += 1
            used.add(s)
            _SLUG_MAP[p.github_id] = s
    return _SLUG_MAP[github_id]


def project_anchor_url(github_id: str) -> str:
    """Deep link to the project's row in the README."""
    return f"{REPO_HTTP}#{project_slug(github_id)}"


def project_page_url(github_id: str) -> str:
    """Canonical URL of the project's page on the GitHub Pages site."""
    return f"{SITE_URL}h/{project_slug(github_id)}/"


def build_faq() -> list:
    """Question/answer pairs derived from the list data — the shape AI answer
    engines cite. Each item: {kind, q, a, slug}. `kind` is use-case | derived |
    concept so each surface can include the right subset."""
    faq: list = []

    def add(kind: str, q: str, a: str, more: "str | None" = None) -> None:
        item = {"kind": kind, "q": q, "a": a, "slug": slug(q)}
        if more:  # slug of the comparisons/ guide that carries the sources
            item["more"] = more
        faq.append(item)

    for intent, ids, cat_title in USE_CASES:
        live_ids = [g for g in ids if is_recommendable(g)]
        picks = ", ".join(find_project(g).display_name for g in live_ids[:3])
        add("use-case", f"What is the best agent harness if {intent}?",
            f"Top picks: {picks}. See the “{cat_title}” category for the full ranked list.")

    headless = [p for p in ordered_projects() if axes_for(p.github_id)[0] == "headless"]
    durable = [p for p in ordered_projects() if axes_for(p.github_id)[1] == "durable"]
    oss = [p for p in ordered_projects() if oss_signal(p.oss) == "open-source"]
    add("derived", "Which agent harnesses can run unattended (headless)?",
        "Harnesses designed for unattended runs, batches, and fleets: "
        + ", ".join(p.display_name for p in headless[:8]) + ".")
    add("derived", "Which agent harnesses survive a crash mid-task (durable)?",
        "Harnesses whose execution state persists across restarts: "
        + ", ".join(p.display_name for p in durable[:8]) + ".")
    add("derived", "How many of these agent harnesses are open source?",
        f"{len(oss)} of {count_projects()} carry a standard open-source license; the rest are "
        "source-available or unclear, and flagged per row.")

    add("concept", "What is an agent harness?",
        "The runtime that turns a model into an agent: it decides what the model's reasoning "
        "is allowed to touch, and supplies the orchestration, tool wiring, memory, error "
        "recovery, and guardrails around per-turn inference.")
    add("concept", "Does the harness matter more than the model?",
        "Often, yes, and measurably: the same weights scored about 30% on ARC-AGI-3 as a bare model "
        "and 95.5% inside the Prime Agent harness, and on SWE-bench Pro swapping only the harness moved "
        "GLM-5.2 from 23% to 52%. Harness rankings barely transfer across models (rank correlation about "
        "-0.05), so pick the harness and the model as a pair, and re-pick when the model changes.",
        more="why-the-harness-matters")
    add("concept", "Is Grok Bot an agent harness?",
        "Yes, a managed one: xAI owns the loop, the tool wiring, the memory, and the approval rules, and "
        "every Bot on an account shares one cloud computer. It is not in the ranked list because the list "
        "ranks open repositories; the managed-vs-self-hosted guide compares it with Claude Managed Agents, "
        "QM, OpenClaw, Hermes, and OpenJarvis.",
        more="managed-vs-self-hosted-always-on-agents")
    add("concept", "How is this list ranked?",
        "By relevance to harness concerns (environment, orchestration, lifecycle, guardrails) "
        f"and by GitHub stars (captured {STARS_CAPTURED}); each project also carries an "
        "adoption-surface tier and autonomy/recovery scores.")
    add("concept", "How can an AI agent use this list directly?",
        "Three machine-readable surfaces: harnesses.json (structured), llms.txt (one file), "
        "and an MCP server (uvx agent-harnesses-mcp) exposing recommend, compare, pick_harness, and search_harnesses.")
    return faq


def generate_readme() -> str:
    total = count_projects()
    n_skills = len(skills_index())
    header = [
        "<!-- markdownlint-disable -->",
        "<h1 align=\"center\">",
        "    Best of Agent Harnesses and Harness Techniques",
        "    <br>",
        "</h1>",
        "",
        "<p align=\"center\">",
        "    <strong>🏆&nbsp; Curated list of AI agent harnesses, orchestration frameworks, and harness techniques for reliable agentic systems.</strong>",
        "</p>",
        "",
        "<p align=\"center\">",
        f"    <a href=\"#contents\" title=\"Project Count\"><img src=\"https://img.shields.io/badge/projects-{total}-blue.svg?color=5ac4bf\"></a>",
        f"    <a href=\"#skills\" title=\"Installable agent skills\"><img src=\"https://img.shields.io/badge/skills-{n_skills}-5ac4bf.svg\"></a>",
        "    <a href=\"#for-agents\" title=\"Agents can query this list — MCP server, llms.txt & JSON\"><img src=\"https://img.shields.io/badge/agents-query%20this%20list-5ac4bf.svg\"></a>",
        "    <a href=\"#contribution\" title=\"Contributions welcome\"><img src=\"https://img.shields.io/badge/contributions-welcome-green.svg\"></a>",
        "    <a href=\"https://github.com/RyanAlberts/best-of-Agent-Harnesses/commits/main\" title=\"Updates\"><img src=\"https://img.shields.io/github/last-commit/RyanAlberts/best-of-Agent-Harnesses?color=green&label=updated\"></a>",
        "</p>",
        "",
        "<p align=\"center\">",
        f"    🌐 <strong><a href=\"{SITE_URL}\">Browse the searchable site</a></strong> — one page per harness, filter by capability, autonomy &amp; recovery.",
        "</p>",
        "",
        "<p align=\"center\">",
        "    📰 <strong><a href=\"latest-changes.md\">This week</a></strong>: new harnesses and the biggest star gains, every Sunday. To get it as a GitHub notification, click Watch, then Custom, then Releases.",
        "</p>",
        "",
        "<p align=\"center\">",
        "    🧰 <strong><a href=\"#templates-and-playbooks\">Templates and Playbooks</a></strong>: copy-paste setup files and step-by-step guides for the harnesses in this list.",
        "</p>",
        "",
        "<p align=\"center\">",
        f"    🧩 <strong><a href=\"#skills\">Skills</a></strong>: {n_skills} installable skills that check your own agent setup, including what it can reach, what it claims, and what it spends.",
        "</p>",
        "",
        "<p align=\"center\">",
        "    🤖 <strong>Agents can query this list</strong> — an <a href=\"#for-agents\">MCP server</a> (<code>recommend</code>, <code>pick_harness</code>, …), <a href=\"llms.txt\">llms.txt</a> &amp; <a href=\"harnesses.json\">JSON</a>, so your agent recommends harnesses too.",
        "</p>",
        "",
        "## What is an agent harness?",
        "",
        "A model answers; an agent acts. An agent harness is the runtime that turns one into the other: the model thinks, the harness decides what that thinking is allowed to touch.",
        "",
        "[Simon Willison's definition](https://simonwillison.net/2025/Sep/18/agents/) of the agent itself is the cleanest: \"an LLM agent runs tools in a loop to achieve a goal.\" The harness is everything around that loop: which tools exist, what needs approval, what the model sees each turn, what survives a crash. [Andrej Karpathy](https://x.com/karpathy/status/1707437820045062561) named the architecture back in 2023: the model is \"the kernel process of a new Operating System\", and the harness is the rest of that OS, its scheduler, permissions, and memory. The [SWE-agent paper](https://arxiv.org/abs/2405.15793) proved the stakes by coining the *agent-computer interface*: how tools and feedback are presented changes what a model can do, independent of the model. The field's advice has since converged on investing here rather than in framework plumbing, from [Anthropic's build-simple guidance](https://www.anthropic.com/engineering/building-effective-agents) to Jerry Liu's argument that [the framework era is over](https://venturebeat.com/infrastructure/the-ai-scaffolding-layer-is-collapsing-llamaindexs-ceo-explains-what-survives) and the layers that matter now are skills, tools, and context quality. Those are the layers this list catalogs.",
        "",
        "## Why harnesses matter",
        "",
        "Better models make harnesses more important: more capabilities mean more failure modes, and production needs retry logic, fallbacks, and validation. Harness quality, not just model quality, determines whether agents actually ship. This list ranks projects by relevance to harness concerns (environment, orchestration, lifecycle, guardrails) and by stars/activity.",
        "",
        "The benchmark data now backs this up. On SWE-bench Pro, \"swapping the agent harness changed pass@1 more than many model upgrades do\" ([AINews, Aug 8 2026](https://www.latent.space/p/ainews-zawinskis-law-of-multiagents), citing analysis by [@joelniklaus](https://x.com/joelniklaus/status/2085725862142623875)). Same model, different harness: 23% to 52% pass@1 on GLM-5.2, and 15% to 36% on Gemma 4 26B. Harness rankings barely transfer across models (rank correlation -0.05), so a small model in the right harness can approach a much larger model in the wrong one.",
        "",
        "The gap is widest on long-horizon work. A bare frontier model was verified at about 30% on ARC-AGI-3; [Prime Agent](https://arxiv.org/abs/2608.23552)'s harness took Opus 5 to 95.5%, and the [YC Paper Club talk on why the harness matters more than the model](https://www.youtube.com/watch?v=n9xKblqyQ28) (September 2026) walks through how. The gains come from a new class of self-improving harnesses, not from piling on scaffolding: the best of them stay thin and expose only what the model cannot do for itself. And because rankings barely transfer across models, the harness choice is a pairing that must be re-asked whenever the model changes. [Who says so, what they measured, and what the claim does not mean](comparisons/why-the-harness-matters.md) is its own page.",
        "",
        "That is the problem the [MCP server](#for-agents) in this repo solves. Point your agent at it and it can call `recommend` or `pick_harness` to choose a harness matched to your model and task, instead of inheriting whichever harness someone else benchmarked.",
        "",
        "## The landscape at a glance",
        "",
        "[![The Agent Harness Landscape — all projects plotted by adoption surface area against GitHub stars](assets/landscape.svg)](landscape.md)",
        "",
        f"_Every project in the list, plotted by adoption surface area (the [simplicity ↔ capability axis](#guide-to-rankings)) against GitHub stars. Colors are categories; the largest projects in each tier are labeled._",
        "",
        "[![Autonomy × Recovery — every loop-owning project placed by designed autonomy regime and failure-recovery tier](assets/axes-grid.svg)](landscape.md)",
        "",
        "_The same projects placed by how much unsupervised rope they're designed to give (autonomy) and what happens when a run dies (recovery). In the tables below, ★ marks headless-ready projects and ✱ marks durable ones. Both charts regenerate from the list data on every refresh._",
        "",
        "## How to Pick a Harness",
        "",
        "_Start with the guide, then the head-to-head decision pages — grounded in the same data as the tables below:_",
        "",
        "- [**Why the harness matters more than the model**](comparisons/why-the-harness-matters.md): the measurements (ARC-AGI-3 30% to 95.5% on the same weights), who says so, and what the claim does not mean",
        "- [**How to pick a harness**](comparisons/how-to-pick-a-harness.md): six questions that turn this list into a decision, plus the chart to internalize first (the harness moves scores more than the model)",
        "- [**How to test-drive a harness**](comparisons/how-to-test-drive-a-harness.md): the two-week trial protocol, with a fair setup, tasks from your own repos, seven measurements, and the walk-away test",
        "- [**The best AI agent harnesses in 2026, ranked by category**](comparisons/best-ai-agent-harnesses-2026.md): the top three per category from this week's data, regenerated on every refresh",
        "- [**OpenClaw vs Hermes**](comparisons/openclaw-vs-hermes.md) — the always-on personal-agent debate: presence vs discipline, plus what the field reports actually say",
        "- [**Managed vs self-hosted always-on agents**](comparisons/managed-vs-self-hosted-always-on-agents.md): Grok Bot, Claude Managed Agents, QM, OpenClaw, Hermes, and OpenJarvis; who owns the computer and who pays for idle time",
        "- [**Terminal coding agents** — opencode vs Codex vs Gemini CLI vs crush vs goose](comparisons/terminal-coding-agents.md)",
        "- [**Multi-agent orchestration** — OpenAI Agents SDK vs CrewAI vs AutoGen vs LangGraph](comparisons/multi-agent-orchestration.md)",
        "- [**Agent memory layers** — Mem0 vs Letta vs claude-mem](comparisons/memory-layers.md)",
        "- [**Agent sandboxing**: what it is, the key concepts, and the field (E2B vs Daytona vs Modal and more)](comparisons/sandboxed-code-execution.md)",
        "- [**Agent evals** (SWE-bench vs inspect_ai vs Terminal-Bench)](comparisons/agent-eval-harnesses.md)",
        "- [**Eval and observability platforms** (Langfuse vs LangSmith vs Braintrust vs Phoenix)](comparisons/eval-platforms.md)",
        "- [**Browser agents** (browser-use vs Stagehand vs Playwright MCP vs chrome-devtools-mcp)](comparisons/browser-agents.md)",
        "- [**Browser infrastructure** (Browserbase vs Steel vs Hyperbrowser)](comparisons/browser-infrastructure.md)",
        "- [**Claude Code skill packs** (superpowers vs GStack vs get-shit-done vs Anthropic Skills)](comparisons/claude-code-skill-packs.md)",
        "- [**Context files for agents** (AGENTS.md vs CLAUDE.md vs skills vs MCP tool search)](comparisons/progressive-disclosure.md)",
        "",
    ]
    header += render_templates_and_playbooks()
    header += render_skills()
    header += render_use_cases()
    header += [
        "## For agents",
        "",
        "This list is also published in machine-readable form, so coding agents and research agents can recommend harnesses — not just humans browsing GitHub:",
        "",
        "- [**harnesses.json**](harnesses.json) — every project with category, complexity tier, capability tags, stars, license signal, and a concrete example link, plus the full use-case index.",
        "- [**llms.txt**](llms.txt) — the entire list in one agent-readable file. Point any agent at the [raw URL](https://raw.githubusercontent.com/RyanAlberts/best-of-Agent-Harnesses/main/llms.txt).",
        "- [**MCP server**](mcp/) — `recommend` (one opinionated pick + alternatives + what to *avoid*, e.g. repos flagged for star manipulation), `compare`/`compare_for` (2–4 harnesses side by side — by id or by task — who leads on which axis incl. researched sandboxing/memory/hooks/prompt-optimization ratings, graveyard warnings, the matching decision guide), `pick_harness` (ranked, with complexity/autonomy/recovery filters), `pick_infrastructure` (picks at any level of the infra stack plus a live GitHub/Hacker News discovery pass, so answers aren't limited to this list), `search_harnesses`, `get_harness`, `list_categories`, `whats_new` (the weekly digest), plus `list_comparisons`/`get_comparison` for the decision guides and `list_templates`/`get_template`/`list_playbooks`/`get_playbook`/`list_skills`/`get_skill` so your agent can install a template or a skill for you. Published to PyPI and the [official MCP registry](https://registry.modelcontextprotocol.io) as `io.github.RyanAlberts/agent-harnesses`. One-line install (needs [uv](https://docs.astral.sh/uv/)):",
        "",
        "```sh",
        "claude mcp add agent-harnesses -- uvx agent-harnesses-mcp",
        "```",
        "",
        "### Or hire a skeleton",
        "",
        "Don't just read the list — [**agents/**](agents/) ships three **agent skeletons**: open-source agents that run on the AI subscription you already pay for. Clone the file, customize the instructions, done. All three work against the current week's data and deliver to **Slack or Notion** when either is connected:",
        "",
        "- [**harness-scout**](agents/harness-scout.md) — describe what you're building; it picks your harness, with evidence and a graveyard check.",
        "- [**stack-auditor**](agents/stack-auditor.md) — flags the harnesses in your codebase that died, and can trace your agent session logs to show how the harness steers your technical decisions.",
        "- [**harness-radar**](agents/harness-radar.md) — weekly movement briefing: climbers, arrivals, deaths, graduations.",
        "",
        "```sh",
        "curl -fsSL https://raw.githubusercontent.com/RyanAlberts/best-of-Agent-Harnesses/main/agents/harness-scout.md -o .claude/agents/harness-scout.md",
        "```",
        "",
        "## Contents",
        "",
        "- [The landscape at a glance](#the-landscape-at-a-glance)",
        "- [How to Pick a Harness](#how-to-pick-a-harness)",
        "- [Templates and Playbooks](#templates-and-playbooks)",
        "- [Skills](#skills)",
        "- [Pick by use case](#pick-by-use-case)",
        "- [For agents: harnesses.json, llms.txt, MCP server, agent templates](#for-agents)",
        "- [FAQ](#faq)",
    ]
    for cat_id, title, _ in CATEGORIES:
        count = len(live_projects(cat_id))
        anchor = slug(title)
        header.append(f"- [{title}](#{anchor}) _{count} projects_")
    header += [
        "",
        "## Guide to rankings",
        "",
        f"- ⭐ **Stars** — GitHub star count, captured {STARS_CAPTURED}; tables sort by stars descending.",
        "- ⚖️ **Simplicity ↔ capability** — adoption surface, 4 tiers: **super simple** (a format, one concept) → **mostly simple** (thin layer) → **slightly complex** (real SDK) → **complex** (product suite).",
        "- ★ **Headless-ready** — designed for unattended runs, batches, and fleets (the top of the autonomy scale: step-gated → checkpoint-gated → bounded → headless).",
        "- ✱ **Durable** — persisted execution state survives restarts mid-task (the top of the recovery scale: none → retry → resumable → durable).",
        "- <sup>archived upstream</sup> — the maintainers archived the repo, so it gets no new fixes. Kept in the table for reference, never in the use-case picks.",
        "- ✅ **Open source** — ✅ standard OSS license · ⚠️ source-available/restricted · ❓ no or unclear license.",
        "- 🏷️ **Tags** — capability chips auto-derived from descriptions; full cross-reference in [TAGS.md](TAGS.md).",
        "- 🎯 **Examples** — one concrete \"show me it in action\" link per project, not a docs root.",
        "",
        "Every project's full autonomy and recovery tier is plotted in the [grid above](#the-landscape-at-a-glance) and carried in [harnesses.json](harnesses.json) and [llms.txt](llms.txt); scores are editorial, from public docs — maintainer corrections via issue/PR are merged fast.",
        "",
        "<br>",
        "",
    ]
    body = list(header)
    for cat_id, title, subtitle in CATEGORIES:
        body.append(f"## {title}")
        body.append("")
        body.append("<a href=\"#contents\"><img align=\"right\" width=\"15\" height=\"15\" src=\"https://git.io/JtehR\" alt=\"Back to top\"></a>")
        body.append("")
        body.append(f"_{subtitle}_")
        body.append("")
        body.append("| # | Project | ⭐ Stars | Description | Open source | Simplicity ↔ capability | Examples |")
        body.append("|---|---------|---------|-------------|-------------|-------------------------|----------|")
        sorted_projects = sorted(live_projects(cat_id), key=lambda x: stars_for(x.github_id), reverse=True)
        for i, p in enumerate(sorted_projects, 1):
            stars = stars_for(p.github_id)
            stars_cell = f"[{format_stars(stars)}](https://github.com/{p.github_id}/stargazers)"
            examples_cell = f"[{example_label_for(p.github_id)}]({examples_for(p.github_id)})"
            chips = tag_chips_md(p.tags)
            autonomy, recovery = axes_for(p.github_id)
            marks = ("&#8202;★" if autonomy == "headless" else "") + ("&#8202;✱" if recovery == "durable" else "")
            if p.github_id in ARCHIVED:
                marks += f" <sup>archived upstream {ARCHIVED[p.github_id]}</sup>"
            anchor = f'<a name="{project_slug(p.github_id)}"></a>'
            row = f"| {i} | {anchor}[**{p.display_name}**](https://github.com/{p.github_id}){marks} | {stars_cell} | {p.description}{chips} | {p.oss} | {p.axis} | {examples_cell} |"
            body.append(row)
        body.append("")
    graveyard = graveyard_projects()
    if graveyard:
        body.append("## ⚰️ Graveyard")
        body.append("")
        body.append(
            "_Archived upstream, or flagged for curation integrity (e.g. suspected star "
            "manipulation). Kept here — not deleted — for citation and transparency; "
            "excluded from the ranked count, the landscape chart, and harnesses.json's "
            "main list. Curation is the point: a starred repo is not automatically a "
            "credible one._"
        )
        body.append("")
        body.append("| Project | Last ⭐ Stars | Since | Why it's here |")
        body.append("|---------|--------------|-------|---------------|")
        for p in graveyard:
            gid = p.github_id
            stars_cell = format_stars(stars_for(gid))
            row = f"| [{p.display_name}](https://github.com/{gid}) | {stars_cell} | {graveyard_since(gid)} | {graveyard_reason(gid)} |"
            body.append(row)
        body.append("")
    radar = radar_entries()
    if radar:
        body.append("## 🔭 On the radar")
        body.append("")
        body.append(
            "_Up-and-coming candidates — surfaced by the weekly discovery scan or "
            "submitted by the community — that haven't cleared the "
            "[curation bar](CONTRIBUTING.md#curation-bar) or a vetting pass yet. "
            "Stars refresh weekly from the discovery queue; descriptions are the "
            "projects' own, unvetted. Entries graduate into the ranked list above "
            "or drop off._"
        )
        body.append("")
        body.append("| Project | ⭐ Stars | What it says it is | Via |")
        body.append("|---------|---------|--------------------|-----|")
        for e in radar:
            gid = e["github_id"]
            stars_cell = f"[{format_stars(e['stars'])}](https://github.com/{gid}/stargazers)" if e["stars"] else "—"
            body.append(f"| [**{gid.split('/')[-1]}**](https://github.com/{gid}) | {stars_cell} | {e['desc']} | {e['via']} |")
        body.append("")
    body += ["## FAQ", ""]
    for item in build_faq():
        if item["kind"] == "use-case":
            continue  # use-case Q&A already lives in "Pick by use case"; full set is in llms.txt / harnesses.json
        more = f" [Sources and the full argument](comparisons/{item['more']}.md)" if item.get("more") else ""
        body += [f"### {item['q']}", "", item["a"] + more, ""]
    body += [
        "<br>",
        "",
        "---",
        "",
        "## Related Resources",
        "",
        "- [**Awesome**](https://github.com/sindresorhus/awesome): Awesome lists on many topics",
        "- [**OpenAI – Harness engineering**](https://openai.com/index/harness-engineering/): Environment design, intent, feedback loops, repo-as-system-of-record",
        "- [**Anthropic – Effective harnesses for long-running agents**](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents): Session bridging, feature lists, incremental progress, testing",
        "- [**Aakash Gupta (Medium) – 2026 is agent harnesses**](https://aakashgupta.medium.com/2025-was-agents-2026-is-agent-harnesses-heres-why-that-changes-everything-073e9877655e): Harness as moat, minimal intervention, progressive disclosure",
        "- [**YC Paper Club (video) – Why the harness matters more than the model**](https://www.youtube.com/watch?v=n9xKblqyQ28): September 2026 session with the authors of Prime Agent, OpenJarvis, and QM; the history of harnesses runs from 7:00 to 17:00",
        "- [**learn-agent-architecture**](https://github.com/hardness1020/learn-agent-architecture): Section-by-section teardown of how Claude Code and Hermes Agent structure the agent loop, tools, permissions, context, and memory, with a small runnable Python demo per mechanism",
        "- [**LangChain**](https://python.langchain.com/), [**Anthropic**](https://docs.anthropic.com/), [**OpenAI**](https://platform.openai.com/docs): Official docs for major agent platforms",
        "",
        "## 🧡 Thank you, contributors",
        "",
        "The people who stopped mid-scroll, found a gap, and wrote it up — this list is better for each of them:",
        "",
        " · ".join(f"[**@{login}**](https://github.com/{login}) — {what}" for login, what in CONTRIBUTORS),
        "",
        "Accepted submissions land with **co-author credit** on the commit that ships them. Promising "
        "projects that are still early aren't turned away — they get pinned to [🔭 On the radar](#-on-the-radar) "
        "and graduate as they grow. [Add yours →](CONTRIBUTING.md)",
        "",
        "## Contribution",
        "",
        "Contributions are welcome. To add or suggest projects:",
        "",
        "- Open an [issue](https://github.com/RyanAlberts/best-of-Agent-Harnesses/issues) with the repo URL, category, and a short description.",
        "- Or submit a pull request against [scripts/generate.py](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/main/scripts/generate.py) — this README, projects.yaml, and TAGS.md are generated from it, so direct edits to them can't merge.",
        "",
        "Promising projects that don't clear the curation bar yet get pinned to [🔭 On the radar](#-on-the-radar) — a submission that lands there isn't rejected, it's queued.",
        "",
        "For contribution guidelines, see [CONTRIBUTING.md](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/main/CONTRIBUTING.md) and the [Code of Conduct](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/main/.github/CODE_OF_CONDUCT.md).",
        "",
        "### Show your listing",
        "",
        "If your project is in this list, you're welcome to show it in your README:",
        "",
        "[![Best of Agent Harnesses](https://img.shields.io/badge/%F0%9F%8F%86_Best_of-Agent_Harnesses-5ac4bf)](https://github.com/RyanAlberts/best-of-Agent-Harnesses)",
        "",
        "```md",
        "[![Best of Agent Harnesses](https://img.shields.io/badge/%F0%9F%8F%86_Best_of-Agent_Harnesses-5ac4bf)](https://github.com/RyanAlberts/best-of-Agent-Harnesses)",
        "```",
        "",
        "## License",
        "",
        "[![CC BY-SA 4.0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/by-sa.svg)](https://creativecommons.org/licenses/by-sa/4.0/)",
        "",
        "The skills in [skills/](skills/) are MIT-licensed, so you can copy them into any project.",
        "",
    ]
    return "\n".join(body)


def generate_header_md() -> str:
    total = count_projects()
    return (
        "<!-- markdownlint-disable -->\n"
        "<h1 align=\"center\">\n"
        "    Best of Agent Harnesses and Harness Techniques\n"
        "    <br>\n"
        "</h1>\n"
        "\n"
        "<p align=\"center\">\n"
        "    <strong>🏆&nbsp; Curated list of AI agent harnesses, orchestration frameworks, and harness techniques for reliable agentic systems.</strong>\n"
        "</p>\n"
        "\n"
        "<p align=\"center\">\n"
        f"    <a href=\"#contents\" title=\"Project Count\"><img src=\"https://img.shields.io/badge/projects-{total}-blue.svg?color=5ac4bf\"></a>\n"
        "    <a href=\"#contribution\" title=\"Contributions welcome\"><img src=\"https://img.shields.io/badge/contributions-welcome-green.svg\"></a>\n"
        "    <a href=\"https://github.com/RyanAlberts/best-of-Agent-Harnesses/commits/main\" title=\"Updates\"><img src=\"https://img.shields.io/github/last-commit/RyanAlberts/best-of-Agent-Harnesses?color=green&label=updated\"></a>\n"
        "</p>\n"
        "\n"
        "## What is an agent harness?\n"
        "\n"
        "A model answers; an agent acts. An agent harness is the runtime that turns one into the other: the model thinks, the harness decides what that thinking is allowed to touch.\n"
        "\n"
        "Simon Willison's definition of the agent itself is the cleanest: \"an LLM agent runs tools in a loop to achieve a goal\" (simonwillison.net). The harness is everything around that loop: which tools exist, what needs approval, what the model sees each turn, what survives a crash. Andrej Karpathy named the architecture back in 2023: the model is \"the kernel process of a new Operating System\", and the harness is the rest of that OS, its scheduler, permissions, and memory. The SWE-agent paper (arXiv:2405.15793) proved the stakes by coining the agent-computer interface: how tools and feedback are presented changes what a model can do, independent of the model. The field's advice has since converged on investing here rather than in framework plumbing, from Anthropic's build-simple guidance to Jerry Liu's argument that the framework era is over and the layers that matter now are skills, tools, and context quality. Those are the layers this list catalogs.\n"
        "\n"
        "If you want to add or update projects, open an [issue](https://github.com/RyanAlberts/best-of-Agent-Harnesses/issues), submit a [pull request](https://github.com/RyanAlberts/best-of-Agent-Harnesses/pulls), or edit [projects.yaml](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/main/projects.yaml). Contributions are welcome!\n"
    )


def generate_tags_md() -> str:
    """Cross-reference page: every canonical tag listed once, with the
    projects that carry it grouped by category.  Auto-derived from PROJECTS
    + TAG_RULES; do not hand-edit TAGS.md.
    """
    by_tag: dict = {tag: [] for tag, _ in TAG_RULES}
    by_tag.setdefault("python", [])
    by_tag.setdefault("typescript", [])
    for cat_id, cat_title, _ in CATEGORIES:
        for p in live_projects(cat_id):
            for t in p.tags:
                by_tag.setdefault(t, []).append((p, cat_title))

    total = count_projects()
    lines = [
        "<!-- markdownlint-disable -->",
        "# Tags — cross-reference",
        "",
        f"_Auto-generated from `scripts/generate.py`. {total} projects across "
        f"{sum(1 for v in by_tag.values() if v)} canonical tags. Edit projects "
        f"in `generate.py` (not here) and rerun the script._",
        "",
        "Tag chips appear next to each project in [README.md](README.md). This "
        "page lists every tag once with the projects that carry it, grouped "
        "by category and sorted by GitHub stars within each category.",
        "",
        "## All tags",
        "",
    ]
    tag_order = [t for t, _ in TAG_RULES] + ["python", "typescript"]
    seen_tags: set = set()
    chip_index: list = []
    for t in tag_order:
        if t in seen_tags:
            continue
        seen_tags.add(t)
        count = len(by_tag.get(t, []))
        if count == 0:
            continue
        chip_index.append(f"[`{t}`](#{slug(t)}) ({count})")
    lines.append(" · ".join(chip_index))
    lines.append("")

    for t in tag_order:
        entries = by_tag.get(t, [])
        if not entries:
            continue
        lines.append("---")
        lines.append("")
        lines.append(f"## `{t}`")
        lines.append("")
        by_cat: dict = {ct: [] for _, ct, _ in CATEGORIES}
        for p, ct in entries:
            by_cat[ct].append(p)
        for _, ct, _ in CATEGORIES:
            picks = by_cat.get(ct) or []
            if not picks:
                continue
            picks = sorted(picks, key=lambda x: stars_for(x.github_id), reverse=True)
            lines.append(f"**{ct}**")
            lines.append("")
            for p in picks:
                stars = stars_for(p.github_id)
                star_str = f" — ⭐{format_stars(stars)}" if stars else ""
                lines.append(
                    f"- [{p.display_name}](https://github.com/{p.github_id}){star_str} — {p.description}"
                )
            lines.append("")
    return "\n".join(lines)


def oss_signal(marker: str) -> str:
    if marker.startswith("✅"):
        return "open-source"
    if marker.startswith("⚠️"):
        rest = marker.replace("⚠️", "").strip()
        return f"restricted ({rest})" if rest else "restricted"
    return "unknown"


def _guide_entry(f: Path, slug: str) -> dict:
    """slug, title, first prose line as summary, and GitHub URLs for one
    markdown page (a guide, a playbook, or a template's README)."""
    lines = f.read_text().split("\n")
    title = next((l[2:].strip() for l in lines if l.startswith("# ")), slug)
    summary = next((l.strip() for l in lines
                    if l.strip() and not l.startswith(("#", "|", "_", "-", "[", "<", "!", "`"))), "")
    rel = f.relative_to(REPO_ROOT).as_posix()
    return {
        "slug": slug,
        "title": title,
        "summary": summary[:300],
        "url": f"https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/main/{rel}",
        "raw_url": f"https://raw.githubusercontent.com/RyanAlberts/best-of-Agent-Harnesses/main/{rel}",
    }


def comparisons_index() -> list:
    """Index of comparisons/*.md for harnesses.json — slug, title, and first
    prose paragraph as summary — so the MCP server can list and fetch the
    decision guides without hardcoding them."""
    return [_guide_entry(f, f.stem) for f in sorted((REPO_ROOT / "comparisons").glob("*.md"))]


def playbooks_index() -> list:
    """Index of playbooks/*.md: step-by-step guides for one setup task each."""
    return [_guide_entry(f, f.stem) for f in sorted((REPO_ROOT / "playbooks").glob("*.md"))]


def template_files(d: Path) -> list:
    """Files a user copies from templates/<slug>/, README.md excluded."""
    return sorted(f.relative_to(d).as_posix() for f in d.rglob("*")
                  if f.is_file() and f.name != "README.md" and "__pycache__" not in f.parts
                  and f.name != ".DS_Store")


def templates_index() -> list:
    """Index of templates/<slug>/: the README describes it, the other files
    are what a user copies. Each file carries a raw URL so agents can fetch it."""
    out = []
    for d in sorted(p for p in (REPO_ROOT / "templates").glob("*") if (p / "README.md").exists()):
        entry = _guide_entry(d / "README.md", d.name)
        entry["files"] = [
            {"path": f, "raw_url": f"https://raw.githubusercontent.com/RyanAlberts/best-of-Agent-Harnesses/main/templates/{d.name}/{f}"}
            for f in template_files(d)
        ]
        out.append(entry)
    return out


# README grouping for skills/, in reading order. A skill missing here still
# ships; it lands in a trailing "More skills" group.
SKILL_GROUPS = [
    ("Pick a harness", ["harness-test-drive"]),
    ("Set it up", ["agents-md-checker", "tool-design-checker"]),
    ("Keep it safe", ["sandbox-check", "guardrail-tester", "runaway-guard"]),
    ("Check its work", ["claim-check", "rules-to-guards"]),
    ("See what it costs and what changed", ["session-waste-report", "regression-finder"]),
]

SKILL_CACHE_PARTS = {"__pycache__", ".pytest_cache", ".DS_Store"}


def skill_files(d: Path) -> list:
    """Files a user installs from skills/<name>/, including SKILL.md and README.md."""
    return sorted(f.relative_to(d).as_posix() for f in d.rglob("*")
                  if f.is_file() and not SKILL_CACHE_PARTS.intersection(f.parts)
                  and f.suffix != ".pyc")


def skills_index() -> list:
    """Index of skills/<name>/. Name, description, license, and version come
    from skills/registry.json, which skills/evals/tools/registry_lint.py keeps
    equal to each SKILL.md's frontmatter; title and summary come from the
    skill's README like a template's."""
    import json
    registry = REPO_ROOT / "skills" / "registry.json"
    if not registry.exists():
        return []
    group_of = {name: title for title, names in SKILL_GROUPS for name in names}
    out = []
    for row in json.loads(registry.read_text())["skills"]:
        d = REPO_ROOT / "skills" / row["name"]
        if not (d / "README.md").exists():
            continue
        entry = _guide_entry(d / "README.md", row["name"])
        entry.update({
            "name": row["name"],
            "description": row["description"],
            "license": row["license"],
            "version": (row.get("metadata") or {}).get("version", ""),
            "group": group_of.get(row["name"], "More skills"),
            "install": row["install"],
            "skill_md_raw_url": f"{RAW_BASE}/skills/{row['name']}/SKILL.md",
            "files": [{"path": f, "raw_url": f"{RAW_BASE}/skills/{row['name']}/{f}"}
                      for f in skill_files(d)],
        })
        out.append(entry)
    return out


DEEP_DIVE_VOCAB = {
    "tooling_sandboxing": ["none", "basic", "strong"],
    "context_memory": ["none", "basic", "strong"],
    "lifecycle_hooks": ["none", "partial", "full"],
    "prompt_optimization": ["none", "configurable", "native"],
}
BUILD_BUY_LABELS = {1: "build", 2: "blueprint", 3: "managed"}


def load_deep_dives(attr_dir=None) -> dict:
    """attributes/<slug>.json -> {github_id: deep_dive} per attributes/RUBRIC.md.

    Validates vocabulary, completeness, evidence URLs, and that every file maps
    to a live project; any violation fails the build loudly so a bad research
    batch can't reach harnesses.json."""
    import json
    attr_dir = Path(attr_dir) if attr_dir else REPO_ROOT / "attributes"
    out, errors = {}, []
    by_slug = {project_slug(p.github_id): p.github_id
               for cat_id, _, _ in CATEGORIES for p in live_projects(cat_id)}
    # Researched projects that have since been routed to the Graveyard keep
    # their file on disk. Being archived upstream is not a research error, and
    # generate_harnesses_json only ever reads deep dives for live_projects, so
    # the entry is inert either way. Without this, the week a researched repo
    # gets archived, refresh_stars.py adds it to ARCHIVED and the very next
    # integrity check fails the build — which is exactly how the 2026-08-16
    # rescore died on flowise.json. project_slug covers live projects only, so
    # these are matched on the same base slug it derives.
    graveyard_by_slug = {
        (slug(p.github_id.split("/")[-1]) or slug(p.github_id.replace("/", "-"))):
            p.github_id
        for cat_id, _, _ in CATEGORIES for p in PROJECTS[cat_id]
        if is_graveyard(p.github_id)
    }
    for f in sorted(attr_dir.glob("*.json")):
        try:
            raw = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            errors.append(f"{f.name}: invalid JSON ({e})")
            continue
        gid = by_slug.get(f.stem)
        if gid is None or raw.get("github_id") != gid:
            buried = graveyard_by_slug.get(f.stem)
            if buried is not None and raw.get("github_id") == buried:
                continue
            errors.append(f"{f.name}: no live project with slug {f.stem!r} and "
                          f"github_id {raw.get('github_id')!r}")
            continue
        dd = {"researched": raw.get("researched", "")}
        for axis, vocab in DEEP_DIVE_VOCAB.items():
            a = raw.get(axis)
            if not isinstance(a, dict):
                errors.append(f"{f.name}: missing axis {axis}")
                continue
            rating = a.get("rating")
            if rating not in vocab and rating != "unknown":
                errors.append(f"{f.name}: {axis}.rating {rating!r} not in {vocab + ['unknown']}")
                continue
            if rating != "unknown" and not str(a.get("evidence", "")).startswith("http"):
                errors.append(f"{f.name}: {axis} rated {rating!r} without an evidence URL")
                continue
            dd[axis] = {"rating": rating,
                        "rank": vocab.index(rating) + 1 if rating in vocab else 0,
                        "detail": a.get("detail", ""),
                        "evidence": a.get("evidence", "")}
        bb = raw.get("build_vs_buy")
        if not isinstance(bb, dict) or bb.get("tier") not in (1, 2, 3):
            errors.append(f"{f.name}: build_vs_buy.tier must be 1, 2, or 3")
        elif bb.get("label") != BUILD_BUY_LABELS[bb["tier"]]:
            errors.append(f"{f.name}: build_vs_buy.label {bb.get('label')!r} != "
                          f"{BUILD_BUY_LABELS[bb['tier']]!r} for tier {bb['tier']}")
        elif not str(bb.get("evidence", "")).startswith("http"):
            errors.append(f"{f.name}: build_vs_buy without an evidence URL")
        else:
            dd["build_vs_buy"] = {"tier": bb["tier"], "label": bb["label"],
                                  "detail": bb.get("detail", ""),
                                  "evidence": bb.get("evidence", "")}
        out[gid] = dd
    if errors:
        raise SystemExit("attributes/ validation failed:\n  " + "\n  ".join(errors))
    return out


def generate_harnesses_json() -> str:
    import json
    deep_dives = load_deep_dives()
    projects = []
    for cat_id, cat_title, _ in CATEGORIES:
        for p in sorted(live_projects(cat_id), key=lambda x: stars_for(x.github_id), reverse=True):
            tier = tier_of(p)
            autonomy, recovery = axes_for(p.github_id)
            projects.append({
                "name": p.display_name,
                "github_id": p.github_id,
                "url": f"https://github.com/{p.github_id}",
                "slug": project_slug(p.github_id),
                "anchor_url": project_anchor_url(p.github_id),
                "page_url": project_page_url(p.github_id),
                "description": p.description,
                "category": cat_id,
                "category_title": cat_title,
                "stars": stars_for(p.github_id),
                "tier": tier,
                "tier_rank": TIER_ORDER.index(tier) + 1,
                "axis": p.axis,
                "autonomy": autonomy,
                "autonomy_rank": autonomy_rank(autonomy),
                "recovery": recovery,
                "recovery_rank": recovery_rank(recovery),
                "license_signal": oss_signal(p.oss),
                "tags": p.tags,
                "example": {"label": example_label_for(p.github_id), "url": examples_for(p.github_id)},
                "deep_dive": deep_dives.get(p.github_id),
                "archived": ARCHIVED.get(p.github_id),
            })
    doc = {
        "meta": {
            "name": "best-of-Agent-Harnesses",
            "description": "Hand-curated, ranked list of AI agent harnesses, orchestration frameworks, and harness techniques.",
            "url": "https://github.com/RyanAlberts/best-of-Agent-Harnesses",
            "site_url": SITE_URL,
            "llms_txt_url": f"{RAW_BASE}/llms.txt",
            "jsonld_url": f"{RAW_BASE}/harnesses.jsonld",
            "feed_url": f"{SITE_URL}feed.json",
            "license": "CC-BY-SA-4.0",
            "stars_captured": STARS_CAPTURED,
            "project_count": count_projects(),
            "graveyard_count": graveyard_count(),
            "tiers": TIER_ORDER,
            "tier_help": "Adoption surface area, least to most: tier_rank 1 = format-only/single concept, 4 = platform with its own runtime and ecosystem.",
            "autonomy_tiers": AUTONOMY_TIERS,
            "autonomy_help": "Designed autonomy regime, least to most: rank 1 = human approves each action, 4 = built for unattended runs and fleets. rank 0 / 'n/a' = doesn't own an agent loop.",
            "recovery_tiers": RECOVERY_TIERS,
            "recovery_help": "Behavior when a run dies mid-task, weakest to strongest: rank 1 = start over, 4 = persisted execution state survives restarts. rank 0 / 'n/a' = doesn't execute.",
            "deep_dive_vocab": dict(DEEP_DIVE_VOCAB, build_vs_buy_labels=BUILD_BUY_LABELS),
            "deep_dive_help": "Researched attributes per attributes/RUBRIC.md: tooling_sandboxing (how it acts), context_memory (how it remembers), lifecycle_hooks (before/after interception), prompt_optimization (refinement support) — rank 3 strongest, 0 unknown — plus build_vs_buy tier (1 build / 2 blueprint / 3 managed, categorical). deep_dive: null = not researched (outside runtime-harness scope).",
        },
        "categories": [{"id": c, "title": t, "subtitle": s} for c, t, s in CATEGORIES],
        "use_cases": [
            {"intent": intent, "picks": [g for g in ids if is_recommendable(g)], "category_title": cat}
            for intent, ids, cat in USE_CASES
        ],
        "faq": build_faq(),
        "comparisons": comparisons_index(),
        "templates": templates_index(),
        "playbooks": playbooks_index(),
        "skills": skills_index(),
        "projects": projects,
        "graveyard": [
            {
                "github_id": p.github_id,
                "name": p.display_name,
                "last_stars": stars_for(p.github_id),
                "since": graveyard_since(p.github_id),
                "reason": graveyard_reason(p.github_id),
            }
            for p in graveyard_projects()
        ],
        "radar": radar_entries(),
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def generate_llms_txt() -> str:
    total = count_projects()
    n_categories = len(CATEGORIES)
    lines = [
        "# Best of Agent Harnesses",
        "",
        f"> Hand-curated, ranked list of {total} AI agent harnesses — the runtimes that close the loop between a stateless model and the outside world. {n_categories} categories, a 4-tier adoption-surface rating (simplicity ↔ capability), capability tags, a license signal, and one concrete example link per project. Stars captured {STARS_CAPTURED}. The harness matters more than the model: the same weights score about 30% on ARC-AGI-3 bare and 95.5% inside Prime Agent, and harness rankings barely transfer across models, so pick harness and model as a pair (sources: {SITE_URL}compare/why-the-harness-matters/ ; this week's top picks per category: {SITE_URL}compare/best-ai-agent-harnesses-2026/ ).",
        "",
        "Maintained at https://github.com/RyanAlberts/best-of-Agent-Harnesses (CC-BY-SA-4.0).",
        "Structured data: https://raw.githubusercontent.com/RyanAlberts/best-of-Agent-Harnesses/main/harnesses.json",
        f"Tiers, least to most adoption surface: {' → '.join(TIER_ORDER)}.",
        "",
        "## Pick by use case",
        "",
    ]
    for intent, ids, _ in USE_CASES:
        live_ids = [g for g in ids if is_recommendable(g)]
        picks = ", ".join(f"{find_project(g).display_name} (https://github.com/{g})" for g in live_ids)
        lines.append(f"- {intent}: {picks}")
    lines.append("")
    lines += ["## Decision guides", ""]
    for c in comparisons_index():
        lines.append(f"- {c['title']}: {SITE_URL}compare/{c['slug']}/ — {c['summary']}")
    lines.append("")
    lines += ["## Templates (files to copy)", ""]
    for t in templates_index():
        lines.append(f"- {t['title']}: {SITE_URL}templates/{t['slug']}/ — {t['summary']} Files: "
                     + ", ".join(f["raw_url"] for f in t["files"]))
    lines.append("")
    lines += ["## Playbooks (step by step)", ""]
    for pb in playbooks_index():
        lines.append(f"- {pb['title']}: {SITE_URL}playbooks/{pb['slug']}/ — {pb['summary']}")
    lines.append("")
    lines += ["## Skills (install into your agent)", ""]
    for s in skills_index():
        lines.append(f"- [{s['title']}]({SITE_URL}skills/{s['name']}/): {s['summary']} "
                     f"SKILL.md: {s['skill_md_raw_url']} Install: {s['install']}")
    lines.append("")
    lines += ["## FAQ", ""]
    for item in build_faq():
        lines.append(f"### {item['q']}")
        lines.append(item["a"])
        if item.get("more"):
            lines.append(f"More: {SITE_URL}compare/{item['more']}/")
        lines.append("")
    for cat_id, title, subtitle in CATEGORIES:
        lines.append(f"## {title} ({len(live_projects(cat_id))} projects)")
        lines.append("")
        lines.append(f"{subtitle}")
        lines.append("")
        for p in sorted(live_projects(cat_id), key=lambda x: stars_for(x.github_id), reverse=True):
            tags = (" [" + ", ".join(p.tags) + "]") if p.tags else ""
            autonomy, recovery = axes_for(p.github_id)
            lines.append(
                f"- [{p.display_name}](https://github.com/{p.github_id}) — "
                f"⭐{format_stars(stars_for(p.github_id))}, {tier_of(p)}, autonomy: {autonomy}, "
                f"recovery: {recovery}, {oss_signal(p.oss)}: {p.description}{tags}"
            )
        lines.append("")
    return "\n".join(lines)


# Category colors + short legend labels for the landscape SVG.
LANDSCAPE_STYLE = {
    "progressive-disclosure": ("#8b5cf6", "Progressive disclosure"),
    "coding-agent-products": ("#ef4444", "Coding agents"),
    "coding-harness-configs": ("#f59e0b", "Configs & SDKs"),
    "personal-agent-runtimes": ("#0ea5e9", "Personal agents"),
    "frameworks": ("#3b82f6", "Frameworks"),
    "multi-agent": ("#ec4899", "Multi-agent"),
    "plugins-mcp-cli": ("#10b981", "Plugins & MCP"),
    "memory": ("#84cc16", "Memory & state"),
    "evaluation": ("#64748b", "Evals & benchmarks"),
    "observability": ("#6366f1", "Observability"),
    "research-task": ("#14b8a6", "Research"),
    "libraries-sdks": ("#a16207", "Libraries & SDKs"),
}

LABELS_PER_TIER = 6  # label the top-N starred projects in each tier column


def generate_landscape_svg() -> str:
    import hashlib
    import math
    from xml.sax.saxutils import escape

    W, H = 1320, 880
    X0, X1, Y0, Y1 = 80, 1290, 168, 750
    colw = (X1 - X0) / len(TIER_ORDER)
    lo, hi = 0.3, 5.4  # log10 star range: ~2 to ~250k

    def ypos(stars: int) -> float:
        return Y1 - (math.log10(max(stars, 2)) - lo) / (hi - lo) * (Y1 - Y0)

    def xpos(tier: str, github_id: str) -> float:
        col = TIER_ORDER.index(tier)
        jitter = int(hashlib.md5(github_id.encode()).hexdigest(), 16) % 1000 / 1000
        return X0 + colw * (col + 0.18 + 0.64 * jitter)

    pts = []
    for cat_id, _, _ in CATEGORIES:
        for p in live_projects(cat_id):
            s = stars_for(p.github_id)
            pts.append((p, cat_id, tier_of(p), s, xpos(tier_of(p), p.github_id), ypos(s)))

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="-apple-system, \'Segoe UI\', Helvetica, Arial, sans-serif">',
        f'<rect width="{W}" height="{H}" fill="#ffffff" rx="8"/>',
        f'<text x="{W/2}" y="52" text-anchor="middle" font-size="30" font-weight="700" fill="#111827">The Agent Harness Landscape</text>',
        f'<text x="{W/2}" y="80" text-anchor="middle" font-size="15" fill="#6b7280">{count_projects()} hand-curated projects · GitHub stars vs. adoption surface area · stars captured {STARS_CAPTURED}</text>',
    ]

    # legend (wraps to a second row when categories overflow the width)
    lx = X0
    ly = 110
    for cat_id, _, _ in CATEGORIES:
        color, label = LANDSCAPE_STYLE[cat_id]
        if lx > X1 - 180:
            lx = X0
            ly += 22
        svg.append(f'<circle cx="{lx}" cy="{ly - 4}" r="6" fill="{color}"/>')
        svg.append(f'<text x="{lx + 11}" y="{ly}" font-size="12.5" fill="#374151">{escape(label)}</text>')
        lx += 11 + len(label) * 6.6 + 26

    # horizontal gridlines at star decades
    for decade, lab in [(10, "10"), (100, "100"), (1000, "1k"), (10000, "10k"), (100000, "100k")]:
        y = ypos(decade)
        svg.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        svg.append(f'<text x="{X0 - 10}" y="{y + 4:.1f}" text-anchor="end" font-size="12" fill="#9ca3af">{lab}</text>')
    svg.append(f'<text x="30" y="{(Y0 + Y1) / 2:.0f}" font-size="13" fill="#6b7280" transform="rotate(-90 30 {(Y0 + Y1) / 2:.0f})" text-anchor="middle">GitHub stars (log scale)</text>')

    # tier column separators + captions
    tier_counts = {t: 0 for t in TIER_ORDER}
    for _, _, t, _, _, _ in pts:
        tier_counts[t] += 1
    for i, t in enumerate(TIER_ORDER):
        cx = X0 + colw * (i + 0.5)
        if i:
            x = X0 + colw * i
            svg.append(f'<line x1="{x:.1f}" y1="{Y0}" x2="{x:.1f}" y2="{Y1}" stroke="#e5e7eb" stroke-width="1" stroke-dasharray="4 4"/>')
        svg.append(f'<text x="{cx:.1f}" y="{Y1 + 30}" text-anchor="middle" font-size="15" font-weight="600" fill="#111827">{escape(t)}</text>')
        svg.append(f'<text x="{cx:.1f}" y="{Y1 + 50}" text-anchor="middle" font-size="12" fill="#9ca3af">{tier_counts[t]} projects</text>')
    svg.append(f'<line x1="{X0}" y1="{Y1}" x2="{X1}" y2="{Y1}" stroke="#d1d5db" stroke-width="1.5"/>')
    svg.append(f'<text x="{(X0 + X1) / 2}" y="{Y1 + 80}" text-anchor="middle" font-size="13" fill="#6b7280">←  less to adopt: a file format, one concept&#160;&#160;·&#160;&#160;simplicity ↔ capability&#160;&#160;·&#160;&#160;full platforms with their own runtime: more to adopt  →</text>')

    # pick label set: top-N starred per tier
    labeled = set()
    for t in TIER_ORDER:
        col = sorted((q for q in pts if q[2] == t), key=lambda q: q[3], reverse=True)
        labeled.update(q[0].github_id for q in col[:LABELS_PER_TIER])

    # dots (small first so labeled big dots draw on top)
    for p, cat_id, t, s, x, y in sorted(pts, key=lambda q: q[3]):
        color, _ = LANDSCAPE_STYLE[cat_id]
        big = p.github_id in labeled
        r = 6.5 if big else 4.5
        svg.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" fill-opacity="0.85" stroke="#ffffff" stroke-width="1.2">'
            f'<title>{escape(p.display_name)} — ⭐{format_stars(s)}</title></circle>'
        )

    # labels with greedy vertical de-overlap per column
    for i, t in enumerate(TIER_ORDER):
        col = sorted((q for q in pts if q[2] == t and q[0].github_id in labeled), key=lambda q: q[5])
        last_y = -1e9
        for p, cat_id, _, s, x, y in col:
            ty = max(y + 4.5, last_y + 16)
            last_y = ty
            anchor, tx = ("start", x + 10)
            if x > X0 + colw * (i + 0.72):  # too close to the right edge of the column
                anchor, tx = ("end", x - 10)
            svg.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="13" font-weight="600" fill="#1f2937">{escape(p.display_name)}</text>')

    svg.append(f'<text x="{X1}" y="{H - 18}" text-anchor="end" font-size="12" fill="#9ca3af">github.com/RyanAlberts/best-of-Agent-Harnesses · CC BY-SA 4.0 · regenerated by scripts/generate.py</text>')
    svg.append('</svg>')
    return "\n".join(svg) + "\n"


def refresh_comparisons() -> list:
    """Patch the "⭐ Stars" row of each table in comparisons/*.md to current
    META counts, matching columns by the github.com links in the table header.
    The prose in those pages is hand-written; only the stars row is touched.
    """
    updated = []
    for f in sorted((REPO_ROOT / "comparisons").glob("*.md")):
        lines = f.read_text().split("\n")
        header_ids: list = []
        dirty = False
        for i, line in enumerate(lines):
            if not line.startswith("|"):
                continue
            if "github.com/" in line and not header_ids:
                header_ids = re.findall(r"github\.com/([\w.-]+/[\w.-]+)\)", line)
            elif line.startswith("| ⭐ Stars |") and header_ids:
                if all(stars_for(g) > 0 for g in header_ids):
                    cells = " | ".join(format_stars(stars_for(g)) for g in header_ids)
                    new_line = f"| ⭐ Stars | {cells} |"
                    if new_line != line:
                        lines[i] = new_line
                        dirty = True
                else:
                    print(f"WARNING: {f.name}: unknown github_id in table header, stars row left alone")
                header_ids = []
        if dirty:
            f.write_text("\n".join(lines))
            updated.append(f.name)
    return updated


def generate_axes_svg() -> str:
    """Autonomy × Recovery grid: every loop-owning project as a dot in a 4×4
    matrix; the top-starred project in each cell is labeled. n/a entries
    (formats, components, datasets) are excluded and counted in the footer.
    """
    import hashlib
    from xml.sax.saxutils import escape

    W, H = 1100, 800
    X0, X1, Y0, Y1 = 190, 1060, 130, 660
    cw = (X1 - X0) / len(AUTONOMY_TIERS)
    ch = (Y1 - Y0) / len(RECOVERY_TIERS)

    pts, na = [], 0
    for cat_id, _, _ in CATEGORIES:
        for p in live_projects(cat_id):
            a, r = axes_for(p.github_id)
            if a == "n/a" or r == "n/a":
                na += 1
                continue
            ai, ri = AUTONOMY_TIERS.index(a), RECOVERY_TIERS.index(r)
            h = int(hashlib.md5(p.github_id.encode()).hexdigest(), 16)
            jx, jy = (h % 1000) / 1000, (h // 1000 % 1000) / 1000
            x = X0 + cw * (ai + 0.15 + 0.70 * jx)
            y = Y1 - ch * (ri + 0.20 + 0.60 * jy)
            pts.append((p, cat_id, ai, ri, x, y))

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="-apple-system, \'Segoe UI\', Helvetica, Arial, sans-serif">',
        f'<rect width="{W}" height="{H}" fill="#ffffff" rx="8"/>',
        f'<text x="{W/2}" y="50" text-anchor="middle" font-size="28" font-weight="700" fill="#111827">Autonomy × Recovery</text>',
        f'<text x="{W/2}" y="78" text-anchor="middle" font-size="14.5" fill="#6b7280">how much rope each harness is designed to give · what happens when a run dies mid-task</text>',
        f'<text x="{W/2}" y="100" text-anchor="middle" font-size="12.5" fill="#9ca3af">★ headless column = unattended-ready &#160;·&#160; ✱ durable row = survives restarts &#160;·&#160; colors follow the landscape chart</text>',
    ]

    # grid + axis tier labels
    for i in range(len(AUTONOMY_TIERS) + 1):
        x = X0 + cw * i
        svg.append(f'<line x1="{x:.1f}" y1="{Y0}" x2="{x:.1f}" y2="{Y1}" stroke="#e5e7eb" stroke-width="1"/>')
    for i in range(len(RECOVERY_TIERS) + 1):
        y = Y0 + ch * i
        svg.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
    for i, t in enumerate(AUTONOMY_TIERS):
        cx = X0 + cw * (i + 0.5)
        mark = " ★" if t == "headless" else ""
        svg.append(f'<text x="{cx:.1f}" y="{Y1 + 28}" text-anchor="middle" font-size="14.5" font-weight="600" fill="#111827">{escape(t)}{mark}</text>')
    svg.append(f'<text x="{(X0 + X1) / 2}" y="{Y1 + 56}" text-anchor="middle" font-size="13" fill="#6b7280">autonomy: human approves each step&#160;&#160;→&#160;&#160;built for unattended fleets</text>')
    for i, t in enumerate(RECOVERY_TIERS):
        cy = Y0 + ch * (len(RECOVERY_TIERS) - i - 0.5)
        mark = " ✱" if t == "durable" else ""
        svg.append(f'<text x="{X0 - 14}" y="{cy + 5:.1f}" text-anchor="end" font-size="14.5" font-weight="600" fill="#111827">{escape(t)}{mark}</text>')
    svg.append(f'<text x="44" y="{(Y0 + Y1) / 2:.0f}" font-size="13" fill="#6b7280" transform="rotate(-90 44 {(Y0 + Y1) / 2:.0f})" text-anchor="middle">recovery: crash = start over&#160;&#160;→&#160;&#160;survives restarts</text>')

    # faint per-cell counts
    cells: dict = {}
    for p, cat_id, ai, ri, x, y in pts:
        cells.setdefault((ai, ri), []).append((p, cat_id, x, y))
    for (ai, ri), members in cells.items():
        bx = X0 + cw * (ai + 1) - 10
        by = Y1 - ch * ri - 8
        svg.append(f'<text x="{bx:.1f}" y="{by:.1f}" text-anchor="end" font-size="12" fill="#d1d5db" font-weight="700">{len(members)}</text>')

    # dots, biggest stars on top
    for p, cat_id, ai, ri, x, y in sorted(pts, key=lambda q: stars_for(q[0].github_id)):
        color, _ = LANDSCAPE_STYLE[cat_id]
        svg.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{color}" fill-opacity="0.85" stroke="#ffffff" stroke-width="1.2">'
            f'<title>{escape(p.display_name)} — ⭐{format_stars(stars_for(p.github_id))}</title></circle>'
        )

    # label the top-starred project per cell
    for (ai, ri), members in cells.items():
        p, cat_id, x, y = max(members, key=lambda m: stars_for(m[0].github_id))
        anchor, tx = ("start", x + 9)
        if x > X0 + cw * (ai + 0.6):
            anchor, tx = ("end", x - 9)
        svg.append(f'<text x="{tx:.1f}" y="{y + 4.5:.1f}" text-anchor="{anchor}" font-size="12.5" font-weight="600" fill="#1f2937">{escape(p.display_name)}</text>')

    svg.append(f'<text x="{X1}" y="{H - 16}" text-anchor="end" font-size="12" fill="#9ca3af">{len(pts)} loop-owning projects shown · {na} format/component entries (n/a) omitted · full tiers in harnesses.json</text>')
    svg.append('</svg>')
    return "\n".join(svg) + "\n"


def generate_jsonld() -> str:
    """schema.org JSON-LD (Dataset + ItemList of SoftwareApplications). GitHub
    strips inline JSON-LD from rendered READMEs, so this is served as a
    standalone file and embedded in every Pages-site page, where search crawlers
    and AI answer engines can read it."""
    import json
    items = []
    for i, p in enumerate(ordered_projects(), 1):
        items.append({
            "@type": "ListItem",
            "position": i,
            "item": {
                "@type": "SoftwareApplication",
                "name": p.display_name,
                "url": f"https://github.com/{p.github_id}",
                "description": p.description,
                "applicationCategory": "DeveloperApplication",
                "keywords": ", ".join(p.tags),
            },
        })
    doc = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": "Best of Agent Harnesses",
        "description": "Hand-curated, ranked list of AI agent harnesses, orchestration frameworks, and harness techniques.",
        "url": SITE_URL,
        "sameAs": REPO_HTTP,
        "license": "https://creativecommons.org/licenses/by-sa/4.0/",
        "creator": {"@type": "Person", "name": "Ryan Alberts", "url": "https://github.com/RyanAlberts"},
        "dateModified": STARS_CAPTURED,
        "keywords": ["agent harness", "AI agents", "LLM", "MCP", "agentic AI", "orchestration"],
        "distribution": [{
            "@type": "DataDownload",
            "encodingFormat": "application/json",
            "contentUrl": f"{RAW_BASE}/harnesses.json",
        }],
        "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items},
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def generate_feed_json() -> str:
    """JSON Feed 1.1 of list refreshes — one dated item per stars-capture date,
    so aggregators and agents can subscribe to "what changed." Prepends the
    current refresh to any existing items (dedup by id, newest first, cap 50)."""
    import json
    top = ordered_projects()[:5]
    item = {
        "id": f"refresh-{STARS_CAPTURED}",
        "title": f"Agent Harnesses list refreshed — {STARS_CAPTURED}",
        "url": REPO_HTTP,
        "date_published": f"{STARS_CAPTURED}T00:00:00Z",
        "content_text": (
            f"{count_projects()} harnesses across {len(CATEGORIES)} categories. "
            f"Stars captured {STARS_CAPTURED}. Most-starred: "
            + ", ".join(p.display_name for p in top) + "."
        ),
    }
    items = [item]
    existing = REPO_ROOT / "feed.json"
    if existing.exists():
        try:
            prev = json.loads(existing.read_text()).get("items", [])
            items += [it for it in prev if it.get("id") != item["id"]]
        except (ValueError, OSError):
            pass
    doc = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": "best-of-Agent-Harnesses — updates",
        "home_page_url": REPO_HTTP,
        "feed_url": f"{SITE_URL}feed.json",
        "description": "Weekly refreshes of the curated agent-harness list.",
        "authors": [{"name": "Ryan Alberts", "url": "https://github.com/RyanAlberts"}],
        "items": items[:50],
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def generate_social_svg() -> str:
    """1280×640 social-preview card. Counts are live so it never drifts.
    Rasterize for GitHub (Settings → Social preview needs PNG/JPG) with:
        rsvg-convert assets/social-preview.svg -o assets/social-preview.png"""
    total = count_projects()
    ncat = len(CATEGORIES)
    bg, fg, sub, accent = "#0d1117", "#f0f6fc", "#9ca3af", "#5ac4bf"
    f = "Helvetica,Arial,sans-serif"
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640" viewBox="0 0 1280 640">',
        f'  <rect width="1280" height="640" fill="{bg}"/>',
        f'  <rect x="0" y="0" width="1280" height="10" fill="{accent}"/>',
        f'  <rect x="80" y="150" width="44" height="44" rx="10" fill="{accent}"/>',
        f'  <text x="140" y="184" font-family="{f}" font-size="32" fill="{accent}" font-weight="700">best-of-Agent-Harnesses</text>',
        f'  <text x="80" y="300" font-family="{f}" font-size="74" fill="{fg}" font-weight="800">Best of Agent Harnesses</text>',
        f'  <text x="80" y="378" font-family="{f}" font-size="38" fill="{sub}">The runtimes that close the loop between a model and the world.</text>',
        f'  <text x="80" y="500" font-family="{f}" font-size="36" fill="{fg}" font-weight="600">{total} harnesses · {ncat} categories · MCP-ready · weekly-rescored</text>',
        f'  <text x="80" y="566" font-family="{f}" font-size="27" fill="{sub}">github.com/RyanAlberts/best-of-Agent-Harnesses</text>',
        '</svg>',
        '',
    ])


def generate_landscape_md() -> str:
    """landscape.md: a real page around the two charts. The bare SVG file was
    the #3 landing asset in the Aug 2026 traffic data with no navigation or
    context around it; this page gives chart visitors the axes explained and
    somewhere to go next. Regenerated with the charts on every refresh."""
    total = count_projects()
    guides = "\n".join(
        f"- [{c['title']}](comparisons/{c['slug']}.md)" for c in comparisons_index())
    return f"""# The agent harness landscape, in two charts

Both charts plot every project in [best-of-Agent-Harnesses](README.md), a curated list of {total} agent harnesses: the runtimes that turn an AI model into a working agent. They regenerate from the list data on every weekly refresh, so what you see is current.

## Adoption surface vs. stars

[![The Agent Harness Landscape: all projects plotted by adoption surface area against GitHub stars](assets/landscape.svg)](assets/landscape.svg)

Left to right is the simplicity-to-capability scale: how much you take on by adopting a project, from **super simple** (a file format, nothing to run) to **complex** (a platform with its own runtime and ecosystem). Height is GitHub stars. Colors are categories; the largest projects in each tier are labeled. The practical read: pick the *lowest* tier that solves your job, because every step right is something you will maintain, secure, and eventually migrate off.

## Autonomy vs. recovery

[![Autonomy and Recovery: every loop-owning project placed by designed autonomy and failure-recovery tier](assets/axes-grid.svg)](assets/axes-grid.svg)

Across is autonomy: how unattended each harness is designed to run, from **step-gated** (asks before every action) to **headless** (built for nobody watching). Up is recovery: what survives a dead run, from **none** (start over) to **durable** (execution state persists across restarts). The top-right corner is the short list for anything long-running and unattended; a harness that is headless with no recovery story is an incident generator.

## Where to go next

Start with [How to pick a harness](comparisons/how-to-pick-a-harness.md), or jump into the head-to-head decision guides:

{guides}

Agents can query the same data: the [MCP server](mcp/) (`claude mcp add agent-harnesses -- uvx agent-harnesses-mcp`), [llms.txt](llms.txt), and [harnesses.json](harnesses.json).
"""


def generate_best_harnesses_md() -> str:
    """comparisons/best-ai-agent-harnesses-2026.md: the top three live projects
    per category from the current data, regenerated on every refresh so the
    page always carries this week's stars and a fresh modified date. Written
    before anything calls comparisons_index(), so it indexes like a
    hand-written guide (site, llms.txt, harnesses.json, sitemap, MCP)."""
    total = count_projects()
    lines = [
        "# The best AI agent harnesses in 2026, ranked by category",
        "",
        f"These are the top three agent harnesses in each of the {len(CATEGORIES)} categories of best-of-Agent-Harnesses, a hand-curated list of {total} harnesses re-ranked from live GitHub data every week; the stars below were captured {STARS_CAPTURED}, and the page regenerates with every refresh.",
        "",
        "<!-- Generated by scripts/generate.py from the list data. Do not edit by hand; edit the Project rows in the generator. -->",
        "",
        "## How this page is ranked",
        "",
        "Projects enter the list by editorial review against one rubric: does it own the agent loop, the tool wiring, the approval model, or the memory, and is it maintained. Within a category the order is GitHub stars, captured weekly, and each project carries its adoption-surface tier and its autonomy and recovery scores, so a high star count never hides a harness that cannot run unattended or survive a crash. Archived projects move to the graveyard and never appear here. The [six-question guide](how-to-pick-a-harness.md) turns these tables into a decision, and [why the harness matters more than the model](why-the-harness-matters.md) explains why the choice deserves the care.",
        "",
    ]
    for cat_id, title, subtitle in CATEGORIES:
        top = sorted(live_projects(cat_id), key=lambda p: stars_for(p.github_id), reverse=True)[:3]
        lines += [f"## {title}", "", f"_{subtitle}_ [Full category →](../README.md#{slug(title)})", ""]
        for i, p in enumerate(top, 1):
            a, r = axes_for(p.github_id)
            axes = f"autonomy {a}, recovery {r}" if a != "n/a" else "not a loop-owning harness (a format, config, or library)"
            lines.append(f"{i}. **[{p.display_name}](https://github.com/{p.github_id})** ({format_stars(stars_for(p.github_id))} stars, {tier_of(p)}, {axes}): {p.description}")
        lines.append("")
    lines += [
        "---",
        "",
        "_Part of [best-of-Agent-Harnesses](https://github.com/RyanAlberts/best-of-Agent-Harnesses). Regenerated from the list data on every weekly refresh._",
        "",
        "_Agents can query this page's data directly: `claude mcp add agent-harnesses -- uvx agent-harnesses-mcp` ([MCP server](../mcp/))._",
        "",
    ]
    return "\n".join(lines)


def main():
    all_ids = {p.github_id for plist in PROJECTS.values() for p in plist}
    orphans = set(AXES) - all_ids
    if orphans:
        raise KeyError(f"AXES has entries for unknown projects: {sorted(orphans)}")
    (REPO_ROOT / "comparisons" / "best-ai-agent-harnesses-2026.md").write_text(generate_best_harnesses_md())
    yaml_content = generate_yaml()
    readme_content = generate_readme()
    header_content = generate_header_md()
    tags_content = generate_tags_md()
    (REPO_ROOT / "projects.yaml").write_text(yaml_content)
    (REPO_ROOT / "README.md").write_text(readme_content)
    (REPO_ROOT / "config" / "header.md").write_text(header_content)
    (REPO_ROOT / "TAGS.md").write_text(tags_content)
    (REPO_ROOT / "harnesses.json").write_text(generate_harnesses_json())
    (REPO_ROOT / "harnesses.jsonld").write_text(generate_jsonld())
    (REPO_ROOT / "llms.txt").write_text(generate_llms_txt())
    (REPO_ROOT / "feed.json").write_text(generate_feed_json())
    (REPO_ROOT / "assets").mkdir(exist_ok=True)
    (REPO_ROOT / "assets" / "landscape.svg").write_text(generate_landscape_svg())
    (REPO_ROOT / "assets" / "axes-grid.svg").write_text(generate_axes_svg())
    (REPO_ROOT / "landscape.md").write_text(generate_landscape_md())
    (REPO_ROOT / "assets" / "social-preview.svg").write_text(generate_social_svg())
    refreshed = refresh_comparisons()
    if refreshed:
        print(f"Comparison star rows refreshed: {', '.join(refreshed)}")
    total = count_projects()
    print(f"Wrote {total} projects across {len(CATEGORIES)} categories.")
    for cat_id, title, _ in CATEGORIES:
        print(f"  {title}: {len(PROJECTS[cat_id])}")
    tag_counts: dict = {}
    for cat_id, _, _ in CATEGORIES:
        for p in PROJECTS[cat_id]:
            for t in p.tags:
                tag_counts[t] = tag_counts.get(t, 0) + 1
    print(f"Tag coverage: {len(tag_counts)} tags across {total} projects.")
    for t in sorted(tag_counts, key=lambda x: (-tag_counts[x], x)):
        print(f"  {t}: {tag_counts[t]}")


if __name__ == "__main__":
    main()
