<!-- markdownlint-disable -->
# Tags — cross-reference

_Auto-generated from `scripts/generate.py`. 206 projects across 22 canonical tags. Edit projects in `generate.py` (not here) and rerun the script._

Tag chips appear next to each project in [README.md](README.md). This page lists every tag once with the projects that carry it, grouped by category and sorted by GitHub stars within each category.

## All tags

[`mcp`](#mcp) (44) · [`memory`](#memory) (48) · [`multi-agent`](#multi-agent) (38) · [`evals`](#evals) (22) · [`voice`](#voice) (2) · [`vision`](#vision) (5) · [`browser`](#browser) (16) · [`sandbox`](#sandbox) (38) · [`low-code`](#low-code) (5) · [`rag`](#rag) (9) · [`tool-discovery`](#tool-discovery) (4) · [`training`](#training) (5) · [`workflow`](#workflow) (15) · [`typed`](#typed) (3) · [`local`](#local) (8) · [`provider-agnostic`](#provider-agnostic) (12) · [`cli`](#cli) (43) · [`ide`](#ide) (21) · [`tui`](#tui) (8) · [`rust`](#rust) (11) · [`python`](#python) (92) · [`typescript`](#typescript) (56)

---

## `mcp`

**Progressive disclosure harnesses**

- [Headroom](https://github.com/headroomlabs-ai/headroom) — ⭐82.7k — Compresses tool outputs, logs, files, and RAG chunks with content-aware compressors before they reach the model—claimed 20% fewer tokens for coding agents and 60–95% fewer for JSON, same answers. Ships as a library, HTTP proxy, or MCP server, so it drops in front of whatever harness you already run.
- [context-mode](https://github.com/mksglu/context-mode) — ⭐44.8k — Context-window optimization layer that sandboxes tool output before it reaches the model (claimed 98% reduction) and persists session memory across 17 agent platforms via MCP and hooks—progressive disclosure applied to tool results, not just instructions.
- [ToolRAG](https://github.com/antl3x/ToolRAG) — ⭐35 — Semantic tool retrieval for LLMs; serves only the tools the user query demands (MCP-compatible), unlimited tool sets with zero context penalty.

**Coding agent products (IDEs, CLIs, full suites)**

- [opencode](https://github.com/anomalyco/opencode) — ⭐237k — Open-source terminal coding agent (formerly `sst/opencode`; transferred to anomalyco). The **harness** is a multi-provider tool-call loop (Claude, OpenAI, Gemini, local) with strong plugin and MCP support; the TUI is the shell. 100% OSS, very actively shipped.
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — ⭐110k — Google's first-party terminal agent for Gemini. The **harness** is the plugin/MCP tool-call loop; the terminal is the shell—Google's parallel to Claude Code / Codex, not just an API.
- [goose](https://github.com/aaif-goose/goose) — ⭐58.3k — Block-originated Rust agent, now stewarded by the Linux Foundation's Agentic AI Foundation (`aaif-goose/goose`). The **harness** is the MCP/ACP extension model with recipes and provider choice; there's no fixed UI slot—you bolt it into whatever shell you use.
- [Codewhale](https://github.com/codewhale-hq/Codewhale) — ⭐41.3k — Open-source Rust terminal coding agent for any model (40+ providers, local models included). The **harness** pairs a goal-driven work loop with permission modes (Ask, Auto-Review by a reviewer model, Full Access) and an optional workspace-write sandbox, and `/receipts` lists every file it changed, command it ran, and web or MCP call it made; the TUI is the shell.
- [Kilo Code](https://github.com/Kilo-Org/kilocode) — ⭐28.4k — VS Code extension and CLI in the Cline/Roo-Code lineage — a natural pick now that Roo-Code is archived upstream. The **harness** is an approval-gated autonomous-mode loop with a provider/tool marketplace; the IDE is the shell.
- [Roo Code](https://github.com/RooCodeInc/Roo-Code) — ⭐24.2k — VS Code/Cursor extension in the Cline lineage. The **harness** is the approval-gated agent with custom modes and a strong MCP story; the IDE is the UI. Popular community fork when you want that workflow without the upstream extension.
- [jcode](https://github.com/1jehuang/jcode) — ⭐24.2k — Rust terminal coding agent pitched as the most RAM-efficient **harness** in its class; MCP support, multi-provider (Claude/OpenAI).
- [claw-code-agent](https://github.com/HarnessLab/claw-code-agent) — ⭐553 — Python reimplementation of the Claude Code agent architecture with zero external dependencies; interactive chat, streaming, plugin runtime, nested agent delegation, cost tracking, MCP transport—portable harness without the Rust/TS toolchain.
- [intentic](https://github.com/intentic/intentic) — ⭐119 — Self-hosted workspace that runs each coding agent (Claude Code, Codex, Grok, Kimi Code, Antigravity, or any ACP agent through a bridge) in its own Docker container and git worktree, and keeps runs going after the browser closes. The **harness** contribution is the layer around the agent: a plan approval and a per-hunk diff review before a change lands, per-agent MCP servers, and automations that start an agent on a schedule, webhook, or event; whichever agent runs inside owns the loop.

**Coding harness configs and SDKs**

- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) — ⭐8.9k — Official Anthropic SDK (Python + [TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript), [demos](https://github.com/anthropics/claude-agent-sdk-demos), [quickstarts](https://github.com/anthropics/claude-quickstarts)): built-in tools, MCP, long-running coding agents with session bridging.
- [Ouroboros (Q00)](https://github.com/Q00/ouroboros) — ⭐6.5k — Spec-first layer that wraps an existing coding agent (Claude Code, Codex CLI, OpenCode, and ten more runtime families) instead of replacing it. The **harness** pins an acceptance spec before the run and checks it afterwards itself, keeps verify commands and expected outputs out of the worker's contract so the agent is asked for the outcome rather than handed the test, and runs its evolution loop unattended, with lineage kept in an event store that survives restarts.

**Personal agent runtimes**

- [nanobot](https://github.com/HKUDS/nanobot) — ⭐51k — Ultra-lightweight, self-hosted personal agent framework: the **harness** is a Python daemon wiring tools, memory, and MCP into chat/webhook front ends (Telegram, Discord, web); minimal footprint alternative to heavier personal-runtime stacks.
- [Talon](https://github.com/thefalconry/talon) — ⭐79 — Multi-platform personal agent living in Telegram, Discord, Teams, and the terminal. The **harness** is a pluggable-backend loop (Claude, Kilo, OpenCode, Codex, OpenAI Agents) with full MCP tool access and persistent background agents (Goals, Heartbeat, Dream); the chat apps are shells.

**Frameworks**

- [Bee Agent Framework](https://github.com/i-am-bee/beeai-framework) — ⭐3.5k — Python + TypeScript, LF AI–backed; MCP/ACP, workflows, Requirement Agent; the one that pushes "production multi-agent" without LangChain.

**Multi-agent and orchestration**

- [RocketRide](https://github.com/rocketride-org/rocketride-server) — ⭐19.8k — C++ pipeline engine in which agent nodes (CrewAI, LangChain, LlamaIndex, Deep Agents, or its own agent) call other nodes as tools in a loop, alongside non-agent steps such as OCR, PII redaction, and vector stores, with every node traced for tokens, calls, and latency. The **harness** is the engine that runs the pipeline file; the VS Code canvas is the shell, and the same file runs from the CLI, the Python and TypeScript SDKs, or the built-in MCP server.
- [Raven](https://github.com/EverMind-AI/Raven) — ⭐6.5k — EverMind's host agent, with its loop split into memory, planning, capability, and action modules. The **harness** plans complex tasks as DAGs and orchestrates built-in research, coding, design, and on-call agents plus third-party agents (Claude Code, Codex, OpenClaw, Hermes Agent) over ACP, CLI, or OpenAI-compatible APIs, with long-term memory; labeled pre-alpha, with tagged releases since v0.1.0.
- [Switch](https://github.com/sandbox-quantum/switch) — ⭐5.5k — Self-hosted AI teammates that join Slack, Teams, Discord, Telegram, or Mattermost channels over a WebSocket bridge, so people and several agents share one channel and its history. The **harness** contribution is the room layer (room tools over MCP, an ACP adapter for Cursor and Antigravity); each agent CLI still owns its loop.
- [Desplega Agent Swarm](https://github.com/desplega-ai/agent-swarm) — ⭐1.3k — Self-hosted multi-agent orchestration service: a lead agent delegates queued tasks to Claude Code, Codex, and other workers in isolated containers. The **harness** contribution is the lead-to-worker hierarchy, the task queue, shared memory, and review gates, with MCP tools and Slack and GitHub integrations; the workers own their inner loops.
- [CUGA](https://github.com/cuga-project/cuga-agent) — ⭐1.2k — Open-source enterprise agent **harness**: a code-act loop in which the model writes Python that calls MCP, OpenAPI, and LangChain tools as functions inside a restricted sandbox, with results kept as variables, pre-execution verification, reflection, and tool shortlisting; CugaSupervisor coordinates multi-agent teams locally or over A2A, and runtime-enforced policies (intent guards, tool approvals, ToolGuard checks) gate what agents may do. Previously ranked #1 on the AppWorld and WebArena leaderboards; runs on open-weight or hosted models, including air-gapped deployments. Maintained by IBM and open to community contributions.
- [RigLock](https://github.com/Wilson1030/riglock) — ⭐141 — Local-first guardrail and routing layer around CLI coding agents (Claude Code, Codex CLI, Grok). The agent CLIs own their loops; the **harness** contribution is what surrounds a dispatch: routing across model tiers, verification in a separate cold-start session so an author cannot approve its own work, dispatch and merge authority signed with a key kept outside the repo, and deterministic checks on staged changes that use no model tokens. An optional stdio MCP server exposes it to agents.

**Plugins, MCPs, CLI tools**

- [MCP Servers](https://github.com/modelcontextprotocol/servers) — ⭐93.2k — The official reference collection of Model Context Protocol servers (filesystem, git, fetch, memory, time, and more)—the canonical, vetted toolset agents connect to, and the pattern every other MCP server is measured against.
- [Context7](https://github.com/upstash/context7) — ⭐67k — MCP server that injects up-to-date, version-specific library docs into an agent's context on demand; kills the stale-training-data hallucinations that plague codegen.
- [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) — ⭐64.8k — Google's official Chrome DevTools MCP server: exposes console, network, and performance-trace inspection as tool calls agents can drive directly, instead of a human clicking through the DevTools panel.
- [aider](https://github.com/Aider-AI/aider) — ⭐50.6k — Git-aware CLI pair programmer; edits in-repo, supports multiple models and MCP so agents see version control and tools.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — ⭐41.5k — Playwright's official MCP server: structured browser control (navigate, click, fill, extract) via the accessibility tree rather than screenshots, so web tasks stay fast and deterministic.
- [github-mcp-server](https://github.com/github/github-mcp-server) — ⭐35.6k — GitHub's official MCP server (Go): repos, issues, PRs, code search, Actions. Replaces the older community `cyanheads/github-mcp-server` as the canonical way to give agents GitHub access.
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) — ⭐25.3k — Official SDK to build and consume MCP servers/clients in Python; stdio and SSE transports.
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) — ⭐14k — Official MCP implementation for Node/TS; reference for the protocol.
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) — ⭐11.6k — GUI to test and debug MCP servers; inspect tools, resources, and prompts.
- [MCP Registry](https://github.com/modelcontextprotocol/registry) — ⭐7.6k — Official, community-driven registry for MCP servers—the "app store" MCP clients use to discover servers. Maintained by Anthropic + ecosystem maintainers; v0.1 API frozen, production-grade.
- [mcp-context-forge](https://github.com/IBM/mcp-context-forge) — ⭐5.1k — IBM's official AI gateway/registry/proxy that sits in front of any MCP, A2A, or REST/gRPC API: unified endpoint, centralized discovery, guardrails, and plugin support—the enterprise front door for **harness** tool calling.
- [cocoindex-code](https://github.com/cocoindex-io/cocoindex-code) — ⭐3k — Embedded, tree-sitter/AST-based code-search CLI and MCP server that gives coding agents fast semantic lookups over a repo instead of grepping or re-reading whole files into context.
- [puppeteer-real-browser-mcp](https://github.com/withLinda/puppeteer-real-browser-mcp-server) — ⭐27 — Puppeteer MCP with real-browser and anti-detection; for agents that need to drive sites that block headless.
- [Better-OpenCodeMCP](https://github.com/ajhcs/Better-OpenCodeMCP) — ⭐9 — MCP server for OpenCode/Crush: async task execution, model bridging (e.g. Claude→Gemini), process pooling.

**Memory and state**

- [deja](https://github.com/vshulcz/deja-vu) — ⭐2k — Memory layer built from the session transcripts that Claude Code, Codex, Cursor, and 39 other agents already write to disk, so recall starts with history from before it was installed. It wires recall into each **harness** the way that harness supports: hooks at session start, before an edit or command, and after a command fails, plus an MCP tool; local BM25 search in one Go binary, with credentials redacted as the index is built.
- [Hippo](https://github.com/kitfunso/hippo-memory) — ⭐810 — Local memory layer for coding agents: one SQLite store per repo with markdown copies you can commit and review, written without a model call on the default path. It wires that store into each **harness** the way the harness allows: hooks in Claude Code (rules at session start, matching memories on each prompt, a snapshot before compaction), AGENTS.md plus hooks in Codex, a rule plus MCP tools in Cursor, and an MCP server for any other client.

**Evaluation and benchmarking harnesses**

- [agent-qa](https://github.com/vostride/agent-qa) — ⭐847 — Self-improving QA **harness** for web and mobile apps: natural-language tests, memory-backed self-healing, dashboard/CLI, MCP and skills support, plus sandboxed hooks for production regression checks.

**Research and task-specific harnesses**

- [CADground](https://github.com/flatlogic/cadground) — ⭐232 — Open-source 3D workspace that lets an agent inspect real-world scans such as rooms and roofs: it flies a virtual drone through the scan, takes screenshots and measurements, and builds editable CAD geometry it can check against the original. The **harness** contribution is the tool environment, connected over MCP; the agent runtime you attach owns the reasoning loop.

**Libraries and SDKs**

- [pydantic-ai](https://github.com/pydantic/pydantic-ai) — ⭐22k — Type-safe Python agents with Pydantic I/O; multi-provider, MCP, Logfire observability, and human-in-the-loop.
- [strands-agents](https://github.com/strands-agents/harness-sdk) — ⭐9.6k — Model-driven Python SDK; decorators for tools, native MCP, multi-agent; "minimal code" without sacrificing provider choice.
- [open-harness](https://github.com/MaxGfeller/open-harness) — ⭐629 — TypeScript Agent class on Vercel AI SDK; streaming events, filesystem/bash tools, MCP, and subagent delegation.

---

## `memory`

**Progressive disclosure harnesses**

- [context-mode](https://github.com/mksglu/context-mode) — ⭐44.8k — Context-window optimization layer that sandboxes tool output before it reaches the model (claimed 98% reduction) and persists session memory across 17 agent platforms via MCP and hooks—progressive disclosure applied to tool results, not just instructions.

**Coding agent products (IDEs, CLIs, full suites)**

- [OpenHands](https://github.com/OpenHands/OpenHands) — ⭐96.5k — Dockerized software-engineering agent. The **harness** is the bash/editor/browser toolset with micro-agents and event-stream session bridging; Docker is the sandbox. Main OSS choice for teams self-hosting autonomous repo work.
- [crush](https://github.com/charmbracelet/crush) — ⭐29.9k — Charm's terminal coding agent (Charm's fork of the original OpenCode). The **harness** is the tool-calling loop with session persistence; the Bubble Tea TUI is the shell.
- [jcode](https://github.com/1jehuang/jcode) — ⭐24.2k — Rust terminal coding agent pitched as the most RAM-efficient **harness** in its class; MCP support, multi-provider (Claude/OpenAI).
- [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) — ⭐23.3k — Prime Intellect's self-improving coding and research agent. The **harness** is a recursive language model loop (context as a variable, sub-agents as function calls inside a persistent IPython REPL) plus a Continual Harness that lets the agent create, read, update, and delete its own prompts, skills, memory, and sub-agents mid-run; daemon-backed sessions survive a closed terminal, and autonomous mode runs on turn, token, and time budgets. 95.5% on ARC-AGI-3 with Opus 5; the terminal UI is the shell.
- [cc-haha](https://github.com/NanmiCoder/cc-haha) — ⭐15.9k — Local-first desktop workspace **harness** for Claude Code and other agents: multi-agent sessions, Git worktrees, code diffs, a skill marketplace, and chat-app access (WeChat, Telegram, WhatsApp).
- [rpi](https://github.com/bigfish1913/pi-rust) — ⭐460 — Rust coding-agent runtime that began as a reimplementation of Pi and now develops on its own. The embeddable **harness** owns a provider-agnostic streaming agent loop, tool execution, JSONL sessions that resume after a crash from the last committed frame, and a native plugin ABI; the terminal TUI is a shell over the same crates, and a deterministic offline provider covers tests.

**Coding harness configs and SDKs**

- [superpowers](https://github.com/obra/superpowers) — ⭐344k — Performance-oriented harness pack for Claude Code and 13 other harnesses (Codex, Cursor, OpenCode, Gemini CLI, more): skills, instincts, memory, security, research-first workflows. Treats harness engineering itself as the performance lever.
- [planning-with-files](https://github.com/OthmanAdi/planning-with-files) — ⭐28.8k — Skill for persistent, file-based planning across long-running coding-agent sessions: crash-proof markdown plans, session recovery after `/clear`/compaction, and a deterministic completion gate—Manus-style planning as a drop-in **harness** layer via the Agent Skills standard.
- [SWE-agent](https://github.com/SWE-agent/SWE-agent) — ⭐21k — LM-driven harness built for SWE-bench: edit state, command execution, and issue-focused loop—the reference agent stack next to the benchmark itself.
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) — ⭐8.9k — Official Anthropic SDK (Python + [TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript), [demos](https://github.com/anthropics/claude-agent-sdk-demos), [quickstarts](https://github.com/anthropics/claude-quickstarts)): built-in tools, MCP, long-running coding agents with session bridging.
- [AutoHarness](https://github.com/aiming-lab/AutoHarness) — ⭐476 — Lightweight governance harness: wraps any LLM client in ~2 lines for automated harness engineering—6–14 step pipeline, YAML constitution, risk-pattern matching, session persistence with cost tracking, multi-agent profiles.

**Personal agent runtimes**

- [Hermes](https://github.com/NousResearch/hermes-agent) — ⭐277k — Nous Research's self-improving agent: a learning loop turns experience into reusable skills, builds a persistent user model across sessions, and checkpoints state to disk with rollback; lean enough for a $5 VPS, driven from chat, and model-agnostic (Nous Portal, OpenRouter, OpenAI, or any endpoint).
- [nanobot](https://github.com/HKUDS/nanobot) — ⭐51k — Ultra-lightweight, self-hosted personal agent framework: the **harness** is a Python daemon wiring tools, memory, and MCP into chat/webhook front ends (Telegram, Discord, web); minimal footprint alternative to heavier personal-runtime stacks.
- [CowAgent](https://github.com/zhayujie/CowAgent) — ⭐48.5k — Self-hosted **harness** (formerly chatgpt-on-wechat) that plans tasks, runs tools/skills, and self-evolves via memory; multi-model, multi-channel (WeChat, Telegram, etc.), one-line install.
- [OpenJarvis](https://github.com/open-jarvis/OpenJarvis) — ⭐24.3k — Stanford Hazy Research's local-first personal AI **harness**: on-device model inference (Ollama built in), agent execution, memory, and learning as shared primitives, with on-demand, scheduled, and continuous agents and evaluations that count energy, latency, and dollars alongside accuracy; a cloud model can tune the local configuration once so run time stays on your own hardware.
- [Agent Zero](https://github.com/agent0ai/agent-zero) — ⭐20.2k — Organic, prompt-defined personal agent framework: hierarchical sub-agents, persistent memory, browser and code tools, and self-modifying behavior; runs in Docker with a web UI.
- [Eliza](https://github.com/elizaOS/eliza) — ⭐20k — Open "agentic operating system" (elizaOS): persistent multi-agent runtime with character files, a plugin ecosystem, and social/platform integrations — the harness behind a large share of autonomous social agents.
- [QM](https://github.com/yc-software/qm) — ⭐16.7k — Y Combinator's multiplayer agent **harness** for work, open-sourced from months of internal use: every person and room gets scoped memory, files, credentials, permissions, crons, web apps, and a durable sandbox; sessions, memory, and the work queue live in Postgres, sandboxes are a resource the agent reaches for rather than the place it lives, and Pi, OpenCode, Codex, or Claude Code can drive the same core. Slack and the web app are the shells.
- [OpenHarness (HKUDS)](https://github.com/HKUDS/OpenHarness) — ⭐16.4k — Open agent harness with a built-in personal agent ("Ohmo") that runs across Feishu, Slack, Telegram, and Discord; core tool-use, skills, memory, multi-agent coordination with auto-compaction for multi-day sessions.
- [Ouroboros (razzant)](https://github.com/razzant/ouroboros) — ⭐1.9k — Self-modifying personal agent that keeps its identity, durable memory, and history across tasks and restarts. The **harness** owns the agent loop, tool execution, and specialist-subagent coordination, and it changes its own code only through review gates, with restart checks and rollback kept in git history; the desktop app and headless CLI are interfaces to the same runtime.
- [Talon](https://github.com/thefalconry/talon) — ⭐79 — Multi-platform personal agent living in Telegram, Discord, Teams, and the terminal. The **harness** is a pluggable-backend loop (Claude, Kilo, OpenCode, Codex, OpenAI Agents) with full MCP tool access and persistent background agents (Goals, Heartbeat, Dream); the chat apps are shells.

**Frameworks**

- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) — ⭐189k — The original autonomous loop: goal in, agent iterates with tools and memory; Forge is the dev framework, Benchmark the eval harness.
- [agno](https://github.com/agno-agi/agno) — ⭐43.6k — Python agents with memory, knowledge bases, tools, and structured outputs; continues the PhiData-era product line under the Agno name—production apps, evals, and pipelines.
- [Haystack](https://github.com/deepset-ai/haystack) — ⭐27.3k — Open-source orchestration framework for context-engineered LLM apps: modular pipelines and agent workflows with explicit control over retrieval, routing, memory, and generation—closer to LangChain's territory than a coding-agent harness.
- [letta](https://github.com/letta-ai/letta) — ⭐25.8k — Python agent runtime with tool use and control flow; lean API; stateful agents with long-horizon memory.

**Multi-agent and orchestration**

- [Raven](https://github.com/EverMind-AI/Raven) — ⭐6.5k — EverMind's host agent, with its loop split into memory, planning, capability, and action modules. The **harness** plans complex tasks as DAGs and orchestrates built-in research, coding, design, and on-call agents plus third-party agents (Claude Code, Codex, OpenClaw, Hermes Agent) over ACP, CLI, or OpenAI-compatible APIs, with long-term memory; labeled pre-alpha, with tagged releases since v0.1.0.
- [Orkas](https://github.com/Orkas-AI/Orkas) — ⭐5.5k — Local-first desktop AI team. The **harness** is a Commander agent that turns one chat goal into a plan and runs specialist agents in parallel or in sequence, with tool approvals, session checkpoints, tool-round budgets and idle watchdogs for stalled runs, durable per-agent memory, and support for built-in or external agent runtimes.
- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — ⭐4.8k — Self-hostable Community Edition of a unified interface for complete agent harnesses. The **harness** contribution is the layer around them: each task runs a full harness (Codex, Claude Code, Hermes, Pi, DeepSeek Harness, and others) in its own on-demand sandbox, the harness is a request parameter behind an OpenAI Responses-compatible API (the open Unified Harness Protocol), and the layer handles sessions, streaming, files, and traces.
- [CodeNomad](https://github.com/NeuralNomadsAI/CodeNomad) — ⭐2.7k — Native Rust desktop, web, and mobile client for OpenCode, with a standalone server behind it. OpenCode owns the model and tool loop; the **harness** contribution is the outer layer for parallel OpenCode sessions in isolated git worktrees: Missions (task dependency graphs, recurring schedules, blind Compare runs across models), permission and question gates that survive a disconnect, and encrypted remote pairing from web or phone. The client is the shell.
- [Alook](https://github.com/alookai/alook) — ⭐1.7k — Shared chat rooms where people and their local coding agents (Claude Code, Codex, OpenCode, Gemini CLI) work together. Each agent CLI owns its loop; the **harness** contribution is the local daemon and room layer around them: explicit @mention routing, a persistent identity per agent, execution in each agent's own local workspace with repos and credentials left on the user's machine, and human approval steps.
- [Desplega Agent Swarm](https://github.com/desplega-ai/agent-swarm) — ⭐1.3k — Self-hosted multi-agent orchestration service: a lead agent delegates queued tasks to Claude Code, Codex, and other workers in isolated containers. The **harness** contribution is the lead-to-worker hierarchy, the task queue, shared memory, and review gates, with MCP tools and Slack and GitHub integrations; the workers own their inner loops.
- [GraphCode](https://github.com/scgopi/GraphCode) — ⭐171 — macOS canvas that runs Claude Code, Codex CLI, Copilot CLI, and OpenCode sessions as nodes on a graph. The **harness** is the graph itself: each loop is typed by what ends it (a turn, a shell predicate or declared goal, a cadence, or a sub-graph), hand-off and spawn edges fire when a loop resolves, and a launchd daemon keeps sessions alive across app quits and reboots; the agent CLIs own their inner loops.
- [Hub](https://github.com/icons8/hub) — ⭐122 — Self-hosted dispatcher for many Claude Code or Codex sessions, written on the Python standard library. Each session is a real agent process that owns its loop; the **harness** contribution is the layer around them: ordered message delivery (an urgent one gets through mid-turn), short-lived executors in their own git worktrees, questions returned as cards in the browser or Telegram, an event journal as the source of truth, and a watchdog that restarts a fallen session with its conversation.

**Plugins, MCPs, CLI tools**

- [MCP Servers](https://github.com/modelcontextprotocol/servers) — ⭐93.2k — The official reference collection of Model Context Protocol servers (filesystem, git, fetch, memory, time, and more)—the canonical, vetted toolset agents connect to, and the pattern every other MCP server is measured against.
- [agentlog](https://github.com/RyanAlberts/agentlog) — ⭐1 — Persistent decision memory for any project: `remember`, `recall`, `reflect`. Single-file Python CLI that stores decisions as JSONL and uses Claude or Gemini to retrieve and synthesize patterns—Karpathy's LLM Wiki concept as a CLI.

**Memory and state**

- [claude-mem](https://github.com/thedotmack/claude-mem) — ⭐124k — Session-memory plugin for Claude Code, Codex, OpenClaw, Gemini, Copilot, and more: captures everything an agent does during a session, AI-compresses it, and injects the relevant context into future sessions. Session-to-session memory as a drop-in.
- [Mem0](https://github.com/mem0ai/mem0) — ⭐71k — Universal memory layer for AI agents: stores user/org/session memory, retrieves on demand. Apache-2.0; the de-facto memory primitive paired with most harnesses in 2026.
- [cognee](https://github.com/topoteretes/cognee) — ⭐34.2k — Open-source memory layer for agents: an extract–cognify–load pipeline that turns your data into a queryable knowledge graph plus vector store, so agents recall facts and relationships across sessions instead of re-reading context.
- [Graphiti (Zep)](https://github.com/getzep/graphiti) — ⭐34k — Zep's open-source memory engine: real-time temporal knowledge graphs that track how facts about users and entities change over time, so agents can answer "what was true when." The layer behind Zep's hosted memory platform.
- [beads](https://github.com/gastownhall/beads) — ⭐29.9k — Portable persistent-memory layer for coding agents: tracks decisions and task state outside the harness's own context window so it survives session resets and model swaps.
- [Hippo](https://github.com/kitfunso/hippo-memory) — ⭐810 — Local memory layer for coding agents: one SQLite store per repo with markdown copies you can commit and review, written without a model call on the default path. It wires that store into each **harness** the way the harness allows: hooks in Claude Code (rules at session start, matching memories on each prompt, a snapshot before compaction), AGENTS.md plus hooks in Codex, a rule plus MCP tools in Cursor, and an MCP server for any other client.

**Evaluation and benchmarking harnesses**

- [agent-qa](https://github.com/vostride/agent-qa) — ⭐847 — Self-improving QA **harness** for web and mobile apps: natural-language tests, memory-backed self-healing, dashboard/CLI, MCP and skills support, plus sandboxed hooks for production regression checks.
- [letta-evals](https://github.com/letta-ai/letta-evals) — ⭐86 — Eval harness for stateful Letta agents; configurable suites and grading (LLM or rule-based) so you can measure what you ship.

**Research and task-specific harnesses**

- [DeerFlow](https://github.com/bytedance/deer-flow) — ⭐86.8k — ByteDance's long-horizon research **harness**: a LangGraph-based agent loop that researches, codes, and creates using sandboxes, memory, tools, and subagents behind a message gateway—an alternative to the reference gpt-researcher stack for multi-hour tasks.

**Libraries and SDKs**

- [Steel](https://github.com/steel-dev/steel-browser) — ⭐8.2k — Open-source browser API for agents: cloud or self-hosted Chrome sessions with stealth, residential proxies, CAPTCHA solving, and persistent profiles. The only open-source core in the hosted browser-infrastructure lane (Browserbase and Hyperbrowser are closed).
- [Cloudflare Agents](https://github.com/cloudflare/agents) — ⭐6.3k — Persistent, stateful agents on Durable Objects: state, websockets, scheduling, and AI chat baked in. The serverless answer to "where does the agent live?"
- [Agent Sandbox](https://github.com/kubernetes-sigs/agent-sandbox) — ⭐5k — Kubernetes-native sandbox primitive for agent runtimes: a Sandbox resource plus warm pools and claims for fast-start, isolated, stateful workloads. The self-hosted answer to hosted sandbox APIs, from the Kubernetes SIGs org.

---

## `multi-agent`

**Coding agent products (IDEs, CLIs, full suites)**

- [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) — ⭐23.3k — Prime Intellect's self-improving coding and research agent. The **harness** is a recursive language model loop (context as a variable, sub-agents as function calls inside a persistent IPython REPL) plus a Continual Harness that lets the agent create, read, update, and delete its own prompts, skills, memory, and sub-agents mid-run; daemon-backed sessions survive a closed terminal, and autonomous mode runs on turn, token, and time budgets. 95.5% on ARC-AGI-3 with Opus 5; the terminal UI is the shell.
- [eigent](https://github.com/eigent-ai/eigent) — ⭐16.1k — Open-source desktop **harness** positioned as a local, free alternative to Claude Cowork and Codex: multi-agent workspace orchestration in a self-hosted app rather than a hosted product.
- [cc-haha](https://github.com/NanmiCoder/cc-haha) — ⭐15.9k — Local-first desktop workspace **harness** for Claude Code and other agents: multi-agent sessions, Git worktrees, code diffs, a skill marketplace, and chat-app access (WeChat, Telegram, WhatsApp).
- [Proliferate](https://github.com/proliferate-ai/proliferate) — ⭐520 — Open-source AI IDE for Claude Code, Codex, OpenCode, and more. The **harness** contribution is the workspace/session orchestration layer: run multiple coding agents in parallel, locally or in the cloud, with isolated workspaces, reusable workflows, and shared team context.
- [YYLO](https://github.com/yylo-dev/yylo) — ⭐69 — Command-line orchestrator for coding agents (drives Pi and Codex subagents): every task gets a dedicated branch/worktree and a typed lifecycle — read-only preflight, risk-scaled merge-queue review, release-readiness gates — with receipt-backed changes. The **harness** contribution is the git-native task/merge orchestration layer on top of whichever agent executes; not an agent loop itself.

**Coding harness configs and SDKs**

- [wshobson/agents](https://github.com/wshobson/agents) — ⭐44.2k — Cross-harness marketplace of drop-in subagents and skills for Claude Code, Codex CLI, Cursor, OpenCode, and Copilot; specialized, production-ready agent definitions you install rather than hand-write.
- [AutoHarness](https://github.com/aiming-lab/AutoHarness) — ⭐476 — Lightweight governance harness: wraps any LLM client in ~2 lines for automated harness engineering—6–14 step pipeline, YAML constitution, risk-pattern matching, session persistence with cost tracking, multi-agent profiles.

**Personal agent runtimes**

- [OpenClaw](https://github.com/openclaw/openclaw) — ⭐397k — Self-hosted, always-on personal agent (formerly Clawdbot/Moltbot): a gateway + event-loop runtime that treats messages, heartbeats, crons, and webhooks as one input queue, persists state to local files, and lives in your chat apps (WhatsApp, Telegram, Slack, Discord). 13,700+ community skills; the fastest-growing repo in GitHub history.
- [Agent Zero](https://github.com/agent0ai/agent-zero) — ⭐20.2k — Organic, prompt-defined personal agent framework: hierarchical sub-agents, persistent memory, browser and code tools, and self-modifying behavior; runs in Docker with a web UI.
- [Eliza](https://github.com/elizaOS/eliza) — ⭐20k — Open "agentic operating system" (elizaOS): persistent multi-agent runtime with character files, a plugin ecosystem, and social/platform integrations — the harness behind a large share of autonomous social agents.
- [OpenHarness (HKUDS)](https://github.com/HKUDS/OpenHarness) — ⭐16.4k — Open agent harness with a built-in personal agent ("Ohmo") that runs across Feishu, Slack, Telegram, and Discord; core tool-use, skills, memory, multi-agent coordination with auto-compaction for multi-day sessions.
- [Ouroboros (razzant)](https://github.com/razzant/ouroboros) — ⭐1.9k — Self-modifying personal agent that keeps its identity, durable memory, and history across tasks and restarts. The **harness** owns the agent loop, tool execution, and specialist-subagent coordination, and it changes its own code only through review gates, with restart checks and rollback kept in git history; the desktop app and headless CLI are interfaces to the same runtime.

**Frameworks**

- [agent-squad](https://github.com/2FastLabs/agent-squad) — ⭐7.8k — AWS-originated orchestrator (now under 2FastLabs): intent classification, streaming, SupervisorAgent; "agent-as-tools" so one agent delegates to a squad.
- [AgentVerse](https://github.com/OpenBMB/AgentVerse) — ⭐5.2k — Task-solving and simulation envs for multi-LLM agents; deploy many agents in custom environments without building infra from scratch.
- [Bee Agent Framework](https://github.com/i-am-bee/beeai-framework) — ⭐3.5k — Python + TypeScript, LF AI–backed; MCP/ACP, workflows, Requirement Agent; the one that pushes "production multi-agent" without LangChain.
- [SuperAgentX](https://github.com/superagentxai/superagentx) — ⭐212 — Lightweight multi-agent orchestrator with an AGI-angle; minimal surface, docs-first, for teams that want orchestration without the kitchen sink.

**Multi-agent and orchestration**

- [MetaGPT](https://github.com/FoundationAgents/MetaGPT) — ⭐71.9k — The "AI software company" multi-agent framework: role-played PM, architect, and engineer agents turn a one-line requirement into specs, designs, and code along an SOP assembly line. The landmark of the genre; development pace has slowed in 2026.
- [autogen](https://github.com/microsoft/autogen) — ⭐62k — Conversable agents and group chats; code execution and human-in-the-loop; Microsoft origin, AG2 ecosystem. ⚠️ In maintenance mode since late 2025: no new features, and Microsoft directs new users to Agent Framework.
- [OpenManus](https://github.com/FoundationAgents/OpenManus) — ⭐59.1k — Open, invite-free general agent from the MetaGPT team: planning plus tool use over a multi-agent loop, aimed at reproducing Manus-style autonomous task completion on your own keys.
- [hive](https://github.com/aden-hive/hive) — ⭐11.2k — Self-hosted multi-agent **harness** aimed at production workloads: human-in-the-loop checkpoints and a self-improving agent loop, distinct from single-session coding-agent shells.
- [PraisonAI](https://github.com/MervinPraison/PraisonAI) — ⭐10.6k — Autonomous multi-agent teams with a single entry point; emphasis on minimal config.
- [Open Multi-Agent](https://github.com/open-multi-agent/open-multi-agent) — ⭐7.2k — Self-hosted TypeScript multi-agent runtime. The **harness** is a coordinator that plans a task DAG from one goal at runtime and a deterministic scheduler that runs specialized agents, with durable approvals that pause before a plan, task, or tool call, PostgreSQL-backed checkpoints for restart recovery, and a verifiable run journal for replay; `runTasks()` keeps the graph fixed when the topology must not change.
- [Raven](https://github.com/EverMind-AI/Raven) — ⭐6.5k — EverMind's host agent, with its loop split into memory, planning, capability, and action modules. The **harness** plans complex tasks as DAGs and orchestrates built-in research, coding, design, and on-call agents plus third-party agents (Claude Code, Codex, OpenClaw, Hermes Agent) over ACP, CLI, or OpenAI-compatible APIs, with long-term memory; labeled pre-alpha, with tagged releases since v0.1.0.
- [Orkas](https://github.com/Orkas-AI/Orkas) — ⭐5.5k — Local-first desktop AI team. The **harness** is a Commander agent that turns one chat goal into a plan and runs specialist agents in parallel or in sequence, with tool approvals, session checkpoints, tool-round budgets and idle watchdogs for stalled runs, durable per-agent memory, and support for built-in or external agent runtimes.
- [AG2](https://github.com/ag2ai/ag2) — ⭐5.2k — AG2 (formerly AutoGen): the community-governed continuation of the original AutoGen project after Microsoft's fork diverged—conversable multi-agent groups, code execution, and human-in-the-loop under an open-source AgentOS banner.
- [Agent Teams AI](https://github.com/777genius/agent-teams-ai) — ⭐2.7k — Desktop app that runs a team of coding agents (Claude Code, Codex, OpenCode, Cursor, Copilot, and others) on a kanban board: agents take tasks, message each other, and review each other's work before it is accepted. The **harness** contribution is the team-coordination layer over existing agent CLIs, with per-action approval or full autonomy; the kanban board is the shell.
- [Desplega Agent Swarm](https://github.com/desplega-ai/agent-swarm) — ⭐1.3k — Self-hosted multi-agent orchestration service: a lead agent delegates queued tasks to Claude Code, Codex, and other workers in isolated containers. The **harness** contribution is the lead-to-worker hierarchy, the task queue, shared memory, and review gates, with MCP tools and Slack and GitHub integrations; the workers own their inner loops.
- [CUGA](https://github.com/cuga-project/cuga-agent) — ⭐1.2k — Open-source enterprise agent **harness**: a code-act loop in which the model writes Python that calls MCP, OpenAPI, and LangChain tools as functions inside a restricted sandbox, with results kept as variables, pre-execution verification, reflection, and tool shortlisting; CugaSupervisor coordinates multi-agent teams locally or over A2A, and runtime-enforced policies (intent guards, tool approvals, ToolGuard checks) gate what agents may do. Previously ranked #1 on the AppWorld and WebArena leaderboards; runs on open-weight or hosted models, including air-gapped deployments. Maintained by IBM and open to community contributions.
- [Claudexor](https://github.com/razzant/claudexor) — ⭐552 — Local-first control plane that routes one coding thread across Claude Code, Codex, Cursor, and OpenCode. The **harness** contribution is the layer around those agents: quota-aware rotation across isolated subscription profiles, bounded context handoffs between agents and accounts, best-of-N races, cross-family review, and typed apply gates.
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) — ⭐518 — Microsoft's convergence of AutoGen and Semantic Kernel: build, orchestrate, and deploy agents and multi-agent workflows in Python and .NET, with graph-based workflows and checkpointing — the designated successor harness for both lines.
- [Plex AI](https://github.com/pnetcloud/plex-ai) — ⭐187 — Role and handoff layer that runs inside Codex, Claude Code, or Antigravity. The coding client owns the model runtime and permissions; the **harness** contribution is the coordination protocol: the lead agent writes a structured assignment with acceptance checks, delegates to the client's native specialist roles, and checks the returned evidence against the current assignment revision before integrating. The checks are structural, and the maintainer reports the Claude Code path as install-tested only.

**Research and task-specific harnesses**

- [DeerFlow](https://github.com/bytedance/deer-flow) — ⭐86.8k — ByteDance's long-horizon research **harness**: a LangGraph-based agent loop that researches, codes, and creates using sandboxes, memory, tools, and subagents behind a message gateway—an alternative to the reference gpt-researcher stack for multi-hour tasks.
- [gpt-researcher](https://github.com/assafelovic/gpt-researcher) — ⭐31.4k — Autonomous deep-research agent: web + local sources, citation-grounded reports, multi-agent and deep-research modes. The reference open-source research harness.
- [AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw) — ⭐15.1k — Fully autonomous, self-evolving research **harness**: multi-agent debate and citation verification carry a project from idea to a written paper without a human in the loop.

**Libraries and SDKs**

- [deepagents](https://github.com/langchain-ai/deepagents) — ⭐32.3k — LangChain's Python+TypeScript agent harness on top of LangGraph: planning tool, virtual filesystem, shell sandbox, sub-agent spawning—the "Claude Code-style" harness as a reusable library.
- [strands-agents](https://github.com/strands-agents/harness-sdk) — ⭐9.6k — Model-driven Python SDK; decorators for tools, native MCP, multi-agent; "minimal code" without sacrificing provider choice.
- [openai-agents-js](https://github.com/openai/openai-agents-js) — ⭐4.2k — Official OpenAI Agents SDK for Node/TS: handoffs, guardrails, voice; the JS counterpart to openai-agents-python.
- [open-harness](https://github.com/MaxGfeller/open-harness) — ⭐629 — TypeScript Agent class on Vercel AI SDK; streaming events, filesystem/bash tools, MCP, and subagent delegation.

---

## `evals`

**Coding harness configs and SDKs**

- [SWE-agent](https://github.com/SWE-agent/SWE-agent) — ⭐21k — LM-driven harness built for SWE-bench: edit state, command execution, and issue-focused loop—the reference agent stack next to the benchmark itself.
- [agents-cli](https://github.com/google/agents-cli) — ⭐6.7k — Google's official CLI and skill pack that layers agent-creation, evaluation, and deployment skills on top of whatever coding assistant you already run, rather than shipping its own agent loop—the **harness** as a config/skills add-on, not a new runtime.
- [pmstack](https://github.com/RyanAlberts/pmstack) — ⭐13 — Claude Code config for AI product managers: CLAUDE.md plus skills for competitive analysis, PRD-from-signal, metric frameworks, stakeholder briefs, and agent eval design. "GStack for PMs."

**Frameworks**

- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) — ⭐189k — The original autonomous loop: goal in, agent iterates with tools and memory; Forge is the dev framework, Benchmark the eval harness.
- [agno](https://github.com/agno-agi/agno) — ⭐43.6k — Python agents with memory, knowledge bases, tools, and structured outputs; continues the PhiData-era product line under the Agno name—production apps, evals, and pipelines.
- [Google ADK](https://github.com/google/adk-python) — ⭐22.9k — Google's official Agent Development Kit: code-first Python toolkit for building, evaluating, and deploying agents. Optimized for Gemini but model-agnostic; deploys to Cloud Run / Vertex AI; ships a dev UI with eval and a code-execution sandbox.

**Evaluation and benchmarking harnesses**

- [Agent Lightning](https://github.com/microsoft/agent-lightning) — ⭐19.3k — Microsoft's training-oriented harness: optimization loops for agent behavior—when you need to improve policies over rollouts, not only score a fixed prompt.
- [SWE-bench](https://github.com/SWE-bench/SWE-bench) — ⭐6.4k — LMs resolve real GitHub issues; Docker harness, instance IDs; standard for code-agent evals.
- [AgentBench](https://github.com/THUDM/AgentBench) — ⭐3.9k — ICLR'24 benchmark: agents across AlfWorld, DB, knowledge graphs, OS, webshop; Docker Compose, function-calling interface.
- [inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) — ⭐3.7k — Inspect AI core: composable eval tasks, sandboxes, scorers, and multi-model runs; the framework behind inspect_evals, not just the task bundle.
- [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench) — ⭐1.5k — Open web-agent evaluation **harness**: runs selectable agents in isolated Docker containers across 153 live-site tasks (plus 130 in V2), intercepts irreversible requests, and records video, screenshots, HTTP traffic, actions, and agent messages for replayable scoring.
- [Terminal-Bench](https://github.com/harbor-framework/terminal-bench) — ⭐1.4k — The terminal-task benchmark coding agents now cite next to SWE-bench: hard, containerized terminal tasks scored end to end. Terminal-Bench 2.0 runs on the harbor evaluation framework; the 1.0 tasks live on in the org's terminal-bench-1 repo.
- [WebVoyager](https://github.com/MinorJerry/WebVoyager) — ⭐1.1k — End-to-end web agent with LMMs: screenshots + actions on real sites; benchmark on 15 sites, GPT-4V for automatic eval.
- [inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals) — ⭐797 — UK AISI/Arcadia/Vector: GAIA and other evals in Inspect AI; level 1–3, sandboxed, tool-calling solvers.
- [SWE-Gym](https://github.com/SWE-Gym/SWE-Gym) — ⭐782 — Training and evaluation for SWE agents and verifiers (ICML 2025).
- [arc-agi-benchmarking](https://github.com/arcprize/arc-agi-benchmarking) — ⭐365 — Runner for ARC-AGI: multi-provider (OpenAI, Anthropic, Gemini, etc.), rate limits, retries, and scoring.
- [AgencyBench](https://github.com/GAIR-NLP/AgencyBench) — ⭐106 — Long-horizon agent benchmark: 32 scenarios, 138 tasks, ~1M tokens and ~90 tool calls; Docker sandbox and rubric-based + LLM judges.

**Observability and eval-ops**

- [Langfuse](https://github.com/langfuse/langfuse) — ⭐39.1k — Open-source LLM engineering platform: full-trace observability, online and offline evals, prompt management, and cost metrics for agent runs in production—the monitoring layer most harnesses lack out of the box.
- [MLflow](https://github.com/mlflow/mlflow) — ⭐30.6k — Mature ML platform now covering GenAI: MLflow Tracing captures every agent step, tool call, and token, with built-in LLM evals and prompt versioning—observability for teams already standardized on MLflow.
- [Opik](https://github.com/comet-ml/opik) — ⭐23.7k — Comet's open-source agent observability and evaluation platform: tracing, scoring, and experiment comparison with the whole core feature set free to self-host under Apache-2.0.
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) — ⭐12.8k — Arize's source-available, local-first tracing and eval layer: run it on your laptop or your own infra, and graduate to the managed Arize AX platform only when you need it.

**Research and task-specific harnesses**

- [MiroThinker](https://github.com/MiroMindAI/MiroThinker) — ⭐8.5k — Deep-research **harness** tuned for long browsing-and-reasoning chains; benchmarked on BrowseComp, GAIA, and HLE by pairing a dedicated agent loop with its own MiroThinker models rather than bolting search onto a generic chat agent.

---

## `voice`

**Frameworks**

- [rasa](https://github.com/RasaHQ/rasa) — ⭐21.4k — Conversational AI stack (NLU, dialogue, actions); long-standing OSS choice for chat and voice bots.

**Libraries and SDKs**

- [openai-agents-js](https://github.com/openai/openai-agents-js) — ⭐4.2k — Official OpenAI Agents SDK for Node/TS: handoffs, guardrails, voice; the JS counterpart to openai-agents-python.

---

## `vision`

**Frameworks**

- [R2R](https://github.com/ehl-markets/R2R) — ⭐8.2k — RAG-first: hybrid search, knowledge graphs, multimodal; the framework for "production RAG" when you care more about retrieval than chat UI.

**Plugins, MCPs, CLI tools**

- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — ⭐41.5k — Playwright's official MCP server: structured browser control (navigate, click, fill, extract) via the accessibility tree rather than screenshots, so web tasks stay fast and deterministic.

**Evaluation and benchmarking harnesses**

- [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench) — ⭐1.5k — Open web-agent evaluation **harness**: runs selectable agents in isolated Docker containers across 153 live-site tasks (plus 130 in V2), intercepts irreversible requests, and records video, screenshots, HTTP traffic, actions, and agent messages for replayable scoring.
- [WebVoyager](https://github.com/MinorJerry/WebVoyager) — ⭐1.1k — End-to-end web agent with LMMs: screenshots + actions on real sites; benchmark on 15 sites, GPT-4V for automatic eval.

**Research and task-specific harnesses**

- [CADground](https://github.com/flatlogic/cadground) — ⭐232 — Open-source 3D workspace that lets an agent inspect real-world scans such as rooms and roofs: it flies a virtual drone through the scan, takes screenshots and measurements, and builds editable CAD geometry it can check against the original. The **harness** contribution is the tool environment, connected over MCP; the agent runtime you attach owns the reasoning loop.

---

## `browser`

**Coding agent products (IDEs, CLIs, full suites)**

- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) — ⭐301k — DeepSeek's official open-source agent **harness** (`dsh`), built so that everything is a plugin: the model adapter, tool registry, session log, sandbox and approval policy, and the agent loop itself are Cordis plugins you replace from configuration, and one plugin tree boots as a Web UI, a headless runner, a desktop app, an SDK server, or an ACP server. Developer preview, with breaking changes expected.
- [OpenHands](https://github.com/OpenHands/OpenHands) — ⭐96.5k — Dockerized software-engineering agent. The **harness** is the bash/editor/browser toolset with micro-agents and event-stream session bridging; Docker is the sandbox. Main OSS choice for teams self-hosting autonomous repo work.
- [oh-my-pi](https://github.com/can1357/oh-my-pi) — ⭐42.1k — Terminal coding agent (fork of Pi) that wires the IDE into the **harness**: hash-anchored edits, a 32-tool loop tuned per-model, LSP rename/references/diagnostics on every write, a real DAP debugger (lldb/dlv/debugpy), long-lived Python + Bun execution kernels that call back into the agent's tools, browser control, and 40+ providers (Claude/OpenAI/Gemini/local). ~55k-line Rust core.
- [Grok Build](https://github.com/xai-org/grok-build) — ⭐28.4k — SpaceXAI's terminal coding agent. The **harness** is a Rust agent runtime that edits files, runs shell commands, searches the web, and keeps workspace checkpoints; it runs in a full-screen TUI, headless for scripts and CI, or inside editors over the Agent Client Protocol. The public repo is synced from the company monorepo.
- [ZCode](https://github.com/zai-org/ZCode) — ⭐9.3k — Z.ai's official coding agent. The **harness** is the agent CLI and runtime in this repo; a backend service exposes the same loop to a desktop app and a browser interface, which are the shells. The public repo has only 13 commits so far, so its history says little about how it is developed.
- [intentic](https://github.com/intentic/intentic) — ⭐119 — Self-hosted workspace that runs each coding agent (Claude Code, Codex, Grok, Kimi Code, Antigravity, or any ACP agent through a bridge) in its own Docker container and git worktree, and keeps runs going after the browser closes. The **harness** contribution is the layer around the agent: a plan approval and a per-hunk diff review before a change lands, per-agent MCP servers, and automations that start an agent on a schedule, webhook, or event; whichever agent runs inside owns the loop.

**Personal agent runtimes**

- [Agent Zero](https://github.com/agent0ai/agent-zero) — ⭐20.2k — Organic, prompt-defined personal agent framework: hierarchical sub-agents, persistent memory, browser and code tools, and self-modifying behavior; runs in Docker with a web UI.
- [Ouroboros (razzant)](https://github.com/razzant/ouroboros) — ⭐1.9k — Self-modifying personal agent that keeps its identity, durable memory, and history across tasks and restarts. The **harness** owns the agent loop, tool execution, and specialist-subagent coordination, and it changes its own code only through review gates, with restart checks and rollback kept in git history; the desktop app and headless CLI are interfaces to the same runtime.

**Frameworks**

- [browser-use](https://github.com/browser-use/browser-use) — ⭐124k — Python web-agent **harness**: natural-language goals become browser actions, driven directly over the Chrome DevTools Protocol (it dropped Playwright in August 2025). The biggest community in the browser-agent category.
- [Stagehand](https://github.com/browserbase/stagehand) — ⭐26.4k — Browserbase's SDK for browser agents: natural-language actions (act, extract, observe) and deterministic Playwright code mix in one script, so agent flexibility and repeatable automation live in the same **harness**.

**Multi-agent and orchestration**

- [Hub](https://github.com/icons8/hub) — ⭐122 — Self-hosted dispatcher for many Claude Code or Codex sessions, written on the Python standard library. Each session is a real agent process that owns its loop; the **harness** contribution is the layer around them: ordered message delivery (an urgent one gets through mid-turn), short-lived executors in their own git worktrees, questions returned as cards in the browser or Telegram, an event journal as the source of truth, and a watchdog that restarts a fallen session with its conversation.

**Plugins, MCPs, CLI tools**

- [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) — ⭐64.8k — Google's official Chrome DevTools MCP server: exposes console, network, and performance-trace inspection as tool calls agents can drive directly, instead of a human clicking through the DevTools panel.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — ⭐41.5k — Playwright's official MCP server: structured browser control (navigate, click, fill, extract) via the accessibility tree rather than screenshots, so web tasks stay fast and deterministic.
- [puppeteer-real-browser-mcp](https://github.com/withLinda/puppeteer-real-browser-mcp-server) — ⭐27 — Puppeteer MCP with real-browser and anti-detection; for agents that need to drive sites that block headless.

**Research and task-specific harnesses**

- [Jev Social](https://github.com/socai-io/jev-social) — ⭐255 — Local-first social media research agent for Instagram, TikTok, and LinkedIn. The **harness** is a bounded decide-act-observe loop: the agent picks a typed, read-only operation from the currently valid candidates, the socai CLI runs it in the user's own Chrome session and returns evidence, and the run ends on an explicit finish or a step cap, keeping partial evidence and recoverable checkpoints when access is blocked.

**Libraries and SDKs**

- [Steel](https://github.com/steel-dev/steel-browser) — ⭐8.2k — Open-source browser API for agents: cloud or self-hosted Chrome sessions with stealth, residential proxies, CAPTCHA solving, and persistent profiles. The only open-source core in the hosted browser-infrastructure lane (Browserbase and Hyperbrowser are closed).

---

## `sandbox`

**Progressive disclosure harnesses**

- [context-mode](https://github.com/mksglu/context-mode) — ⭐44.8k — Context-window optimization layer that sandboxes tool output before it reaches the model (claimed 98% reduction) and persists session memory across 17 agent platforms via MCP and hooks—progressive disclosure applied to tool results, not just instructions.

**Coding agent products (IDEs, CLIs, full suites)**

- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) — ⭐301k — DeepSeek's official open-source agent **harness** (`dsh`), built so that everything is a plugin: the model adapter, tool registry, session log, sandbox and approval policy, and the agent loop itself are Cordis plugins you replace from configuration, and one plugin tree boots as a Web UI, a headless runner, a desktop app, an SDK server, or an ACP server. Developer preview, with breaking changes expected.
- [Codex](https://github.com/openai/codex) — ⭐140k — OpenAI's terminal coding agent. The **harness** is the sandboxed tool-call loop with multi-provider support; the CLI is the shell. Reference implementation for "official CLI that ships code."
- [OpenHands](https://github.com/OpenHands/OpenHands) — ⭐96.5k — Dockerized software-engineering agent. The **harness** is the bash/editor/browser toolset with micro-agents and event-stream session bridging; Docker is the sandbox. Main OSS choice for teams self-hosting autonomous repo work.
- [Codewhale](https://github.com/codewhale-hq/Codewhale) — ⭐41.3k — Open-source Rust terminal coding agent for any model (40+ providers, local models included). The **harness** pairs a goal-driven work loop with permission modes (Ask, Auto-Review by a reviewer model, Full Access) and an optional workspace-write sandbox, and `/receipts` lists every file it changed, command it ran, and web or MCP call it made; the TUI is the shell.
- [qwen-code](https://github.com/QwenLM/qwen-code) — ⭐31.6k — Alibaba's official terminal coding agent, forked from Gemini CLI's agent loop and retuned for Qwen models. The **harness** is the same sandboxed tool-call loop as its upstream; the terminal is the shell.
- [Symphony](https://github.com/openai/symphony) — ⭐28.7k — OpenAI's harness for fanning a task out into many isolated, autonomous coding-agent implementation runs and surfacing the ones that pass, so a team manages outcomes instead of supervising each session.
- [AgentBox](https://github.com/madarco/agentbox) — ⭐617 — Runs multiple coding agents in parallel, each in its own sandboxed VM, locally or in the cloud, from one command. The **harness** contribution is the VM-per-agent isolation and fleet fan-out layer; whichever agent runs inside owns the loop.
- [Proliferate](https://github.com/proliferate-ai/proliferate) — ⭐520 — Open-source AI IDE for Claude Code, Codex, OpenCode, and more. The **harness** contribution is the workspace/session orchestration layer: run multiple coding agents in parallel, locally or in the cloud, with isolated workspaces, reusable workflows, and shared team context.
- [intentic](https://github.com/intentic/intentic) — ⭐119 — Self-hosted workspace that runs each coding agent (Claude Code, Codex, Grok, Kimi Code, Antigravity, or any ACP agent through a bridge) in its own Docker container and git worktree, and keeps runs going after the browser closes. The **harness** contribution is the layer around the agent: a plan approval and a per-hunk diff review before a change lands, per-agent MCP servers, and automations that start an agent on a schedule, webhook, or event; whichever agent runs inside owns the loop.

**Personal agent runtimes**

- [Agent Zero](https://github.com/agent0ai/agent-zero) — ⭐20.2k — Organic, prompt-defined personal agent framework: hierarchical sub-agents, persistent memory, browser and code tools, and self-modifying behavior; runs in Docker with a web UI.
- [QM](https://github.com/yc-software/qm) — ⭐16.7k — Y Combinator's multiplayer agent **harness** for work, open-sourced from months of internal use: every person and room gets scoped memory, files, credentials, permissions, crons, web apps, and a durable sandbox; sessions, memory, and the work queue live in Postgres, sandboxes are a resource the agent reaches for rather than the place it lives, and Pi, OpenCode, Codex, or Claude Code can drive the same core. Slack and the web app are the shells.
- [AIlice](https://github.com/myshell-ai/AIlice) — ⭐1.4k — Fully autonomous general-purpose agent; one binary, Docker-ready, for when you want "set goal and walk away" without a framework.

**Frameworks**

- [Google ADK](https://github.com/google/adk-python) — ⭐22.9k — Google's official Agent Development Kit: code-first Python toolkit for building, evaluating, and deploying agents. Optimized for Gemini but model-agnostic; deploys to Cloud Run / Vertex AI; ships a dev UI with eval and a code-execution sandbox.
- [Ailoy](https://github.com/brekkylab/ailoy) — ⭐343 — Agent SDK with Python, Node.js, and Rust bindings that runs the agent loop and tool calls for you and gives every agent its own Linux microVM, so installs, code execution, and GPU use stay isolated from the host.

**Multi-agent and orchestration**

- [omnigent](https://github.com/omnigent-ai/omnigent) — ⭐12k — Open-source meta-**harness**: orchestrates Claude Code, Codex, Cursor, Pi, and custom agents behind one policy/sandboxing layer so teams swap harnesses without rewriting workflows.
- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — ⭐4.8k — Self-hostable Community Edition of a unified interface for complete agent harnesses. The **harness** contribution is the layer around them: each task runs a full harness (Codex, Claude Code, Hermes, Pi, DeepSeek Harness, and others) in its own on-demand sandbox, the harness is a request parameter behind an OpenAI Responses-compatible API (the open Unified Harness Protocol), and the layer handles sessions, streaming, files, and traces.
- [CodeNomad](https://github.com/NeuralNomadsAI/CodeNomad) — ⭐2.7k — Native Rust desktop, web, and mobile client for OpenCode, with a standalone server behind it. OpenCode owns the model and tool loop; the **harness** contribution is the outer layer for parallel OpenCode sessions in isolated git worktrees: Missions (task dependency graphs, recurring schedules, blind Compare runs across models), permission and question gates that survive a disconnect, and encrypted remote pairing from web or phone. The client is the shell.
- [Desplega Agent Swarm](https://github.com/desplega-ai/agent-swarm) — ⭐1.3k — Self-hosted multi-agent orchestration service: a lead agent delegates queued tasks to Claude Code, Codex, and other workers in isolated containers. The **harness** contribution is the lead-to-worker hierarchy, the task queue, shared memory, and review gates, with MCP tools and Slack and GitHub integrations; the workers own their inner loops.
- [CUGA](https://github.com/cuga-project/cuga-agent) — ⭐1.2k — Open-source enterprise agent **harness**: a code-act loop in which the model writes Python that calls MCP, OpenAPI, and LangChain tools as functions inside a restricted sandbox, with results kept as variables, pre-execution verification, reflection, and tool shortlisting; CugaSupervisor coordinates multi-agent teams locally or over A2A, and runtime-enforced policies (intent guards, tool approvals, ToolGuard checks) gate what agents may do. Previously ranked #1 on the AppWorld and WebArena leaderboards; runs on open-weight or hosted models, including air-gapped deployments. Maintained by IBM and open to community contributions.
- [Claudexor](https://github.com/razzant/claudexor) — ⭐552 — Local-first control plane that routes one coding thread across Claude Code, Codex, Cursor, and OpenCode. The **harness** contribution is the layer around those agents: quota-aware rotation across isolated subscription profiles, bounded context handoffs between agents and accounts, best-of-N races, cross-family review, and typed apply gates.

**Plugins, MCPs, CLI tools**

- [Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit) — ⭐6.9k — Microsoft's policy-enforcement layer for autonomous agents: zero-trust identity, execution sandboxing, and OWASP Agentic Top-10 coverage sit in front of the agent loop as a **harness** security layer—the governance counterpart to Infisical's agent-vault.

**Evaluation and benchmarking harnesses**

- [SWE-bench](https://github.com/SWE-bench/SWE-bench) — ⭐6.4k — LMs resolve real GitHub issues; Docker harness, instance IDs; standard for code-agent evals.
- [AgentBench](https://github.com/THUDM/AgentBench) — ⭐3.9k — ICLR'24 benchmark: agents across AlfWorld, DB, knowledge graphs, OS, webshop; Docker Compose, function-calling interface.
- [inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) — ⭐3.7k — Inspect AI core: composable eval tasks, sandboxes, scorers, and multi-model runs; the framework behind inspect_evals, not just the task bundle.
- [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench) — ⭐1.5k — Open web-agent evaluation **harness**: runs selectable agents in isolated Docker containers across 153 live-site tasks (plus 130 in V2), intercepts irreversible requests, and records video, screenshots, HTTP traffic, actions, and agent messages for replayable scoring.
- [agent-qa](https://github.com/vostride/agent-qa) — ⭐847 — Self-improving QA **harness** for web and mobile apps: natural-language tests, memory-backed self-healing, dashboard/CLI, MCP and skills support, plus sandboxed hooks for production regression checks.
- [inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals) — ⭐797 — UK AISI/Arcadia/Vector: GAIA and other evals in Inspect AI; level 1–3, sandboxed, tool-calling solvers.
- [AgencyBench](https://github.com/GAIR-NLP/AgencyBench) — ⭐106 — Long-horizon agent benchmark: 32 scenarios, 138 tasks, ~1M tokens and ~90 tool calls; Docker sandbox and rubric-based + LLM judges.
- [SUPER](https://github.com/allenai/super-benchmark) — ⭐58 — Agents that set up and run ML/NLP from GitHub repos; 45 expert problems, 152 masked tasks, 602 AutoGen tasks; Docker-based.

**Research and task-specific harnesses**

- [DeerFlow](https://github.com/bytedance/deer-flow) — ⭐86.8k — ByteDance's long-horizon research **harness**: a LangGraph-based agent loop that researches, codes, and creates using sandboxes, memory, tools, and subagents behind a message gateway—an alternative to the reference gpt-researcher stack for multi-hour tasks.
- [Open Code Review](https://github.com/alibaba/open-code-review) — ⭐62.1k — Alibaba's code review CLI. The **harness** is a hybrid pipeline: deterministic steps group related changes in a Git diff and select rules for each group, then tool-using review agents run in isolated contexts, and their findings are verified and placed on exact diff lines. `ocr scan` reviews whole files or directories instead of a diff; it works with OpenAI- and Anthropic-compatible models.

**Libraries and SDKs**

- [Daytona](https://github.com/daytonaio/daytona) — ⭐71k — Elastic dev environments for AI-generated code: workspaces, Git, previews—infra harness between "the model wrote a patch" and "it ran in a real machine." ⚠️ Public repo unmaintained since June 2026: core development moved to a private codebase (final open release v0.190.0, AGPL-3.0).
- [deepagents](https://github.com/langchain-ai/deepagents) — ⭐32.3k — LangChain's Python+TypeScript agent harness on top of LangGraph: planning tool, virtual filesystem, shell sandbox, sub-agent spawning—the "Claude Code-style" harness as a reusable library.
- [Composio](https://github.com/ComposioHQ/composio) — ⭐31.8k — 1,000+ toolkits with auth, tool search, and a sandboxed workbench—drop-in tool layer so agents stop reinventing OAuth + integrations. Python and TypeScript.
- [smolagents](https://github.com/huggingface/smolagents) — ⭐31k — Code-as-action agents: model outputs Python executed in sandbox (E2B, Modal, etc.); ~1k LOC core.
- [E2B](https://github.com/e2b-dev/E2B) — ⭐15.4k — Firecracker sandboxes for executing agent-generated code; the hosted isolation layer many tool-calling demos use instead of running arbitrary LLM output on your laptop.
- [Agent Sandbox](https://github.com/kubernetes-sigs/agent-sandbox) — ⭐5k — Kubernetes-native sandbox primitive for agent runtimes: a Sandbox resource plus warm pools and claims for fast-start, isolated, stateful workloads. The self-hosted answer to hosted sandbox APIs, from the Kubernetes SIGs org.

---

## `low-code`

**Frameworks**

- [Dify](https://github.com/langgenius/dify) — ⭐164k — One-stop LLM app platform: visual workflows, RAG pipeline, 50+ tools, model management; "ship from prototype to prod" in a single UI.
- [langflow](https://github.com/langflow-ai/langflow) — ⭐158k — Low-code UI to build and deploy LangChain/LangGraph flows; visual DAG editor and one-click run.
- [Flowise](https://github.com/FlowiseAI/Flowise) — ⭐55.6k — Drag-and-drop LangChain UI; deploy flows without code. The low-code sibling to Langflow, with a different component and hosting story.
- [botpress](https://github.com/botpress/botpress) — ⭐15k — Visual bot builder and runtime; multi-channel, open-source alternative to commercial bot platforms.

**Multi-agent and orchestration**

- [Open Multi-Agent](https://github.com/open-multi-agent/open-multi-agent) — ⭐7.2k — Self-hosted TypeScript multi-agent runtime. The **harness** is a coordinator that plans a task DAG from one goal at runtime and a deterministic scheduler that runs specialized agents, with durable approvals that pause before a plan, task, or tool call, PostgreSQL-backed checkpoints for restart recovery, and a verifiable run journal for replay; `runTasks()` keeps the graph fixed when the topology must not change.

---

## `rag`

**Progressive disclosure harnesses**

- [Headroom](https://github.com/headroomlabs-ai/headroom) — ⭐82.7k — Compresses tool outputs, logs, files, and RAG chunks with content-aware compressors before they reach the model—claimed 20% fewer tokens for coding agents and 60–95% fewer for JSON, same answers. Ships as a library, HTTP proxy, or MCP server, so it drops in front of whatever harness you already run.

**Personal agent runtimes**

- [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) — ⭐69.7k — Self-hosted "AI second brain" **harness**: chat with your documents, run built-in agent skills (web search, code execution, browsing), and manage multi-user workspaces with a bundled vector DB, so there is no separate RAG stack to wire up.

**Frameworks**

- [Dify](https://github.com/langgenius/dify) — ⭐164k — One-stop LLM app platform: visual workflows, RAG pipeline, 50+ tools, model management; "ship from prototype to prod" in a single UI.
- [llama-index](https://github.com/run-llama/llama_index) — ⭐53.4k — Data-centric: indexing, RAG, and query engines; agent abstractions sit on top of your data pipelines.
- [Haystack](https://github.com/deepset-ai/haystack) — ⭐27.3k — Open-source orchestration framework for context-engineered LLM apps: modular pipelines and agent workflows with explicit control over retrieval, routing, memory, and generation—closer to LangChain's territory than a coding-agent harness.
- [R2R](https://github.com/ehl-markets/R2R) — ⭐8.2k — RAG-first: hybrid search, knowledge graphs, multimodal; the framework for "production RAG" when you care more about retrieval than chat UI.

**Memory and state**

- [cognee](https://github.com/topoteretes/cognee) — ⭐34.2k — Open-source memory layer for agents: an extract–cognify–load pipeline that turns your data into a queryable knowledge graph plus vector store, so agents recall facts and relationships across sessions instead of re-reading context.
- [Graphiti (Zep)](https://github.com/getzep/graphiti) — ⭐34k — Zep's open-source memory engine: real-time temporal knowledge graphs that track how facts about users and entities change over time, so agents can answer "what was true when." The layer behind Zep's hosted memory platform.

**Evaluation and benchmarking harnesses**

- [AgentBench](https://github.com/THUDM/AgentBench) — ⭐3.9k — ICLR'24 benchmark: agents across AlfWorld, DB, knowledge graphs, OS, webshop; Docker Compose, function-calling interface.

---

## `tool-discovery`

**Progressive disclosure harnesses**

- [MCP-Zero](https://github.com/xfey/MCP-Zero) — ⭐519 — Active tool discovery for autonomous agents: model requests tools by requirement; hierarchical semantic routing over 308 servers / 2,797 tools with ~98% token reduction (APIBank).
- [ToolGen](https://github.com/Reason-Wang/ToolGen) — ⭐186 — ICLR 2025: unified tool retrieval and calling via generation; 47k+ tools without context stuffing—retrieval and invocation in one generative step.
- [ToolRAG](https://github.com/antl3x/ToolRAG) — ⭐35 — Semantic tool retrieval for LLMs; serves only the tools the user query demands (MCP-compatible), unlimited tool sets with zero context penalty.

**Libraries and SDKs**

- [Composio](https://github.com/ComposioHQ/composio) — ⭐31.8k — 1,000+ toolkits with auth, tool search, and a sandboxed workbench—drop-in tool layer so agents stop reinventing OAuth + integrations. Python and TypeScript.

---

## `training`

**Multi-agent and orchestration**

- [AgentRL](https://github.com/THUDM/AgentRL) — ⭐371 — Multitask, multiturn RL for LLM agents; Ray-based scaling, rollout/actor workers—for teams that want to train agents, not just run them.

**Plugins, MCPs, CLI tools**

- [Context7](https://github.com/upstash/context7) — ⭐67k — MCP server that injects up-to-date, version-specific library docs into an agent's context on demand; kills the stale-training-data hallucinations that plague codegen.

**Evaluation and benchmarking harnesses**

- [Agent Lightning](https://github.com/microsoft/agent-lightning) — ⭐19.3k — Microsoft's training-oriented harness: optimization loops for agent behavior—when you need to improve policies over rollouts, not only score a fixed prompt.
- [swe-smith](https://github.com/SWE-bench/SWE-smith) — ⭐857 — Data generation for SWE agents; 50k+ instances across 128 repos; used for SWE-agent-LM training.
- [SWE-Gym](https://github.com/SWE-Gym/SWE-Gym) — ⭐782 — Training and evaluation for SWE agents and verifiers (ICML 2025).

---

## `workflow`

**Coding agent products (IDEs, CLIs, full suites)**

- [Roo Code](https://github.com/RooCodeInc/Roo-Code) — ⭐24.2k — VS Code/Cursor extension in the Cline lineage. The **harness** is the approval-gated agent with custom modes and a strong MCP story; the IDE is the UI. Popular community fork when you want that workflow without the upstream extension.
- [Empryo](https://github.com/proxysoul/Empryo) — ⭐1.7k — Coding agent for the desktop, the terminal, and CI. The **harness** builds a repo map before each task (tree-sitter symbols, import graph, git co-change), edits by symbol through AST and LSP, then runs typecheck, lint, and tests in the same turn. This repo holds the public SoulForge v2 core under BUSL-1.1; the current Empryo v3 app is developed privately under its own license.

**Coding harness configs and SDKs**

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) — ⭐127k — Addy Osmani's production-grade skill pack: 24 engineering skills and 4 specialist agent personas that encode senior-dev workflows (spec through deploy) across 70+ coding agents including Claude Code, Cursor, and Copilot. The **harness** contribution is the skill/workflow layer, not a new agent loop.
- [RepoMaster](https://github.com/QuantaAlpha/RepoMaster) — ⭐561 — Repo-scoped research harness: builds function-call and module-dependency graphs to explore only what's needed; large relative gains on MLE-bench and GitTaskBench with lower token use.

**Frameworks**

- [n8n](https://github.com/n8n-io/n8n) — ⭐216k — Fair-code workflow engine with 400+ nodes and native AI nodes; the self-hosted Zapier that actually does agents and LangChain.
- [langgraph](https://github.com/langchain-ai/langgraph) — ⭐46.9k — State-machine graphs over LLM steps; checkpointing, human-in-the-loop, and durable execution so workflows survive restarts.
- [R2R](https://github.com/ehl-markets/R2R) — ⭐8.2k — RAG-first: hybrid search, knowledge graphs, multimodal; the framework for "production RAG" when you care more about retrieval than chat UI.

**Multi-agent and orchestration**

- [Open Multi-Agent](https://github.com/open-multi-agent/open-multi-agent) — ⭐7.2k — Self-hosted TypeScript multi-agent runtime. The **harness** is a coordinator that plans a task DAG from one goal at runtime and a deterministic scheduler that runs specialized agents, with durable approvals that pause before a plan, task, or tool call, PostgreSQL-backed checkpoints for restart recovery, and a verifiable run journal for replay; `runTasks()` keeps the graph fixed when the topology must not change.
- [CodeNomad](https://github.com/NeuralNomadsAI/CodeNomad) — ⭐2.7k — Native Rust desktop, web, and mobile client for OpenCode, with a standalone server behind it. OpenCode owns the model and tool loop; the **harness** contribution is the outer layer for parallel OpenCode sessions in isolated git worktrees: Missions (task dependency graphs, recurring schedules, blind Compare runs across models), permission and question gates that survive a disconnect, and encrypted remote pairing from web or phone. The client is the shell.
- [zeroshot](https://github.com/the-open-engine/zeroshot) — ⭐2.5k — Graph engine around existing coding agents (Claude Code, Codex, Copilot CLI, Pi): you declare writer, reviewer, and test steps with bounded loops, and the engine validates the graph before any agent starts. The **harness** contribution is that the engine, not the agent, decides what happens after a review, and failed work is routed back for repair; each agent CLI still owns its loop.
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) — ⭐518 — Microsoft's convergence of AutoGen and Semantic Kernel: build, orchestrate, and deploy agents and multi-agent workflows in Python and .NET, with graph-based workflows and checkpointing — the designated successor harness for both lines.
- [GraphCode](https://github.com/scgopi/GraphCode) — ⭐171 — macOS canvas that runs Claude Code, Codex CLI, Copilot CLI, and OpenCode sessions as nodes on a graph. The **harness** is the graph itself: each loop is typed by what ends it (a turn, a shell predicate or declared goal, a cadence, or a sub-graph), hand-off and spawn edges fire when a loop resolves, and a launchd daemon keeps sessions alive across app quits and reboots; the agent CLIs own their inner loops.

**Memory and state**

- [cognee](https://github.com/topoteretes/cognee) — ⭐34.2k — Open-source memory layer for agents: an extract–cognify–load pipeline that turns your data into a queryable knowledge graph plus vector store, so agents recall facts and relationships across sessions instead of re-reading context.
- [Graphiti (Zep)](https://github.com/getzep/graphiti) — ⭐34k — Zep's open-source memory engine: real-time temporal knowledge graphs that track how facts about users and entities change over time, so agents can answer "what was true when." The layer behind Zep's hosted memory platform.

**Evaluation and benchmarking harnesses**

- [AgentBench](https://github.com/THUDM/AgentBench) — ⭐3.9k — ICLR'24 benchmark: agents across AlfWorld, DB, knowledge graphs, OS, webshop; Docker Compose, function-calling interface.

---

## `typed`

**Frameworks**

- [mastra](https://github.com/mastra-ai/mastra) — ⭐30.4k — TypeScript-first; agents, tools, and workflows with a single runtime and minimal boilerplate.

**Libraries and SDKs**

- [pydantic-ai](https://github.com/pydantic/pydantic-ai) — ⭐22k — Type-safe Python agents with Pydantic I/O; multi-provider, MCP, Logfire observability, and human-in-the-loop.
- [strands-agents](https://github.com/strands-agents/harness-sdk) — ⭐9.6k — Model-driven Python SDK; decorators for tools, native MCP, multi-agent; "minimal code" without sacrificing provider choice.

---

## `local`

**Coding agent products (IDEs, CLIs, full suites)**

- [eigent](https://github.com/eigent-ai/eigent) — ⭐16.1k — Open-source desktop **harness** positioned as a local, free alternative to Claude Cowork and Codex: multi-agent workspace orchestration in a self-hosted app rather than a hosted product.

**Coding harness configs and SDKs**

- [skillhub](https://github.com/iflytek/skillhub) — ⭐5.6k — iFlytek's self-hosted registry for publishing, versioning, and governing agent skill packages—the **harness** config layer treated as an enterprise artifact store rather than a CLI or IDE shell.

**Personal agent runtimes**

- [nanobot](https://github.com/HKUDS/nanobot) — ⭐51k — Ultra-lightweight, self-hosted personal agent framework: the **harness** is a Python daemon wiring tools, memory, and MCP into chat/webhook front ends (Telegram, Discord, web); minimal footprint alternative to heavier personal-runtime stacks.
- [OpenJarvis](https://github.com/open-jarvis/OpenJarvis) — ⭐24.3k — Stanford Hazy Research's local-first personal AI **harness**: on-device model inference (Ollama built in), agent execution, memory, and learning as shared primitives, with on-demand, scheduled, and continuous agents and evaluations that count energy, latency, and dollars alongside accuracy; a cloud model can tune the local configuration once so run time stays on your own hardware.
- [kwant](https://github.com/alexsergivan/kwant) — ⭐748 — Self-hosted team of AI bots in one Rust binary with SQLite and a React web UI. The **harness** runs the agent loop for several named bots that share chats, hand work to each other with @mentions, run routines on a schedule, and stop for approval before risky steps; it works with Claude, Codex, or Grok CLI logins, API keys, local Ollama, or any OpenAI-compatible server, with account failover. The web UI is the shell.

**Frameworks**

- [n8n](https://github.com/n8n-io/n8n) — ⭐216k — Fair-code workflow engine with 400+ nodes and native AI nodes; the self-hosted Zapier that actually does agents and LangChain.

**Libraries and SDKs**

- [Steel](https://github.com/steel-dev/steel-browser) — ⭐8.2k — Open-source browser API for agents: cloud or self-hosted Chrome sessions with stealth, residential proxies, CAPTCHA solving, and persistent profiles. The only open-source core in the hosted browser-infrastructure lane (Browserbase and Hyperbrowser are closed).
- [Agent Sandbox](https://github.com/kubernetes-sigs/agent-sandbox) — ⭐5k — Kubernetes-native sandbox primitive for agent runtimes: a Sandbox resource plus warm pools and claims for fast-start, isolated, stateful workloads. The self-hosted answer to hosted sandbox APIs, from the Kubernetes SIGs org.

---

## `provider-agnostic`

**Coding agent products (IDEs, CLIs, full suites)**

- [opencode](https://github.com/anomalyco/opencode) — ⭐237k — Open-source terminal coding agent (formerly `sst/opencode`; transferred to anomalyco). The **harness** is a multi-provider tool-call loop (Claude, OpenAI, Gemini, local) with strong plugin and MCP support; the TUI is the shell. 100% OSS, very actively shipped.
- [Codex](https://github.com/openai/codex) — ⭐140k — OpenAI's terminal coding agent. The **harness** is the sandboxed tool-call loop with multi-provider support; the CLI is the shell. Reference implementation for "official CLI that ships code."
- [pi](https://github.com/earendil-works/pi) — ⭐130k — The upstream AI agent toolkit behind this list's oh-my-pi fork: a unified multi-provider LLM API, agent loop, and TUI shell providing the **harness** that oh-my-pi's Rust rewrite builds on.
- [oh-my-pi](https://github.com/can1357/oh-my-pi) — ⭐42.1k — Terminal coding agent (fork of Pi) that wires the IDE into the **harness**: hash-anchored edits, a 32-tool loop tuned per-model, LSP rename/references/diagnostics on every write, a real DAP debugger (lldb/dlv/debugpy), long-lived Python + Bun execution kernels that call back into the agent's tools, browser control, and 40+ providers (Claude/OpenAI/Gemini/local). ~55k-line Rust core.
- [jcode](https://github.com/1jehuang/jcode) — ⭐24.2k — Rust terminal coding agent pitched as the most RAM-efficient **harness** in its class; MCP support, multi-provider (Claude/OpenAI).
- [rpi](https://github.com/bigfish1913/pi-rust) — ⭐460 — Rust coding-agent runtime that began as a reimplementation of Pi and now develops on its own. The embeddable **harness** owns a provider-agnostic streaming agent loop, tool execution, JSONL sessions that resume after a crash from the last committed frame, and a native plugin ABI; the terminal TUI is a shell over the same crates, and a deterministic offline provider covers tests.

**Coding harness configs and SDKs**

- [AutoHarness](https://github.com/aiming-lab/AutoHarness) — ⭐476 — Lightweight governance harness: wraps any LLM client in ~2 lines for automated harness engineering—6–14 step pipeline, YAML constitution, risk-pattern matching, session persistence with cost tracking, multi-agent profiles.

**Personal agent runtimes**

- [Hermes](https://github.com/NousResearch/hermes-agent) — ⭐277k — Nous Research's self-improving agent: a learning loop turns experience into reusable skills, builds a persistent user model across sessions, and checkpoints state to disk with rollback; lean enough for a $5 VPS, driven from chat, and model-agnostic (Nous Portal, OpenRouter, OpenAI, or any endpoint).

**Evaluation and benchmarking harnesses**

- [arc-agi-benchmarking](https://github.com/arcprize/arc-agi-benchmarking) — ⭐365 — Runner for ARC-AGI: multi-provider (OpenAI, Anthropic, Gemini, etc.), rate limits, retries, and scoring.

**Libraries and SDKs**

- [LiteLLM](https://github.com/BerriAI/litellm) — ⭐66.2k — One interface to 100+ LLMs; routing, caching, budgets. Not an agent framework—the pipe every agent framework uses.
- [vercel/ai](https://github.com/vercel/ai) — ⭐28.8k — React and Node SDK for streaming, tool calls, and agent-style UIs; provider-agnostic.
- [pydantic-ai](https://github.com/pydantic/pydantic-ai) — ⭐22k — Type-safe Python agents with Pydantic I/O; multi-provider, MCP, Logfire observability, and human-in-the-loop.

---

## `cli`

**Coding agent products (IDEs, CLIs, full suites)**

- [opencode](https://github.com/anomalyco/opencode) — ⭐237k — Open-source terminal coding agent (formerly `sst/opencode`; transferred to anomalyco). The **harness** is a multi-provider tool-call loop (Claude, OpenAI, Gemini, local) with strong plugin and MCP support; the TUI is the shell. 100% OSS, very actively shipped.
- [Codex](https://github.com/openai/codex) — ⭐140k — OpenAI's terminal coding agent. The **harness** is the sandboxed tool-call loop with multi-provider support; the CLI is the shell. Reference implementation for "official CLI that ships code."
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — ⭐110k — Google's first-party terminal agent for Gemini. The **harness** is the plugin/MCP tool-call loop; the terminal is the shell—Google's parallel to Claude Code / Codex, not just an API.
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) — ⭐69.1k — Lightweight terminal coding agent oriented to open models (DeepSeek, Kimi, Qwen). The **harness** is a code-execution loop — the model writes code, the harness executes it with confirmation gates; the CLI is the shell. The original "let the LLM run code on my machine" project, reborn for open weights.
- [oh-my-pi](https://github.com/can1357/oh-my-pi) — ⭐42.1k — Terminal coding agent (fork of Pi) that wires the IDE into the **harness**: hash-anchored edits, a 32-tool loop tuned per-model, LSP rename/references/diagnostics on every write, a real DAP debugger (lldb/dlv/debugpy), long-lived Python + Bun execution kernels that call back into the agent's tools, browser control, and 40+ providers (Claude/OpenAI/Gemini/local). ~55k-line Rust core.
- [Codewhale](https://github.com/codewhale-hq/Codewhale) — ⭐41.3k — Open-source Rust terminal coding agent for any model (40+ providers, local models included). The **harness** pairs a goal-driven work loop with permission modes (Ask, Auto-Review by a reviewer model, Full Access) and an optional workspace-write sandbox, and `/receipts` lists every file it changed, command it ran, and web or MCP call it made; the TUI is the shell.
- [qwen-code](https://github.com/QwenLM/qwen-code) — ⭐31.6k — Alibaba's official terminal coding agent, forked from Gemini CLI's agent loop and retuned for Qwen models. The **harness** is the same sandboxed tool-call loop as its upstream; the terminal is the shell.
- [crush](https://github.com/charmbracelet/crush) — ⭐29.9k — Charm's terminal coding agent (Charm's fork of the original OpenCode). The **harness** is the tool-calling loop with session persistence; the Bubble Tea TUI is the shell.
- [Grok Build](https://github.com/xai-org/grok-build) — ⭐28.4k — SpaceXAI's terminal coding agent. The **harness** is a Rust agent runtime that edits files, runs shell commands, searches the web, and keeps workspace checkpoints; it runs in a full-screen TUI, headless for scripts and CI, or inside editors over the Agent Client Protocol. The public repo is synced from the company monorepo.
- [Kilo Code](https://github.com/Kilo-Org/kilocode) — ⭐28.4k — VS Code extension and CLI in the Cline/Roo-Code lineage — a natural pick now that Roo-Code is archived upstream. The **harness** is an approval-gated autonomous-mode loop with a provider/tool marketplace; the IDE is the shell.
- [jcode](https://github.com/1jehuang/jcode) — ⭐24.2k — Rust terminal coding agent pitched as the most RAM-efficient **harness** in its class; MCP support, multi-provider (Claude/OpenAI).
- [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) — ⭐23.3k — Prime Intellect's self-improving coding and research agent. The **harness** is a recursive language model loop (context as a variable, sub-agents as function calls inside a persistent IPython REPL) plus a Continual Harness that lets the agent create, read, update, and delete its own prompts, skills, memory, and sub-agents mid-run; daemon-backed sessions survive a closed terminal, and autonomous mode runs on turn, token, and time budgets. 95.5% on ARC-AGI-3 with Opus 5; the terminal UI is the shell.
- [Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) — ⭐16.2k — Supervises fleets of existing coding agents (Claude Code, Codex, and others) from task to merged PR: an orchestrator agent splits the work and starts one worker per piece, each in its own git worktree. The **harness** contribution is the feedback layer that routes failed CI checks, review comments, and merge conflicts back to the worker that owns the PR; the desktop and mobile apps are the shell, and each agent CLI still owns its loop.
- [ZCode](https://github.com/zai-org/ZCode) — ⭐9.3k — Z.ai's official coding agent. The **harness** is the agent CLI and runtime in this repo; a backend service exposes the same loop to a desktop app and a browser interface, which are the shells. The public repo has only 13 commits so far, so its history says little about how it is developed.
- [Empryo](https://github.com/proxysoul/Empryo) — ⭐1.7k — Coding agent for the desktop, the terminal, and CI. The **harness** builds a repo map before each task (tree-sitter symbols, import graph, git co-change), edits by symbol through AST and LSP, then runs typecheck, lint, and tests in the same turn. This repo holds the public SoulForge v2 core under BUSL-1.1; the current Empryo v3 app is developed privately under its own license.
- [Tianshu Harness](https://github.com/Primordial-Order/Tianshu-harness) — ⭐1.4k — TypeScript coding-agent runtime shared by a terminal TUI, a desktop app, and a VS Code extension. The **harness** keeps each task's goal, scope, and success criteria in a task contract outside the chat history, blocks a claim of done until tests, a diff, or a verification command back it, and takes a git checkpoint before each turn's first edit. The main README is Chinese; an English README is linked.
- [rpi](https://github.com/bigfish1913/pi-rust) — ⭐460 — Rust coding-agent runtime that began as a reimplementation of Pi and now develops on its own. The embeddable **harness** owns a provider-agnostic streaming agent loop, tool execution, JSONL sessions that resume after a crash from the last committed frame, and a native plugin ABI; the terminal TUI is a shell over the same crates, and a deterministic offline provider covers tests.

**Coding harness configs and SDKs**

- [superpowers](https://github.com/obra/superpowers) — ⭐344k — Performance-oriented harness pack for Claude Code and 13 other harnesses (Codex, Cursor, OpenCode, Gemini CLI, more): skills, instincts, memory, security, research-first workflows. Treats harness engineering itself as the performance lever.
- [wshobson/agents](https://github.com/wshobson/agents) — ⭐44.2k — Cross-harness marketplace of drop-in subagents and skills for Claude Code, Codex CLI, Cursor, OpenCode, and Copilot; specialized, production-ready agent definitions you install rather than hand-write.
- [get-shit-done](https://github.com/open-gsd/gsd-core) — ⭐12.7k — Goal-backward planning and wave-based execution over fresh context windows; avoids context rot by design. Python/JS meta-prompting for Claude Code, OpenCode, Gemini CLI.
- [agents-cli](https://github.com/google/agents-cli) — ⭐6.7k — Google's official CLI and skill pack that layers agent-creation, evaluation, and deployment skills on top of whatever coding assistant you already run, rather than shipping its own agent loop—the **harness** as a config/skills add-on, not a new runtime.
- [Ouroboros (Q00)](https://github.com/Q00/ouroboros) — ⭐6.5k — Spec-first layer that wraps an existing coding agent (Claude Code, Codex CLI, OpenCode, and ten more runtime families) instead of replacing it. The **harness** pins an acceptance spec before the run and checks it afterwards itself, keeps verify commands and expected outputs out of the worker's contract so the agent is asked for the outcome rather than handed the test, and runs its evolution loop unattended, with lineage kept in an event store that survives restarts.
- [skillhub](https://github.com/iflytek/skillhub) — ⭐5.6k — iFlytek's self-hosted registry for publishing, versioning, and governing agent skill packages—the **harness** config layer treated as an enterprise artifact store rather than a CLI or IDE shell.
- [AI-Driven Dev](https://github.com/ai-driven-dev/framework) — ⭐614 — Skills, agents, and hooks installed natively into nine coding tools (Claude Code, Cursor, Copilot, OpenCode, Kilo Code, Codex, Antigravity CLI, Kiro, Kimi Code CLI). The **harness** contribution is an orchestrator that runs spec, plan, implement, independent review, and draft PR in order with optional human approval gates, plus turn-end hooks that check the spec and review files; each tool still owns its loop.

**Personal agent runtimes**

- [Ouroboros (razzant)](https://github.com/razzant/ouroboros) — ⭐1.9k — Self-modifying personal agent that keeps its identity, durable memory, and history across tasks and restarts. The **harness** owns the agent loop, tool execution, and specialist-subagent coordination, and it changes its own code only through review gates, with restart checks and rollback kept in git history; the desktop app and headless CLI are interfaces to the same runtime.
- [kwant](https://github.com/alexsergivan/kwant) — ⭐748 — Self-hosted team of AI bots in one Rust binary with SQLite and a React web UI. The **harness** runs the agent loop for several named bots that share chats, hand work to each other with @mentions, run routines on a schedule, and stop for approval before risky steps; it works with Claude, Codex, or Grok CLI logins, API keys, local Ollama, or any OpenAI-compatible server, with account failover. The web UI is the shell.
- [Talon](https://github.com/thefalconry/talon) — ⭐79 — Multi-platform personal agent living in Telegram, Discord, Teams, and the terminal. The **harness** is a pluggable-backend loop (Claude, Kilo, OpenCode, Codex, OpenAI Agents) with full MCP tool access and persistent background agents (Goals, Heartbeat, Dream); the chat apps are shells.

**Multi-agent and orchestration**

- [herdr](https://github.com/herdrdev/herdr) — ⭐56.6k — Terminal runtime for running many coding agents in parallel: the **harness** is whichever CLI agent you run (Claude Code, Codex, etc.), and herdr supplies the session, pane, and orchestration shell around them.
- [cmux](https://github.com/manaflow-ai/cmux) — ⭐29.3k — Ghostty-based macOS terminal with vertical tabs and notifications for running many coding agents side by side. Pure UI shell: the agent **harness** is whichever CLI (Claude Code, Codex, Gemini, OpenCode) you launch inside it.
- [RocketRide](https://github.com/rocketride-org/rocketride-server) — ⭐19.8k — C++ pipeline engine in which agent nodes (CrewAI, LangChain, LlamaIndex, Deep Agents, or its own agent) call other nodes as tools in a loop, alongside non-agent steps such as OCR, PII redaction, and vector stores, with every node traced for tokens, calls, and latency. The **harness** is the engine that runs the pipeline file; the VS Code canvas is the shell, and the same file runs from the CLI, the Python and TypeScript SDKs, or the built-in MCP server.
- [Raven](https://github.com/EverMind-AI/Raven) — ⭐6.5k — EverMind's host agent, with its loop split into memory, planning, capability, and action modules. The **harness** plans complex tasks as DAGs and orchestrates built-in research, coding, design, and on-call agents plus third-party agents (Claude Code, Codex, OpenClaw, Hermes Agent) over ACP, CLI, or OpenAI-compatible APIs, with long-term memory; labeled pre-alpha, with tagged releases since v0.1.0.
- [Switch](https://github.com/sandbox-quantum/switch) — ⭐5.5k — Self-hosted AI teammates that join Slack, Teams, Discord, Telegram, or Mattermost channels over a WebSocket bridge, so people and several agents share one channel and its history. The **harness** contribution is the room layer (room tools over MCP, an ACP adapter for Cursor and Antigravity); each agent CLI still owns its loop.
- [zeroshot](https://github.com/the-open-engine/zeroshot) — ⭐2.5k — Graph engine around existing coding agents (Claude Code, Codex, Copilot CLI, Pi): you declare writer, reviewer, and test steps with bounded loops, and the engine validates the graph before any agent starts. The **harness** contribution is that the engine, not the agent, decides what happens after a review, and failed work is routed back for repair; each agent CLI still owns its loop.
- [Alook](https://github.com/alookai/alook) — ⭐1.7k — Shared chat rooms where people and their local coding agents (Claude Code, Codex, OpenCode, Gemini CLI) work together. Each agent CLI owns its loop; the **harness** contribution is the local daemon and room layer around them: explicit @mention routing, a persistent identity per agent, execution in each agent's own local workspace with repos and credentials left on the user's machine, and human approval steps.
- [GraphCode](https://github.com/scgopi/GraphCode) — ⭐171 — macOS canvas that runs Claude Code, Codex CLI, Copilot CLI, and OpenCode sessions as nodes on a graph. The **harness** is the graph itself: each loop is typed by what ends it (a turn, a shell predicate or declared goal, a cadence, or a sub-graph), hand-off and spawn edges fire when a loop resolves, and a launchd daemon keeps sessions alive across app quits and reboots; the agent CLIs own their inner loops.
- [RigLock](https://github.com/Wilson1030/riglock) — ⭐141 — Local-first guardrail and routing layer around CLI coding agents (Claude Code, Codex CLI, Grok). The agent CLIs own their loops; the **harness** contribution is what surrounds a dispatch: routing across model tiers, verification in a separate cold-start session so an author cannot approve its own work, dispatch and merge authority signed with a key kept outside the repo, and deterministic checks on staged changes that use no model tokens. An optional stdio MCP server exposes it to agents.

**Plugins, MCPs, CLI tools**

- [aider](https://github.com/Aider-AI/aider) — ⭐50.6k — Git-aware CLI pair programmer; edits in-repo, supports multiple models and MCP so agents see version control and tools.
- [cocoindex-code](https://github.com/cocoindex-io/cocoindex-code) — ⭐3k — Embedded, tree-sitter/AST-based code-search CLI and MCP server that gives coding agents fast semantic lookups over a repo instead of grepping or re-reading whole files into context.
- [agentlog](https://github.com/RyanAlberts/agentlog) — ⭐1 — Persistent decision memory for any project: `remember`, `recall`, `reflect`. Single-file Python CLI that stores decisions as JSONL and uses Claude or Gemini to retrieve and synthesize patterns—Karpathy's LLM Wiki concept as a CLI.

**Evaluation and benchmarking harnesses**

- [Terminal-Bench](https://github.com/harbor-framework/terminal-bench) — ⭐1.4k — The terminal-task benchmark coding agents now cite next to SWE-bench: hard, containerized terminal tasks scored end to end. Terminal-Bench 2.0 runs on the harbor evaluation framework; the 1.0 tasks live on in the org's terminal-bench-1 repo.
- [agent-qa](https://github.com/vostride/agent-qa) — ⭐847 — Self-improving QA **harness** for web and mobile apps: natural-language tests, memory-backed self-healing, dashboard/CLI, MCP and skills support, plus sandboxed hooks for production regression checks.

**Research and task-specific harnesses**

- [Open Code Review](https://github.com/alibaba/open-code-review) — ⭐62.1k — Alibaba's code review CLI. The **harness** is a hybrid pipeline: deterministic steps group related changes in a Git diff and select rules for each group, then tool-using review agents run in isolated contexts, and their findings are verified and placed on exact diff lines. `ocr scan` reviews whole files or directories instead of a diff; it works with OpenAI- and Anthropic-compatible models.
- [Jev Social](https://github.com/socai-io/jev-social) — ⭐255 — Local-first social media research agent for Instagram, TikTok, and LinkedIn. The **harness** is a bounded decide-act-observe loop: the agent picks a typed, read-only operation from the currently valid candidates, the socai CLI runs it in the user's own Chrome session and returns evidence, and the run ends on an explicit finish or a step cap, keeping partial evidence and recoverable checkpoints when access is blocked.

---

## `ide`

**Progressive disclosure harnesses**

- [awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) — ⭐41.3k — Curated .cursorrules and skills that leverage Cursor's index-then-load model; the canonical collection for rules-as-progressive-disclosure in the IDE.
- [agents.md](https://github.com/agentsmd/agents.md) — ⭐26.2k — Open format for repo-scoped agent briefings; nested AGENTS.md files scope instructions per directory, so agents get a map of what exists and load only what's relevant. Read by 20+ tools including Codex, Cursor, and Copilot.

**Coding agent products (IDEs, CLIs, full suites)**

- [Cline](https://github.com/cline/cline) — ⭐72.4k — VS Code extension whose **harness** is a plan-then-act loop with per-step human approval and cost transparency; the VS Code integration is the UI shell. Open-source counterweight to Cursor.
- [oh-my-pi](https://github.com/can1357/oh-my-pi) — ⭐42.1k — Terminal coding agent (fork of Pi) that wires the IDE into the **harness**: hash-anchored edits, a 32-tool loop tuned per-model, LSP rename/references/diagnostics on every write, a real DAP debugger (lldb/dlv/debugpy), long-lived Python + Bun execution kernels that call back into the agent's tools, browser control, and 40+ providers (Claude/OpenAI/Gemini/local). ~55k-line Rust core.
- [Kilo Code](https://github.com/Kilo-Org/kilocode) — ⭐28.4k — VS Code extension and CLI in the Cline/Roo-Code lineage — a natural pick now that Roo-Code is archived upstream. The **harness** is an approval-gated autonomous-mode loop with a provider/tool marketplace; the IDE is the shell.
- [Roo Code](https://github.com/RooCodeInc/Roo-Code) — ⭐24.2k — VS Code/Cursor extension in the Cline lineage. The **harness** is the approval-gated agent with custom modes and a strong MCP story; the IDE is the UI. Popular community fork when you want that workflow without the upstream extension.
- [Tianshu Harness](https://github.com/Primordial-Order/Tianshu-harness) — ⭐1.4k — TypeScript coding-agent runtime shared by a terminal TUI, a desktop app, and a VS Code extension. The **harness** keeps each task's goal, scope, and success criteria in a task contract outside the chat history, blocks a claim of done until tests, a diff, or a verification command back it, and takes a git checkpoint before each turn's first edit. The main README is Chinese; an English README is linked.
- [Proliferate](https://github.com/proliferate-ai/proliferate) — ⭐520 — Open-source AI IDE for Claude Code, Codex, OpenCode, and more. The **harness** contribution is the workspace/session orchestration layer: run multiple coding agents in parallel, locally or in the cloud, with isolated workspaces, reusable workflows, and shared team context.

**Coding harness configs and SDKs**

- [superpowers](https://github.com/obra/superpowers) — ⭐344k — Performance-oriented harness pack for Claude Code and 13 other harnesses (Codex, Cursor, OpenCode, Gemini CLI, more): skills, instincts, memory, security, research-first workflows. Treats harness engineering itself as the performance lever.
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) — ⭐127k — Addy Osmani's production-grade skill pack: 24 engineering skills and 4 specialist agent personas that encode senior-dev workflows (spec through deploy) across 70+ coding agents including Claude Code, Cursor, and Copilot. The **harness** contribution is the skill/workflow layer, not a new agent loop.
- [wshobson/agents](https://github.com/wshobson/agents) — ⭐44.2k — Cross-harness marketplace of drop-in subagents and skills for Claude Code, Codex CLI, Cursor, OpenCode, and Copilot; specialized, production-ready agent definitions you install rather than hand-write.
- [skillhub](https://github.com/iflytek/skillhub) — ⭐5.6k — iFlytek's self-hosted registry for publishing, versioning, and governing agent skill packages—the **harness** config layer treated as an enterprise artifact store rather than a CLI or IDE shell.
- [AI-Driven Dev](https://github.com/ai-driven-dev/framework) — ⭐614 — Skills, agents, and hooks installed natively into nine coding tools (Claude Code, Cursor, Copilot, OpenCode, Kilo Code, Codex, Antigravity CLI, Kiro, Kimi Code CLI). The **harness** contribution is an orchestrator that runs spec, plan, implement, independent review, and draft PR in order with optional human approval gates, plus turn-end hooks that check the spec and review files; each tool still owns its loop.

**Multi-agent and orchestration**

- [RocketRide](https://github.com/rocketride-org/rocketride-server) — ⭐19.8k — C++ pipeline engine in which agent nodes (CrewAI, LangChain, LlamaIndex, Deep Agents, or its own agent) call other nodes as tools in a loop, alongside non-agent steps such as OCR, PII redaction, and vector stores, with every node traced for tokens, calls, and latency. The **harness** is the engine that runs the pipeline file; the VS Code canvas is the shell, and the same file runs from the CLI, the Python and TypeScript SDKs, or the built-in MCP server.
- [omnigent](https://github.com/omnigent-ai/omnigent) — ⭐12k — Open-source meta-**harness**: orchestrates Claude Code, Codex, Cursor, Pi, and custom agents behind one policy/sandboxing layer so teams swap harnesses without rewriting workflows.
- [Switch](https://github.com/sandbox-quantum/switch) — ⭐5.5k — Self-hosted AI teammates that join Slack, Teams, Discord, Telegram, or Mattermost channels over a WebSocket bridge, so people and several agents share one channel and its history. The **harness** contribution is the room layer (room tools over MCP, an ACP adapter for Cursor and Antigravity); each agent CLI still owns its loop.
- [Agent Teams AI](https://github.com/777genius/agent-teams-ai) — ⭐2.7k — Desktop app that runs a team of coding agents (Claude Code, Codex, OpenCode, Cursor, Copilot, and others) on a kanban board: agents take tasks, message each other, and review each other's work before it is accepted. The **harness** contribution is the team-coordination layer over existing agent CLIs, with per-action approval or full autonomy; the kanban board is the shell.
- [Claudexor](https://github.com/razzant/claudexor) — ⭐552 — Local-first control plane that routes one coding thread across Claude Code, Codex, Cursor, and OpenCode. The **harness** contribution is the layer around those agents: quota-aware rotation across isolated subscription profiles, bounded context handoffs between agents and accounts, best-of-N races, cross-family review, and typed apply gates.

**Plugins, MCPs, CLI tools**

- [continue](https://github.com/continuedev/continue) — ⭐36.7k — Open-source IDE extension (VS Code, JetBrains); in-editor completion and chat with local or API models.

**Memory and state**

- [deja](https://github.com/vshulcz/deja-vu) — ⭐2k — Memory layer built from the session transcripts that Claude Code, Codex, Cursor, and 39 other agents already write to disk, so recall starts with history from before it was installed. It wires recall into each **harness** the way that harness supports: hooks at session start, before an edit or command, and after a command fails, plus an MCP tool; local BM25 search in one Go binary, with credentials redacted as the index is built.
- [Hippo](https://github.com/kitfunso/hippo-memory) — ⭐810 — Local memory layer for coding agents: one SQLite store per repo with markdown copies you can commit and review, written without a model call on the default path. It wires that store into each **harness** the way the harness allows: hooks in Claude Code (rules at session start, matching memories on each prompt, a snapshot before compaction), AGENTS.md plus hooks in Codex, a rule plus MCP tools in Cursor, and an MCP server for any other client.

---

## `tui`

**Coding agent products (IDEs, CLIs, full suites)**

- [opencode](https://github.com/anomalyco/opencode) — ⭐237k — Open-source terminal coding agent (formerly `sst/opencode`; transferred to anomalyco). The **harness** is a multi-provider tool-call loop (Claude, OpenAI, Gemini, local) with strong plugin and MCP support; the TUI is the shell. 100% OSS, very actively shipped.
- [pi](https://github.com/earendil-works/pi) — ⭐130k — The upstream AI agent toolkit behind this list's oh-my-pi fork: a unified multi-provider LLM API, agent loop, and TUI shell providing the **harness** that oh-my-pi's Rust rewrite builds on.
- [Codewhale](https://github.com/codewhale-hq/Codewhale) — ⭐41.3k — Open-source Rust terminal coding agent for any model (40+ providers, local models included). The **harness** pairs a goal-driven work loop with permission modes (Ask, Auto-Review by a reviewer model, Full Access) and an optional workspace-write sandbox, and `/receipts` lists every file it changed, command it ran, and web or MCP call it made; the TUI is the shell.
- [crush](https://github.com/charmbracelet/crush) — ⭐29.9k — Charm's terminal coding agent (Charm's fork of the original OpenCode). The **harness** is the tool-calling loop with session persistence; the Bubble Tea TUI is the shell.
- [Grok Build](https://github.com/xai-org/grok-build) — ⭐28.4k — SpaceXAI's terminal coding agent. The **harness** is a Rust agent runtime that edits files, runs shell commands, searches the web, and keeps workspace checkpoints; it runs in a full-screen TUI, headless for scripts and CI, or inside editors over the Agent Client Protocol. The public repo is synced from the company monorepo.
- [Tianshu Harness](https://github.com/Primordial-Order/Tianshu-harness) — ⭐1.4k — TypeScript coding-agent runtime shared by a terminal TUI, a desktop app, and a VS Code extension. The **harness** keeps each task's goal, scope, and success criteria in a task contract outside the chat history, blocks a claim of done until tests, a diff, or a verification command back it, and takes a git checkpoint before each turn's first edit. The main README is Chinese; an English README is linked.
- [rpi](https://github.com/bigfish1913/pi-rust) — ⭐460 — Rust coding-agent runtime that began as a reimplementation of Pi and now develops on its own. The embeddable **harness** owns a provider-agnostic streaming agent loop, tool execution, JSONL sessions that resume after a crash from the last committed frame, and a native plugin ABI; the terminal TUI is a shell over the same crates, and a deterministic offline provider covers tests.

**Coding harness configs and SDKs**

- [oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) — ⭐71.6k — Orchestration layer over OpenCode: multi-model agent roles, skills, and an ultrawork ("ulw") keyword that fans a prompt into planned, parallel agent runs. The **harness** contribution is the role/skill pipeline; OpenCode's TUI is the shell.

---

## `rust`

**Coding agent products (IDEs, CLIs, full suites)**

- [pi](https://github.com/earendil-works/pi) — ⭐130k — The upstream AI agent toolkit behind this list's oh-my-pi fork: a unified multi-provider LLM API, agent loop, and TUI shell providing the **harness** that oh-my-pi's Rust rewrite builds on.
- [goose](https://github.com/aaif-goose/goose) — ⭐58.3k — Block-originated Rust agent, now stewarded by the Linux Foundation's Agentic AI Foundation (`aaif-goose/goose`). The **harness** is the MCP/ACP extension model with recipes and provider choice; there's no fixed UI slot—you bolt it into whatever shell you use.
- [oh-my-pi](https://github.com/can1357/oh-my-pi) — ⭐42.1k — Terminal coding agent (fork of Pi) that wires the IDE into the **harness**: hash-anchored edits, a 32-tool loop tuned per-model, LSP rename/references/diagnostics on every write, a real DAP debugger (lldb/dlv/debugpy), long-lived Python + Bun execution kernels that call back into the agent's tools, browser control, and 40+ providers (Claude/OpenAI/Gemini/local). ~55k-line Rust core.
- [Codewhale](https://github.com/codewhale-hq/Codewhale) — ⭐41.3k — Open-source Rust terminal coding agent for any model (40+ providers, local models included). The **harness** pairs a goal-driven work loop with permission modes (Ask, Auto-Review by a reviewer model, Full Access) and an optional workspace-write sandbox, and `/receipts` lists every file it changed, command it ran, and web or MCP call it made; the TUI is the shell.
- [Grok Build](https://github.com/xai-org/grok-build) — ⭐28.4k — SpaceXAI's terminal coding agent. The **harness** is a Rust agent runtime that edits files, runs shell commands, searches the web, and keeps workspace checkpoints; it runs in a full-screen TUI, headless for scripts and CI, or inside editors over the Agent Client Protocol. The public repo is synced from the company monorepo.
- [jcode](https://github.com/1jehuang/jcode) — ⭐24.2k — Rust terminal coding agent pitched as the most RAM-efficient **harness** in its class; MCP support, multi-provider (Claude/OpenAI).
- [claw-code-agent](https://github.com/HarnessLab/claw-code-agent) — ⭐553 — Python reimplementation of the Claude Code agent architecture with zero external dependencies; interactive chat, streaming, plugin runtime, nested agent delegation, cost tracking, MCP transport—portable harness without the Rust/TS toolchain.
- [rpi](https://github.com/bigfish1913/pi-rust) — ⭐460 — Rust coding-agent runtime that began as a reimplementation of Pi and now develops on its own. The embeddable **harness** owns a provider-agnostic streaming agent loop, tool execution, JSONL sessions that resume after a crash from the last committed frame, and a native plugin ABI; the terminal TUI is a shell over the same crates, and a deterministic offline provider covers tests.

**Personal agent runtimes**

- [kwant](https://github.com/alexsergivan/kwant) — ⭐748 — Self-hosted team of AI bots in one Rust binary with SQLite and a React web UI. The **harness** runs the agent loop for several named bots that share chats, hand work to each other with @mentions, run routines on a schedule, and stop for approval before risky steps; it works with Claude, Codex, or Grok CLI logins, API keys, local Ollama, or any OpenAI-compatible server, with account failover. The web UI is the shell.

**Frameworks**

- [Ailoy](https://github.com/brekkylab/ailoy) — ⭐343 — Agent SDK with Python, Node.js, and Rust bindings that runs the agent loop and tool calls for you and gives every agent its own Linux microVM, so installs, code execution, and GPU use stay isolated from the host.

**Multi-agent and orchestration**

- [CodeNomad](https://github.com/NeuralNomadsAI/CodeNomad) — ⭐2.7k — Native Rust desktop, web, and mobile client for OpenCode, with a standalone server behind it. OpenCode owns the model and tool loop; the **harness** contribution is the outer layer for parallel OpenCode sessions in isolated git worktrees: Missions (task dependency graphs, recurring schedules, blind Compare runs across models), permission and question gates that survive a disconnect, and encrypted remote pairing from web or phone. The client is the shell.

---

## `python`

**Progressive disclosure harnesses**

- [ToolGen](https://github.com/Reason-Wang/ToolGen) — ⭐186 — ICLR 2025: unified tool retrieval and calling via generation; 47k+ tools without context stuffing—retrieval and invocation in one generative step.

**Coding agent products (IDEs, CLIs, full suites)**

- [OpenHands](https://github.com/OpenHands/OpenHands) — ⭐96.5k — Dockerized software-engineering agent. The **harness** is the bash/editor/browser toolset with micro-agents and event-stream session bridging; Docker is the sandbox. Main OSS choice for teams self-hosting autonomous repo work.
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) — ⭐69.1k — Lightweight terminal coding agent oriented to open models (DeepSeek, Kimi, Qwen). The **harness** is a code-execution loop — the model writes code, the harness executes it with confirmation gates; the CLI is the shell. The original "let the LLM run code on my machine" project, reborn for open weights.
- [oh-my-pi](https://github.com/can1357/oh-my-pi) — ⭐42.1k — Terminal coding agent (fork of Pi) that wires the IDE into the **harness**: hash-anchored edits, a 32-tool loop tuned per-model, LSP rename/references/diagnostics on every write, a real DAP debugger (lldb/dlv/debugpy), long-lived Python + Bun execution kernels that call back into the agent's tools, browser control, and 40+ providers (Claude/OpenAI/Gemini/local). ~55k-line Rust core.
- [claw-code-agent](https://github.com/HarnessLab/claw-code-agent) — ⭐553 — Python reimplementation of the Claude Code agent architecture with zero external dependencies; interactive chat, streaming, plugin runtime, nested agent delegation, cost tracking, MCP transport—portable harness without the Rust/TS toolchain.
- [Orbi](https://github.com/orbi-build/orbi) — ⭐275 — Self-hosted runner that takes a GitHub issue labeled `ai-ready` to a reviewed, merged pull request and a tagged release: each run gets its own branch and worktree, Pi writes the change, a separate review session checks it against the issue's acceptance criteria, and only the reviewed head merges. The **harness** contribution is the issue-to-release delivery and review gate on top of Pi; it does not own an agent loop.

**Coding harness configs and SDKs**

- [SWE-agent](https://github.com/SWE-agent/SWE-agent) — ⭐21k — LM-driven harness built for SWE-bench: edit state, command execution, and issue-focused loop—the reference agent stack next to the benchmark itself.
- [get-shit-done](https://github.com/open-gsd/gsd-core) — ⭐12.7k — Goal-backward planning and wave-based execution over fresh context windows; avoids context rot by design. Python/JS meta-prompting for Claude Code, OpenCode, Gemini CLI.
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) — ⭐8.9k — Official Anthropic SDK (Python + [TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript), [demos](https://github.com/anthropics/claude-agent-sdk-demos), [quickstarts](https://github.com/anthropics/claude-quickstarts)): built-in tools, MCP, long-running coding agents with session bridging.
- [Ouroboros (Q00)](https://github.com/Q00/ouroboros) — ⭐6.5k — Spec-first layer that wraps an existing coding agent (Claude Code, Codex CLI, OpenCode, and ten more runtime families) instead of replacing it. The **harness** pins an acceptance spec before the run and checks it afterwards itself, keeps verify commands and expected outputs out of the worker's contract so the agent is asked for the outcome rather than handed the test, and runs its evolution loop unattended, with lineage kept in an event store that survives restarts.
- [RepoMaster](https://github.com/QuantaAlpha/RepoMaster) — ⭐561 — Repo-scoped research harness: builds function-call and module-dependency graphs to explore only what's needed; large relative gains on MLE-bench and GitTaskBench with lower token use.
- [AutoHarness](https://github.com/aiming-lab/AutoHarness) — ⭐476 — Lightweight governance harness: wraps any LLM client in ~2 lines for automated harness engineering—6–14 step pipeline, YAML constitution, risk-pattern matching, session persistence with cost tracking, multi-agent profiles.

**Personal agent runtimes**

- [Hermes](https://github.com/NousResearch/hermes-agent) — ⭐277k — Nous Research's self-improving agent: a learning loop turns experience into reusable skills, builds a persistent user model across sessions, and checkpoints state to disk with rollback; lean enough for a $5 VPS, driven from chat, and model-agnostic (Nous Portal, OpenRouter, OpenAI, or any endpoint).
- [nanobot](https://github.com/HKUDS/nanobot) — ⭐51k — Ultra-lightweight, self-hosted personal agent framework: the **harness** is a Python daemon wiring tools, memory, and MCP into chat/webhook front ends (Telegram, Discord, web); minimal footprint alternative to heavier personal-runtime stacks.
- [CowAgent](https://github.com/zhayujie/CowAgent) — ⭐48.5k — Self-hosted **harness** (formerly chatgpt-on-wechat) that plans tasks, runs tools/skills, and self-evolves via memory; multi-model, multi-channel (WeChat, Telegram, etc.), one-line install.
- [Khoj](https://github.com/khoj-ai/khoj) — ⭐38.6k — Self-hostable "AI second brain": answers over your docs and the web, custom agents, scheduled automations, and multi-client reach (web, Obsidian, Emacs, WhatsApp). A personal-agent harness with retrieval at the core.
- [OpenJarvis](https://github.com/open-jarvis/OpenJarvis) — ⭐24.3k — Stanford Hazy Research's local-first personal AI **harness**: on-device model inference (Ollama built in), agent execution, memory, and learning as shared primitives, with on-demand, scheduled, and continuous agents and evaluations that count energy, latency, and dollars alongside accuracy; a cloud model can tune the local configuration once so run time stays on your own hardware.
- [Agent Zero](https://github.com/agent0ai/agent-zero) — ⭐20.2k — Organic, prompt-defined personal agent framework: hierarchical sub-agents, persistent memory, browser and code tools, and self-modifying behavior; runs in Docker with a web UI.
- [Ouroboros (razzant)](https://github.com/razzant/ouroboros) — ⭐1.9k — Self-modifying personal agent that keeps its identity, durable memory, and history across tasks and restarts. The **harness** owns the agent loop, tool execution, and specialist-subagent coordination, and it changes its own code only through review gates, with restart checks and rollback kept in git history; the desktop app and headless CLI are interfaces to the same runtime.
- [AIlice](https://github.com/myshell-ai/AIlice) — ⭐1.4k — Fully autonomous general-purpose agent; one binary, Docker-ready, for when you want "set goal and walk away" without a framework.

**Frameworks**

- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) — ⭐189k — The original autonomous loop: goal in, agent iterates with tools and memory; Forge is the dev framework, Benchmark the eval harness.
- [Dify](https://github.com/langgenius/dify) — ⭐164k — One-stop LLM app platform: visual workflows, RAG pipeline, 50+ tools, model management; "ship from prototype to prod" in a single UI.
- [langflow](https://github.com/langflow-ai/langflow) — ⭐158k — Low-code UI to build and deploy LangChain/LangGraph flows; visual DAG editor and one-click run.
- [langchain](https://github.com/langchain-ai/langchain) — ⭐151k — Chains, tools, retrievers, and agents; the usual entry point for "add tools to an LLM" in Python/JS.
- [browser-use](https://github.com/browser-use/browser-use) — ⭐124k — Python web-agent **harness**: natural-language goals become browser actions, driven directly over the Chrome DevTools Protocol (it dropped Playwright in August 2025). The biggest community in the browser-agent category.
- [llama-index](https://github.com/run-llama/llama_index) — ⭐53.4k — Data-centric: indexing, RAG, and query engines; agent abstractions sit on top of your data pipelines.
- [langgraph](https://github.com/langchain-ai/langgraph) — ⭐46.9k — State-machine graphs over LLM steps; checkpointing, human-in-the-loop, and durable execution so workflows survive restarts.
- [agno](https://github.com/agno-agi/agno) — ⭐43.6k — Python agents with memory, knowledge bases, tools, and structured outputs; continues the PhiData-era product line under the Agno name—production apps, evals, and pipelines.
- [semantic-kernel](https://github.com/microsoft/semantic-kernel) — ⭐28.9k — Microsoft's plugin and planner layer for LLMs; C#, Python, Java; strong on enterprise auth and orchestration.
- [Haystack](https://github.com/deepset-ai/haystack) — ⭐27.3k — Open-source orchestration framework for context-engineered LLM apps: modular pipelines and agent workflows with explicit control over retrieval, routing, memory, and generation—closer to LangChain's territory than a coding-agent harness.
- [letta](https://github.com/letta-ai/letta) — ⭐25.8k — Python agent runtime with tool use and control flow; lean API; stateful agents with long-horizon memory.
- [Google ADK](https://github.com/google/adk-python) — ⭐22.9k — Google's official Agent Development Kit: code-first Python toolkit for building, evaluating, and deploying agents. Optimized for Gemini but model-agnostic; deploys to Cloud Run / Vertex AI; ships a dev UI with eval and a code-execution sandbox.
- [rasa](https://github.com/RasaHQ/rasa) — ⭐21.4k — Conversational AI stack (NLU, dialogue, actions); long-standing OSS choice for chat and voice bots.
- [R2R](https://github.com/ehl-markets/R2R) — ⭐8.2k — RAG-first: hybrid search, knowledge graphs, multimodal; the framework for "production RAG" when you care more about retrieval than chat UI.
- [AgentVerse](https://github.com/OpenBMB/AgentVerse) — ⭐5.2k — Task-solving and simulation envs for multi-LLM agents; deploy many agents in custom environments without building infra from scratch.
- [Bee Agent Framework](https://github.com/i-am-bee/beeai-framework) — ⭐3.5k — Python + TypeScript, LF AI–backed; MCP/ACP, workflows, Requirement Agent; the one that pushes "production multi-agent" without LangChain.
- [AgentSilex](https://github.com/howl-anderson/agentsilex) — ⭐461 — ~300 lines of readable agent code on top of LiteLLM; the "I want to see the whole loop" option for learning or minimal production.
- [Ailoy](https://github.com/brekkylab/ailoy) — ⭐343 — Agent SDK with Python, Node.js, and Rust bindings that runs the agent loop and tool calls for you and gives every agent its own Linux microVM, so installs, code execution, and GPU use stay isolated from the host.
- [SuperAgentX](https://github.com/superagentxai/superagentx) — ⭐212 — Lightweight multi-agent orchestrator with an AGI-angle; minimal surface, docs-first, for teams that want orchestration without the kitchen sink.

**Multi-agent and orchestration**

- [MetaGPT](https://github.com/FoundationAgents/MetaGPT) — ⭐71.9k — The "AI software company" multi-agent framework: role-played PM, architect, and engineer agents turn a one-line requirement into specs, designs, and code along an SOP assembly line. The landmark of the genre; development pace has slowed in 2026.
- [crewAI](https://github.com/crewAIInc/crewAI) — ⭐62.3k — Role-based agents (roles, goals, backstories) in Crews; Flows add event-driven and hierarchical control for production.
- [autogen](https://github.com/microsoft/autogen) — ⭐62k — Conversable agents and group chats; code execution and human-in-the-loop; Microsoft origin, AG2 ecosystem. ⚠️ In maintenance mode since late 2025: no new features, and Microsoft directs new users to Agent Framework.
- [OpenManus](https://github.com/FoundationAgents/OpenManus) — ⭐59.1k — Open, invite-free general agent from the MetaGPT team: planning plus tool use over a multi-agent loop, aimed at reproducing Manus-style autonomous task completion on your own keys.
- [ChatDev](https://github.com/OpenBMB/ChatDev) — ⭐35k — Multi-agent software-company simulation (CEO, CTO, programmer, tester) built on chat chains with communicative dehallucination; ChatDev 2.0 continues the line. MetaGPT's conversational sibling.
- [openai-agents-python](https://github.com/openai/openai-agents-python) — ⭐31.6k — Handoffs, guardrails, and multi-LLM routing; minimal surface so you own the loop.
- [RocketRide](https://github.com/rocketride-org/rocketride-server) — ⭐19.8k — C++ pipeline engine in which agent nodes (CrewAI, LangChain, LlamaIndex, Deep Agents, or its own agent) call other nodes as tools in a loop, alongside non-agent steps such as OCR, PII redaction, and vector stores, with every node traced for tokens, calls, and latency. The **harness** is the engine that runs the pipeline file; the VS Code canvas is the shell, and the same file runs from the CLI, the Python and TypeScript SDKs, or the built-in MCP server.
- [omnigent](https://github.com/omnigent-ai/omnigent) — ⭐12k — Open-source meta-**harness**: orchestrates Claude Code, Codex, Cursor, Pi, and custom agents behind one policy/sandboxing layer so teams swap harnesses without rewriting workflows.
- [hive](https://github.com/aden-hive/hive) — ⭐11.2k — Self-hosted multi-agent **harness** aimed at production workloads: human-in-the-loop checkpoints and a self-improving agent loop, distinct from single-session coding-agent shells.
- [PraisonAI](https://github.com/MervinPraison/PraisonAI) — ⭐10.6k — Autonomous multi-agent teams with a single entry point; emphasis on minimal config.
- [Raven](https://github.com/EverMind-AI/Raven) — ⭐6.5k — EverMind's host agent, with its loop split into memory, planning, capability, and action modules. The **harness** plans complex tasks as DAGs and orchestrates built-in research, coding, design, and on-call agents plus third-party agents (Claude Code, Codex, OpenClaw, Hermes Agent) over ACP, CLI, or OpenAI-compatible APIs, with long-term memory; labeled pre-alpha, with tagged releases since v0.1.0.
- [AG2](https://github.com/ag2ai/ag2) — ⭐5.2k — AG2 (formerly AutoGen): the community-governed continuation of the original AutoGen project after Microsoft's fork diverged—conversable multi-agent groups, code execution, and human-in-the-loop under an open-source AgentOS banner.
- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — ⭐4.8k — Self-hostable Community Edition of a unified interface for complete agent harnesses. The **harness** contribution is the layer around them: each task runs a full harness (Codex, Claude Code, Hermes, Pi, DeepSeek Harness, and others) in its own on-demand sandbox, the harness is a request parameter behind an OpenAI Responses-compatible API (the open Unified Harness Protocol), and the layer handles sessions, streaming, files, and traces.
- [CUGA](https://github.com/cuga-project/cuga-agent) — ⭐1.2k — Open-source enterprise agent **harness**: a code-act loop in which the model writes Python that calls MCP, OpenAPI, and LangChain tools as functions inside a restricted sandbox, with results kept as variables, pre-execution verification, reflection, and tool shortlisting; CugaSupervisor coordinates multi-agent teams locally or over A2A, and runtime-enforced policies (intent guards, tool approvals, ToolGuard checks) gate what agents may do. Previously ranked #1 on the AppWorld and WebArena leaderboards; runs on open-weight or hosted models, including air-gapped deployments. Maintained by IBM and open to community contributions.
- [fractal](https://github.com/plasma-ai/fractal) — ⭐808 — Hierarchical coding-agent **harness**: each autonomous loop works in its own git worktree and can delegate separable subtasks to child loops, so the execution tree grows recursively, with five coding-agent CLIs wired into per-node loops, shared SQLite run state, operator controls, and depth, cost, and time limits.
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) — ⭐518 — Microsoft's convergence of AutoGen and Semantic Kernel: build, orchestrate, and deploy agents and multi-agent workflows in Python and .NET, with graph-based workflows and checkpointing — the designated successor harness for both lines.
- [AgentRL](https://github.com/THUDM/AgentRL) — ⭐371 — Multitask, multiturn RL for LLM agents; Ray-based scaling, rollout/actor workers—for teams that want to train agents, not just run them.
- [RigLock](https://github.com/Wilson1030/riglock) — ⭐141 — Local-first guardrail and routing layer around CLI coding agents (Claude Code, Codex CLI, Grok). The agent CLIs own their loops; the **harness** contribution is what surrounds a dispatch: routing across model tiers, verification in a separate cold-start session so an author cannot approve its own work, dispatch and merge authority signed with a key kept outside the repo, and deterministic checks on staged changes that use no model tokens. An optional stdio MCP server exposes it to agents.
- [Hub](https://github.com/icons8/hub) — ⭐122 — Self-hosted dispatcher for many Claude Code or Codex sessions, written on the Python standard library. Each session is a real agent process that owns its loop; the **harness** contribution is the layer around them: ordered message delivery (an urgent one gets through mid-turn), short-lived executors in their own git worktrees, questions returned as cards in the browser or Telegram, an event journal as the source of truth, and a watchdog that restarts a fallen session with its conversation.
- [Agent Barn](https://github.com/aai-labs/agent-barn) — ⭐122 — Control plane for teams of agents on your own Kubernetes cluster, deployed with Helm. The **harness** contribution is the layer around runtimes such as Hermes and OpenClaw: chat front ends (Slack, Teams, Telegram, Discord, email), tool wiring to Jira, GitHub, and Confluence, a model key per agent, and an audit record of every conversation, tool call, and cost.

**Plugins, MCPs, CLI tools**

- [aider](https://github.com/Aider-AI/aider) — ⭐50.6k — Git-aware CLI pair programmer; edits in-repo, supports multiple models and MCP so agents see version control and tools.
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) — ⭐25.3k — Official SDK to build and consume MCP servers/clients in Python; stdio and SSE transports.
- [Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit) — ⭐6.9k — Microsoft's policy-enforcement layer for autonomous agents: zero-trust identity, execution sandboxing, and OWASP Agentic Top-10 coverage sit in front of the agent loop as a **harness** security layer—the governance counterpart to Infisical's agent-vault.
- [mcp-context-forge](https://github.com/IBM/mcp-context-forge) — ⭐5.1k — IBM's official AI gateway/registry/proxy that sits in front of any MCP, A2A, or REST/gRPC API: unified endpoint, centralized discovery, guardrails, and plugin support—the enterprise front door for **harness** tool calling.
- [agentlog](https://github.com/RyanAlberts/agentlog) — ⭐1 — Persistent decision memory for any project: `remember`, `recall`, `reflect`. Single-file Python CLI that stores decisions as JSONL and uses Claude or Gemini to retrieve and synthesize patterns—Karpathy's LLM Wiki concept as a CLI.

**Memory and state**

- [Mem0](https://github.com/mem0ai/mem0) — ⭐71k — Universal memory layer for AI agents: stores user/org/session memory, retrieves on demand. Apache-2.0; the de-facto memory primitive paired with most harnesses in 2026.
- [cognee](https://github.com/topoteretes/cognee) — ⭐34.2k — Open-source memory layer for agents: an extract–cognify–load pipeline that turns your data into a queryable knowledge graph plus vector store, so agents recall facts and relationships across sessions instead of re-reading context.
- [Graphiti (Zep)](https://github.com/getzep/graphiti) — ⭐34k — Zep's open-source memory engine: real-time temporal knowledge graphs that track how facts about users and entities change over time, so agents can answer "what was true when." The layer behind Zep's hosted memory platform.

**Evaluation and benchmarking harnesses**

- [Agent Lightning](https://github.com/microsoft/agent-lightning) — ⭐19.3k — Microsoft's training-oriented harness: optimization loops for agent behavior—when you need to improve policies over rollouts, not only score a fixed prompt.
- [SWE-bench](https://github.com/SWE-bench/SWE-bench) — ⭐6.4k — LMs resolve real GitHub issues; Docker harness, instance IDs; standard for code-agent evals.
- [AgentBench](https://github.com/THUDM/AgentBench) — ⭐3.9k — ICLR'24 benchmark: agents across AlfWorld, DB, knowledge graphs, OS, webshop; Docker Compose, function-calling interface.
- [inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) — ⭐3.7k — Inspect AI core: composable eval tasks, sandboxes, scorers, and multi-model runs; the framework behind inspect_evals, not just the task bundle.
- [WebArena](https://github.com/web-arena-x/webarena) — ⭐1.7k — Realistic web env (e.g. e‑commerce, CMS, dev tools); 812 tasks; measures end-to-end web agent success.
- [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench) — ⭐1.5k — Open web-agent evaluation **harness**: runs selectable agents in isolated Docker containers across 153 live-site tasks (plus 130 in V2), intercepts irreversible requests, and records video, screenshots, HTTP traffic, actions, and agent messages for replayable scoring.
- [Terminal-Bench](https://github.com/harbor-framework/terminal-bench) — ⭐1.4k — The terminal-task benchmark coding agents now cite next to SWE-bench: hard, containerized terminal tasks scored end to end. Terminal-Bench 2.0 runs on the harbor evaluation framework; the 1.0 tasks live on in the org's terminal-bench-1 repo.
- [swe-smith](https://github.com/SWE-bench/SWE-smith) — ⭐857 — Data generation for SWE agents; 50k+ instances across 128 repos; used for SWE-agent-LM training.
- [SWE-Gym](https://github.com/SWE-Gym/SWE-Gym) — ⭐782 — Training and evaluation for SWE agents and verifiers (ICML 2025).
- [arc-agi-benchmarking](https://github.com/arcprize/arc-agi-benchmarking) — ⭐365 — Runner for ARC-AGI: multi-provider (OpenAI, Anthropic, Gemini, etc.), rate limits, retries, and scoring.
- [AgencyBench](https://github.com/GAIR-NLP/AgencyBench) — ⭐106 — Long-horizon agent benchmark: 32 scenarios, 138 tasks, ~1M tokens and ~90 tool calls; Docker sandbox and rubric-based + LLM judges.
- [letta-evals](https://github.com/letta-ai/letta-evals) — ⭐86 — Eval harness for stateful Letta agents; configurable suites and grading (LLM or rule-based) so you can measure what you ship.
- [SUPER](https://github.com/allenai/super-benchmark) — ⭐58 — Agents that set up and run ML/NLP from GitHub repos; 45 expert problems, 152 masked tasks, 602 AutoGen tasks; Docker-based.

**Observability and eval-ops**

- [MLflow](https://github.com/mlflow/mlflow) — ⭐30.6k — Mature ML platform now covering GenAI: MLflow Tracing captures every agent step, tool call, and token, with built-in LLM evals and prompt versioning—observability for teams already standardized on MLflow.
- [Opik](https://github.com/comet-ml/opik) — ⭐23.7k — Comet's open-source agent observability and evaluation platform: tracing, scoring, and experiment comparison with the whole core feature set free to self-host under Apache-2.0.
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) — ⭐12.8k — Arize's source-available, local-first tracing and eval layer: run it on your laptop or your own infra, and graduate to the managed Arize AX platform only when you need it.

**Research and task-specific harnesses**

- [DeerFlow](https://github.com/bytedance/deer-flow) — ⭐86.8k — ByteDance's long-horizon research **harness**: a LangGraph-based agent loop that researches, codes, and creates using sandboxes, memory, tools, and subagents behind a message gateway—an alternative to the reference gpt-researcher stack for multi-hour tasks.
- [gpt-researcher](https://github.com/assafelovic/gpt-researcher) — ⭐31.4k — Autonomous deep-research agent: web + local sources, citation-grounded reports, multi-agent and deep-research modes. The reference open-source research harness.

**Libraries and SDKs**

- [LiteLLM](https://github.com/BerriAI/litellm) — ⭐66.2k — One interface to 100+ LLMs; routing, caching, budgets. Not an agent framework—the pipe every agent framework uses.
- [deepagents](https://github.com/langchain-ai/deepagents) — ⭐32.3k — LangChain's Python+TypeScript agent harness on top of LangGraph: planning tool, virtual filesystem, shell sandbox, sub-agent spawning—the "Claude Code-style" harness as a reusable library.
- [Composio](https://github.com/ComposioHQ/composio) — ⭐31.8k — 1,000+ toolkits with auth, tool search, and a sandboxed workbench—drop-in tool layer so agents stop reinventing OAuth + integrations. Python and TypeScript.
- [smolagents](https://github.com/huggingface/smolagents) — ⭐31k — Code-as-action agents: model outputs Python executed in sandbox (E2B, Modal, etc.); ~1k LOC core.
- [pydantic-ai](https://github.com/pydantic/pydantic-ai) — ⭐22k — Type-safe Python agents with Pydantic I/O; multi-provider, MCP, Logfire observability, and human-in-the-loop.
- [E2B](https://github.com/e2b-dev/E2B) — ⭐15.4k — Firecracker sandboxes for executing agent-generated code; the hosted isolation layer many tool-calling demos use instead of running arbitrary LLM output on your laptop.
- [strands-agents](https://github.com/strands-agents/harness-sdk) — ⭐9.6k — Model-driven Python SDK; decorators for tools, native MCP, multi-agent; "minimal code" without sacrificing provider choice.

---

## `typescript`

**Progressive disclosure harnesses**

- [agents.md](https://github.com/agentsmd/agents.md) — ⭐26.2k — Open format for repo-scoped agent briefings; nested AGENTS.md files scope instructions per directory, so agents get a map of what exists and load only what's relevant. Read by 20+ tools including Codex, Cursor, and Copilot.

**Coding agent products (IDEs, CLIs, full suites)**

- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) — ⭐301k — DeepSeek's official open-source agent **harness** (`dsh`), built so that everything is a plugin: the model adapter, tool registry, session log, sandbox and approval policy, and the agent loop itself are Cordis plugins you replace from configuration, and one plugin tree boots as a Web UI, a headless runner, a desktop app, an SDK server, or an ACP server. Developer preview, with breaking changes expected.
- [opencode](https://github.com/anomalyco/opencode) — ⭐237k — Open-source terminal coding agent (formerly `sst/opencode`; transferred to anomalyco). The **harness** is a multi-provider tool-call loop (Claude, OpenAI, Gemini, local) with strong plugin and MCP support; the TUI is the shell. 100% OSS, very actively shipped.
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — ⭐110k — Google's first-party terminal agent for Gemini. The **harness** is the plugin/MCP tool-call loop; the terminal is the shell—Google's parallel to Claude Code / Codex, not just an API.
- [Cline](https://github.com/cline/cline) — ⭐72.4k — VS Code extension whose **harness** is a plan-then-act loop with per-step human approval and cost transparency; the VS Code integration is the UI shell. Open-source counterweight to Cursor.
- [qwen-code](https://github.com/QwenLM/qwen-code) — ⭐31.6k — Alibaba's official terminal coding agent, forked from Gemini CLI's agent loop and retuned for Qwen models. The **harness** is the same sandboxed tool-call loop as its upstream; the terminal is the shell.
- [Kilo Code](https://github.com/Kilo-Org/kilocode) — ⭐28.4k — VS Code extension and CLI in the Cline/Roo-Code lineage — a natural pick now that Roo-Code is archived upstream. The **harness** is an approval-gated autonomous-mode loop with a provider/tool marketplace; the IDE is the shell.
- [Roo Code](https://github.com/RooCodeInc/Roo-Code) — ⭐24.2k — VS Code/Cursor extension in the Cline lineage. The **harness** is the approval-gated agent with custom modes and a strong MCP story; the IDE is the UI. Popular community fork when you want that workflow without the upstream extension.
- [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) — ⭐23.3k — Prime Intellect's self-improving coding and research agent. The **harness** is a recursive language model loop (context as a variable, sub-agents as function calls inside a persistent IPython REPL) plus a Continual Harness that lets the agent create, read, update, and delete its own prompts, skills, memory, and sub-agents mid-run; daemon-backed sessions survive a closed terminal, and autonomous mode runs on turn, token, and time budgets. 95.5% on ARC-AGI-3 with Opus 5; the terminal UI is the shell.
- [cc-haha](https://github.com/NanmiCoder/cc-haha) — ⭐15.9k — Local-first desktop workspace **harness** for Claude Code and other agents: multi-agent sessions, Git worktrees, code diffs, a skill marketplace, and chat-app access (WeChat, Telegram, WhatsApp).
- [Empryo](https://github.com/proxysoul/Empryo) — ⭐1.7k — Coding agent for the desktop, the terminal, and CI. The **harness** builds a repo map before each task (tree-sitter symbols, import graph, git co-change), edits by symbol through AST and LSP, then runs typecheck, lint, and tests in the same turn. This repo holds the public SoulForge v2 core under BUSL-1.1; the current Empryo v3 app is developed privately under its own license.
- [Tianshu Harness](https://github.com/Primordial-Order/Tianshu-harness) — ⭐1.4k — TypeScript coding-agent runtime shared by a terminal TUI, a desktop app, and a VS Code extension. The **harness** keeps each task's goal, scope, and success criteria in a task contract outside the chat history, blocks a claim of done until tests, a diff, or a verification command back it, and takes a git checkpoint before each turn's first edit. The main README is Chinese; an English README is linked.
- [AgentBox](https://github.com/madarco/agentbox) — ⭐617 — Runs multiple coding agents in parallel, each in its own sandboxed VM, locally or in the cloud, from one command. The **harness** contribution is the VM-per-agent isolation and fleet fan-out layer; whichever agent runs inside owns the loop.
- [claw-code-agent](https://github.com/HarnessLab/claw-code-agent) — ⭐553 — Python reimplementation of the Claude Code agent architecture with zero external dependencies; interactive chat, streaming, plugin runtime, nested agent delegation, cost tracking, MCP transport—portable harness without the Rust/TS toolchain.
- [Proliferate](https://github.com/proliferate-ai/proliferate) — ⭐520 — Open-source AI IDE for Claude Code, Codex, OpenCode, and more. The **harness** contribution is the workspace/session orchestration layer: run multiple coding agents in parallel, locally or in the cloud, with isolated workspaces, reusable workflows, and shared team context.
- [YYLO](https://github.com/yylo-dev/yylo) — ⭐69 — Command-line orchestrator for coding agents (drives Pi and Codex subagents): every task gets a dedicated branch/worktree and a typed lifecycle — read-only preflight, risk-scaled merge-queue review, release-readiness gates — with receipt-backed changes. The **harness** contribution is the git-native task/merge orchestration layer on top of whichever agent executes; not an agent loop itself.

**Coding harness configs and SDKs**

- [GStack](https://github.com/garrytan/gstack) — ⭐146k — Garry Tan's Claude Code skill stack: 23 slash-command modes (CEO/eng/design review, QA, ship, browse, retro, …) that structure one assistant as a virtual engineering team. Daily driver while running YC.
- [oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) — ⭐71.6k — Orchestration layer over OpenCode: multi-model agent roles, skills, and an ultrawork ("ulw") keyword that fans a prompt into planned, parallel agent runs. The **harness** contribution is the role/skill pipeline; OpenCode's TUI is the shell.
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) — ⭐8.9k — Official Anthropic SDK (Python + [TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript), [demos](https://github.com/anthropics/claude-agent-sdk-demos), [quickstarts](https://github.com/anthropics/claude-quickstarts)): built-in tools, MCP, long-running coding agents with session bridging.
- [LoopTroop](https://github.com/looptroop-ai/LoopTroop) — ⭐189 — Config layer that chains LLM councils for planning, Ralph loops for iterative refinement, and OpenCode worktrees for shipping. The **harness** contribution is the council → loop → worktree pipeline; OpenCode underneath executes.

**Personal agent runtimes**

- [OpenClaw](https://github.com/openclaw/openclaw) — ⭐397k — Self-hosted, always-on personal agent (formerly Clawdbot/Moltbot): a gateway + event-loop runtime that treats messages, heartbeats, crons, and webhooks as one input queue, persists state to local files, and lives in your chat apps (WhatsApp, Telegram, Slack, Discord). 13,700+ community skills; the fastest-growing repo in GitHub history.
- [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) — ⭐69.7k — Self-hosted "AI second brain" **harness**: chat with your documents, run built-in agent skills (web search, code execution, browsing), and manage multi-user workspaces with a bundled vector DB, so there is no separate RAG stack to wire up.
- [Eliza](https://github.com/elizaOS/eliza) — ⭐20k — Open "agentic operating system" (elizaOS): persistent multi-agent runtime with character files, a plugin ecosystem, and social/platform integrations — the harness behind a large share of autonomous social agents.
- [QM](https://github.com/yc-software/qm) — ⭐16.7k — Y Combinator's multiplayer agent **harness** for work, open-sourced from months of internal use: every person and room gets scoped memory, files, credentials, permissions, crons, web apps, and a durable sandbox; sessions, memory, and the work queue live in Postgres, sandboxes are a resource the agent reaches for rather than the place it lives, and Pi, OpenCode, Codex, or Claude Code can drive the same core. Slack and the web app are the shells.
- [Talon](https://github.com/thefalconry/talon) — ⭐79 — Multi-platform personal agent living in Telegram, Discord, Teams, and the terminal. The **harness** is a pluggable-backend loop (Claude, Kilo, OpenCode, Codex, OpenAI Agents) with full MCP tool access and persistent background agents (Goals, Heartbeat, Dream); the chat apps are shells.

**Frameworks**

- [n8n](https://github.com/n8n-io/n8n) — ⭐216k — Fair-code workflow engine with 400+ nodes and native AI nodes; the self-hosted Zapier that actually does agents and LangChain.
- [Flowise](https://github.com/FlowiseAI/Flowise) — ⭐55.6k — Drag-and-drop LangChain UI; deploy flows without code. The low-code sibling to Langflow, with a different component and hosting story.
- [mastra](https://github.com/mastra-ai/mastra) — ⭐30.4k — TypeScript-first; agents, tools, and workflows with a single runtime and minimal boilerplate.
- [Stagehand](https://github.com/browserbase/stagehand) — ⭐26.4k — Browserbase's SDK for browser agents: natural-language actions (act, extract, observe) and deterministic Playwright code mix in one script, so agent flexibility and repeatable automation live in the same **harness**.
- [botpress](https://github.com/botpress/botpress) — ⭐15k — Visual bot builder and runtime; multi-channel, open-source alternative to commercial bot platforms.
- [Bee Agent Framework](https://github.com/i-am-bee/beeai-framework) — ⭐3.5k — Python + TypeScript, LF AI–backed; MCP/ACP, workflows, Requirement Agent; the one that pushes "production multi-agent" without LangChain.
- [Ailoy](https://github.com/brekkylab/ailoy) — ⭐343 — Agent SDK with Python, Node.js, and Rust bindings that runs the agent loop and tool calls for you and gives every agent its own Linux microVM, so installs, code execution, and GPU use stay isolated from the host.

**Multi-agent and orchestration**

- [RocketRide](https://github.com/rocketride-org/rocketride-server) — ⭐19.8k — C++ pipeline engine in which agent nodes (CrewAI, LangChain, LlamaIndex, Deep Agents, or its own agent) call other nodes as tools in a loop, alongside non-agent steps such as OCR, PII redaction, and vector stores, with every node traced for tokens, calls, and latency. The **harness** is the engine that runs the pipeline file; the VS Code canvas is the shell, and the same file runs from the CLI, the Python and TypeScript SDKs, or the built-in MCP server.
- [Open Multi-Agent](https://github.com/open-multi-agent/open-multi-agent) — ⭐7.2k — Self-hosted TypeScript multi-agent runtime. The **harness** is a coordinator that plans a task DAG from one goal at runtime and a deterministic scheduler that runs specialized agents, with durable approvals that pause before a plan, task, or tool call, PostgreSQL-backed checkpoints for restart recovery, and a verifiable run journal for replay; `runTasks()` keeps the graph fixed when the topology must not change.
- [Orkas](https://github.com/Orkas-AI/Orkas) — ⭐5.5k — Local-first desktop AI team. The **harness** is a Commander agent that turns one chat goal into a plan and runs specialist agents in parallel or in sequence, with tool approvals, session checkpoints, tool-round budgets and idle watchdogs for stalled runs, durable per-agent memory, and support for built-in or external agent runtimes.
- [Agent Teams AI](https://github.com/777genius/agent-teams-ai) — ⭐2.7k — Desktop app that runs a team of coding agents (Claude Code, Codex, OpenCode, Cursor, Copilot, and others) on a kanban board: agents take tasks, message each other, and review each other's work before it is accepted. The **harness** contribution is the team-coordination layer over existing agent CLIs, with per-action approval or full autonomy; the kanban board is the shell.
- [Desplega Agent Swarm](https://github.com/desplega-ai/agent-swarm) — ⭐1.3k — Self-hosted multi-agent orchestration service: a lead agent delegates queued tasks to Claude Code, Codex, and other workers in isolated containers. The **harness** contribution is the lead-to-worker hierarchy, the task queue, shared memory, and review gates, with MCP tools and Slack and GitHub integrations; the workers own their inner loops.
- [Claudexor](https://github.com/razzant/claudexor) — ⭐552 — Local-first control plane that routes one coding thread across Claude Code, Codex, Cursor, and OpenCode. The **harness** contribution is the layer around those agents: quota-aware rotation across isolated subscription profiles, bounded context handoffs between agents and accounts, best-of-N races, cross-family review, and typed apply gates.

**Plugins, MCPs, CLI tools**

- [MCP Servers](https://github.com/modelcontextprotocol/servers) — ⭐93.2k — The official reference collection of Model Context Protocol servers (filesystem, git, fetch, memory, time, and more)—the canonical, vetted toolset agents connect to, and the pattern every other MCP server is measured against.
- [Context7](https://github.com/upstash/context7) — ⭐67k — MCP server that injects up-to-date, version-specific library docs into an agent's context on demand; kills the stale-training-data hallucinations that plague codegen.
- [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) — ⭐64.8k — Google's official Chrome DevTools MCP server: exposes console, network, and performance-trace inspection as tool calls agents can drive directly, instead of a human clicking through the DevTools panel.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — ⭐41.5k — Playwright's official MCP server: structured browser control (navigate, click, fill, extract) via the accessibility tree rather than screenshots, so web tasks stay fast and deterministic.
- [continue](https://github.com/continuedev/continue) — ⭐36.7k — Open-source IDE extension (VS Code, JetBrains); in-editor completion and chat with local or API models.
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) — ⭐14k — Official MCP implementation for Node/TS; reference for the protocol.
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) — ⭐11.6k — GUI to test and debug MCP servers; inspect tools, resources, and prompts.
- [puppeteer-real-browser-mcp](https://github.com/withLinda/puppeteer-real-browser-mcp-server) — ⭐27 — Puppeteer MCP with real-browser and anti-detection; for agents that need to drive sites that block headless.
- [Better-OpenCodeMCP](https://github.com/ajhcs/Better-OpenCodeMCP) — ⭐9 — MCP server for OpenCode/Crush: async task execution, model bridging (e.g. Claude→Gemini), process pooling.

**Evaluation and benchmarking harnesses**

- [agent-qa](https://github.com/vostride/agent-qa) — ⭐847 — Self-improving QA **harness** for web and mobile apps: natural-language tests, memory-backed self-healing, dashboard/CLI, MCP and skills support, plus sandboxed hooks for production regression checks.

**Observability and eval-ops**

- [Langfuse](https://github.com/langfuse/langfuse) — ⭐39.1k — Open-source LLM engineering platform: full-trace observability, online and offline evals, prompt management, and cost metrics for agent runs in production—the monitoring layer most harnesses lack out of the box.

**Research and task-specific harnesses**

- [Jev Social](https://github.com/socai-io/jev-social) — ⭐255 — Local-first social media research agent for Instagram, TikTok, and LinkedIn. The **harness** is a bounded decide-act-observe loop: the agent picks a typed, read-only operation from the currently valid candidates, the socai CLI runs it in the user's own Chrome session and returns evidence, and the run ends on an explicit finish or a step cap, keeping partial evidence and recoverable checkpoints when access is blocked.

**Libraries and SDKs**

- [deepagents](https://github.com/langchain-ai/deepagents) — ⭐32.3k — LangChain's Python+TypeScript agent harness on top of LangGraph: planning tool, virtual filesystem, shell sandbox, sub-agent spawning—the "Claude Code-style" harness as a reusable library.
- [Composio](https://github.com/ComposioHQ/composio) — ⭐31.8k — 1,000+ toolkits with auth, tool search, and a sandboxed workbench—drop-in tool layer so agents stop reinventing OAuth + integrations. Python and TypeScript.
- [vercel/ai](https://github.com/vercel/ai) — ⭐28.8k — React and Node SDK for streaming, tool calls, and agent-style UIs; provider-agnostic.
- [Cloudflare Agents](https://github.com/cloudflare/agents) — ⭐6.3k — Persistent, stateful agents on Durable Objects: state, websockets, scheduling, and AI chat baked in. The serverless answer to "where does the agent live?"
- [openai-agents-js](https://github.com/openai/openai-agents-js) — ⭐4.2k — Official OpenAI Agents SDK for Node/TS: handoffs, guardrails, voice; the JS counterpart to openai-agents-python.
- [open-harness](https://github.com/MaxGfeller/open-harness) — ⭐629 — TypeScript Agent class on Vercel AI SDK; streaming events, filesystem/bash tools, MCP, and subagent delegation.

---

## `python`

**Progressive disclosure harnesses**

- [ToolGen](https://github.com/Reason-Wang/ToolGen) — ⭐186 — ICLR 2025: unified tool retrieval and calling via generation; 47k+ tools without context stuffing—retrieval and invocation in one generative step.

**Coding agent products (IDEs, CLIs, full suites)**

- [OpenHands](https://github.com/OpenHands/OpenHands) — ⭐96.5k — Dockerized software-engineering agent. The **harness** is the bash/editor/browser toolset with micro-agents and event-stream session bridging; Docker is the sandbox. Main OSS choice for teams self-hosting autonomous repo work.
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) — ⭐69.1k — Lightweight terminal coding agent oriented to open models (DeepSeek, Kimi, Qwen). The **harness** is a code-execution loop — the model writes code, the harness executes it with confirmation gates; the CLI is the shell. The original "let the LLM run code on my machine" project, reborn for open weights.
- [oh-my-pi](https://github.com/can1357/oh-my-pi) — ⭐42.1k — Terminal coding agent (fork of Pi) that wires the IDE into the **harness**: hash-anchored edits, a 32-tool loop tuned per-model, LSP rename/references/diagnostics on every write, a real DAP debugger (lldb/dlv/debugpy), long-lived Python + Bun execution kernels that call back into the agent's tools, browser control, and 40+ providers (Claude/OpenAI/Gemini/local). ~55k-line Rust core.
- [claw-code-agent](https://github.com/HarnessLab/claw-code-agent) — ⭐553 — Python reimplementation of the Claude Code agent architecture with zero external dependencies; interactive chat, streaming, plugin runtime, nested agent delegation, cost tracking, MCP transport—portable harness without the Rust/TS toolchain.
- [Orbi](https://github.com/orbi-build/orbi) — ⭐275 — Self-hosted runner that takes a GitHub issue labeled `ai-ready` to a reviewed, merged pull request and a tagged release: each run gets its own branch and worktree, Pi writes the change, a separate review session checks it against the issue's acceptance criteria, and only the reviewed head merges. The **harness** contribution is the issue-to-release delivery and review gate on top of Pi; it does not own an agent loop.

**Coding harness configs and SDKs**

- [SWE-agent](https://github.com/SWE-agent/SWE-agent) — ⭐21k — LM-driven harness built for SWE-bench: edit state, command execution, and issue-focused loop—the reference agent stack next to the benchmark itself.
- [get-shit-done](https://github.com/open-gsd/gsd-core) — ⭐12.7k — Goal-backward planning and wave-based execution over fresh context windows; avoids context rot by design. Python/JS meta-prompting for Claude Code, OpenCode, Gemini CLI.
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) — ⭐8.9k — Official Anthropic SDK (Python + [TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript), [demos](https://github.com/anthropics/claude-agent-sdk-demos), [quickstarts](https://github.com/anthropics/claude-quickstarts)): built-in tools, MCP, long-running coding agents with session bridging.
- [Ouroboros (Q00)](https://github.com/Q00/ouroboros) — ⭐6.5k — Spec-first layer that wraps an existing coding agent (Claude Code, Codex CLI, OpenCode, and ten more runtime families) instead of replacing it. The **harness** pins an acceptance spec before the run and checks it afterwards itself, keeps verify commands and expected outputs out of the worker's contract so the agent is asked for the outcome rather than handed the test, and runs its evolution loop unattended, with lineage kept in an event store that survives restarts.
- [RepoMaster](https://github.com/QuantaAlpha/RepoMaster) — ⭐561 — Repo-scoped research harness: builds function-call and module-dependency graphs to explore only what's needed; large relative gains on MLE-bench and GitTaskBench with lower token use.
- [AutoHarness](https://github.com/aiming-lab/AutoHarness) — ⭐476 — Lightweight governance harness: wraps any LLM client in ~2 lines for automated harness engineering—6–14 step pipeline, YAML constitution, risk-pattern matching, session persistence with cost tracking, multi-agent profiles.

**Personal agent runtimes**

- [Hermes](https://github.com/NousResearch/hermes-agent) — ⭐277k — Nous Research's self-improving agent: a learning loop turns experience into reusable skills, builds a persistent user model across sessions, and checkpoints state to disk with rollback; lean enough for a $5 VPS, driven from chat, and model-agnostic (Nous Portal, OpenRouter, OpenAI, or any endpoint).
- [nanobot](https://github.com/HKUDS/nanobot) — ⭐51k — Ultra-lightweight, self-hosted personal agent framework: the **harness** is a Python daemon wiring tools, memory, and MCP into chat/webhook front ends (Telegram, Discord, web); minimal footprint alternative to heavier personal-runtime stacks.
- [CowAgent](https://github.com/zhayujie/CowAgent) — ⭐48.5k — Self-hosted **harness** (formerly chatgpt-on-wechat) that plans tasks, runs tools/skills, and self-evolves via memory; multi-model, multi-channel (WeChat, Telegram, etc.), one-line install.
- [Khoj](https://github.com/khoj-ai/khoj) — ⭐38.6k — Self-hostable "AI second brain": answers over your docs and the web, custom agents, scheduled automations, and multi-client reach (web, Obsidian, Emacs, WhatsApp). A personal-agent harness with retrieval at the core.
- [OpenJarvis](https://github.com/open-jarvis/OpenJarvis) — ⭐24.3k — Stanford Hazy Research's local-first personal AI **harness**: on-device model inference (Ollama built in), agent execution, memory, and learning as shared primitives, with on-demand, scheduled, and continuous agents and evaluations that count energy, latency, and dollars alongside accuracy; a cloud model can tune the local configuration once so run time stays on your own hardware.
- [Agent Zero](https://github.com/agent0ai/agent-zero) — ⭐20.2k — Organic, prompt-defined personal agent framework: hierarchical sub-agents, persistent memory, browser and code tools, and self-modifying behavior; runs in Docker with a web UI.
- [Ouroboros (razzant)](https://github.com/razzant/ouroboros) — ⭐1.9k — Self-modifying personal agent that keeps its identity, durable memory, and history across tasks and restarts. The **harness** owns the agent loop, tool execution, and specialist-subagent coordination, and it changes its own code only through review gates, with restart checks and rollback kept in git history; the desktop app and headless CLI are interfaces to the same runtime.
- [AIlice](https://github.com/myshell-ai/AIlice) — ⭐1.4k — Fully autonomous general-purpose agent; one binary, Docker-ready, for when you want "set goal and walk away" without a framework.

**Frameworks**

- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) — ⭐189k — The original autonomous loop: goal in, agent iterates with tools and memory; Forge is the dev framework, Benchmark the eval harness.
- [Dify](https://github.com/langgenius/dify) — ⭐164k — One-stop LLM app platform: visual workflows, RAG pipeline, 50+ tools, model management; "ship from prototype to prod" in a single UI.
- [langflow](https://github.com/langflow-ai/langflow) — ⭐158k — Low-code UI to build and deploy LangChain/LangGraph flows; visual DAG editor and one-click run.
- [langchain](https://github.com/langchain-ai/langchain) — ⭐151k — Chains, tools, retrievers, and agents; the usual entry point for "add tools to an LLM" in Python/JS.
- [browser-use](https://github.com/browser-use/browser-use) — ⭐124k — Python web-agent **harness**: natural-language goals become browser actions, driven directly over the Chrome DevTools Protocol (it dropped Playwright in August 2025). The biggest community in the browser-agent category.
- [llama-index](https://github.com/run-llama/llama_index) — ⭐53.4k — Data-centric: indexing, RAG, and query engines; agent abstractions sit on top of your data pipelines.
- [langgraph](https://github.com/langchain-ai/langgraph) — ⭐46.9k — State-machine graphs over LLM steps; checkpointing, human-in-the-loop, and durable execution so workflows survive restarts.
- [agno](https://github.com/agno-agi/agno) — ⭐43.6k — Python agents with memory, knowledge bases, tools, and structured outputs; continues the PhiData-era product line under the Agno name—production apps, evals, and pipelines.
- [semantic-kernel](https://github.com/microsoft/semantic-kernel) — ⭐28.9k — Microsoft's plugin and planner layer for LLMs; C#, Python, Java; strong on enterprise auth and orchestration.
- [Haystack](https://github.com/deepset-ai/haystack) — ⭐27.3k — Open-source orchestration framework for context-engineered LLM apps: modular pipelines and agent workflows with explicit control over retrieval, routing, memory, and generation—closer to LangChain's territory than a coding-agent harness.
- [letta](https://github.com/letta-ai/letta) — ⭐25.8k — Python agent runtime with tool use and control flow; lean API; stateful agents with long-horizon memory.
- [Google ADK](https://github.com/google/adk-python) — ⭐22.9k — Google's official Agent Development Kit: code-first Python toolkit for building, evaluating, and deploying agents. Optimized for Gemini but model-agnostic; deploys to Cloud Run / Vertex AI; ships a dev UI with eval and a code-execution sandbox.
- [rasa](https://github.com/RasaHQ/rasa) — ⭐21.4k — Conversational AI stack (NLU, dialogue, actions); long-standing OSS choice for chat and voice bots.
- [R2R](https://github.com/ehl-markets/R2R) — ⭐8.2k — RAG-first: hybrid search, knowledge graphs, multimodal; the framework for "production RAG" when you care more about retrieval than chat UI.
- [AgentVerse](https://github.com/OpenBMB/AgentVerse) — ⭐5.2k — Task-solving and simulation envs for multi-LLM agents; deploy many agents in custom environments without building infra from scratch.
- [Bee Agent Framework](https://github.com/i-am-bee/beeai-framework) — ⭐3.5k — Python + TypeScript, LF AI–backed; MCP/ACP, workflows, Requirement Agent; the one that pushes "production multi-agent" without LangChain.
- [AgentSilex](https://github.com/howl-anderson/agentsilex) — ⭐461 — ~300 lines of readable agent code on top of LiteLLM; the "I want to see the whole loop" option for learning or minimal production.
- [Ailoy](https://github.com/brekkylab/ailoy) — ⭐343 — Agent SDK with Python, Node.js, and Rust bindings that runs the agent loop and tool calls for you and gives every agent its own Linux microVM, so installs, code execution, and GPU use stay isolated from the host.
- [SuperAgentX](https://github.com/superagentxai/superagentx) — ⭐212 — Lightweight multi-agent orchestrator with an AGI-angle; minimal surface, docs-first, for teams that want orchestration without the kitchen sink.

**Multi-agent and orchestration**

- [MetaGPT](https://github.com/FoundationAgents/MetaGPT) — ⭐71.9k — The "AI software company" multi-agent framework: role-played PM, architect, and engineer agents turn a one-line requirement into specs, designs, and code along an SOP assembly line. The landmark of the genre; development pace has slowed in 2026.
- [crewAI](https://github.com/crewAIInc/crewAI) — ⭐62.3k — Role-based agents (roles, goals, backstories) in Crews; Flows add event-driven and hierarchical control for production.
- [autogen](https://github.com/microsoft/autogen) — ⭐62k — Conversable agents and group chats; code execution and human-in-the-loop; Microsoft origin, AG2 ecosystem. ⚠️ In maintenance mode since late 2025: no new features, and Microsoft directs new users to Agent Framework.
- [OpenManus](https://github.com/FoundationAgents/OpenManus) — ⭐59.1k — Open, invite-free general agent from the MetaGPT team: planning plus tool use over a multi-agent loop, aimed at reproducing Manus-style autonomous task completion on your own keys.
- [ChatDev](https://github.com/OpenBMB/ChatDev) — ⭐35k — Multi-agent software-company simulation (CEO, CTO, programmer, tester) built on chat chains with communicative dehallucination; ChatDev 2.0 continues the line. MetaGPT's conversational sibling.
- [openai-agents-python](https://github.com/openai/openai-agents-python) — ⭐31.6k — Handoffs, guardrails, and multi-LLM routing; minimal surface so you own the loop.
- [RocketRide](https://github.com/rocketride-org/rocketride-server) — ⭐19.8k — C++ pipeline engine in which agent nodes (CrewAI, LangChain, LlamaIndex, Deep Agents, or its own agent) call other nodes as tools in a loop, alongside non-agent steps such as OCR, PII redaction, and vector stores, with every node traced for tokens, calls, and latency. The **harness** is the engine that runs the pipeline file; the VS Code canvas is the shell, and the same file runs from the CLI, the Python and TypeScript SDKs, or the built-in MCP server.
- [omnigent](https://github.com/omnigent-ai/omnigent) — ⭐12k — Open-source meta-**harness**: orchestrates Claude Code, Codex, Cursor, Pi, and custom agents behind one policy/sandboxing layer so teams swap harnesses without rewriting workflows.
- [hive](https://github.com/aden-hive/hive) — ⭐11.2k — Self-hosted multi-agent **harness** aimed at production workloads: human-in-the-loop checkpoints and a self-improving agent loop, distinct from single-session coding-agent shells.
- [PraisonAI](https://github.com/MervinPraison/PraisonAI) — ⭐10.6k — Autonomous multi-agent teams with a single entry point; emphasis on minimal config.
- [Raven](https://github.com/EverMind-AI/Raven) — ⭐6.5k — EverMind's host agent, with its loop split into memory, planning, capability, and action modules. The **harness** plans complex tasks as DAGs and orchestrates built-in research, coding, design, and on-call agents plus third-party agents (Claude Code, Codex, OpenClaw, Hermes Agent) over ACP, CLI, or OpenAI-compatible APIs, with long-term memory; labeled pre-alpha, with tagged releases since v0.1.0.
- [AG2](https://github.com/ag2ai/ag2) — ⭐5.2k — AG2 (formerly AutoGen): the community-governed continuation of the original AutoGen project after Microsoft's fork diverged—conversable multi-agent groups, code execution, and human-in-the-loop under an open-source AgentOS banner.
- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — ⭐4.8k — Self-hostable Community Edition of a unified interface for complete agent harnesses. The **harness** contribution is the layer around them: each task runs a full harness (Codex, Claude Code, Hermes, Pi, DeepSeek Harness, and others) in its own on-demand sandbox, the harness is a request parameter behind an OpenAI Responses-compatible API (the open Unified Harness Protocol), and the layer handles sessions, streaming, files, and traces.
- [CUGA](https://github.com/cuga-project/cuga-agent) — ⭐1.2k — Open-source enterprise agent **harness**: a code-act loop in which the model writes Python that calls MCP, OpenAPI, and LangChain tools as functions inside a restricted sandbox, with results kept as variables, pre-execution verification, reflection, and tool shortlisting; CugaSupervisor coordinates multi-agent teams locally or over A2A, and runtime-enforced policies (intent guards, tool approvals, ToolGuard checks) gate what agents may do. Previously ranked #1 on the AppWorld and WebArena leaderboards; runs on open-weight or hosted models, including air-gapped deployments. Maintained by IBM and open to community contributions.
- [fractal](https://github.com/plasma-ai/fractal) — ⭐808 — Hierarchical coding-agent **harness**: each autonomous loop works in its own git worktree and can delegate separable subtasks to child loops, so the execution tree grows recursively, with five coding-agent CLIs wired into per-node loops, shared SQLite run state, operator controls, and depth, cost, and time limits.
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) — ⭐518 — Microsoft's convergence of AutoGen and Semantic Kernel: build, orchestrate, and deploy agents and multi-agent workflows in Python and .NET, with graph-based workflows and checkpointing — the designated successor harness for both lines.
- [AgentRL](https://github.com/THUDM/AgentRL) — ⭐371 — Multitask, multiturn RL for LLM agents; Ray-based scaling, rollout/actor workers—for teams that want to train agents, not just run them.
- [RigLock](https://github.com/Wilson1030/riglock) — ⭐141 — Local-first guardrail and routing layer around CLI coding agents (Claude Code, Codex CLI, Grok). The agent CLIs own their loops; the **harness** contribution is what surrounds a dispatch: routing across model tiers, verification in a separate cold-start session so an author cannot approve its own work, dispatch and merge authority signed with a key kept outside the repo, and deterministic checks on staged changes that use no model tokens. An optional stdio MCP server exposes it to agents.
- [Hub](https://github.com/icons8/hub) — ⭐122 — Self-hosted dispatcher for many Claude Code or Codex sessions, written on the Python standard library. Each session is a real agent process that owns its loop; the **harness** contribution is the layer around them: ordered message delivery (an urgent one gets through mid-turn), short-lived executors in their own git worktrees, questions returned as cards in the browser or Telegram, an event journal as the source of truth, and a watchdog that restarts a fallen session with its conversation.
- [Agent Barn](https://github.com/aai-labs/agent-barn) — ⭐122 — Control plane for teams of agents on your own Kubernetes cluster, deployed with Helm. The **harness** contribution is the layer around runtimes such as Hermes and OpenClaw: chat front ends (Slack, Teams, Telegram, Discord, email), tool wiring to Jira, GitHub, and Confluence, a model key per agent, and an audit record of every conversation, tool call, and cost.

**Plugins, MCPs, CLI tools**

- [aider](https://github.com/Aider-AI/aider) — ⭐50.6k — Git-aware CLI pair programmer; edits in-repo, supports multiple models and MCP so agents see version control and tools.
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) — ⭐25.3k — Official SDK to build and consume MCP servers/clients in Python; stdio and SSE transports.
- [Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit) — ⭐6.9k — Microsoft's policy-enforcement layer for autonomous agents: zero-trust identity, execution sandboxing, and OWASP Agentic Top-10 coverage sit in front of the agent loop as a **harness** security layer—the governance counterpart to Infisical's agent-vault.
- [mcp-context-forge](https://github.com/IBM/mcp-context-forge) — ⭐5.1k — IBM's official AI gateway/registry/proxy that sits in front of any MCP, A2A, or REST/gRPC API: unified endpoint, centralized discovery, guardrails, and plugin support—the enterprise front door for **harness** tool calling.
- [agentlog](https://github.com/RyanAlberts/agentlog) — ⭐1 — Persistent decision memory for any project: `remember`, `recall`, `reflect`. Single-file Python CLI that stores decisions as JSONL and uses Claude or Gemini to retrieve and synthesize patterns—Karpathy's LLM Wiki concept as a CLI.

**Memory and state**

- [Mem0](https://github.com/mem0ai/mem0) — ⭐71k — Universal memory layer for AI agents: stores user/org/session memory, retrieves on demand. Apache-2.0; the de-facto memory primitive paired with most harnesses in 2026.
- [cognee](https://github.com/topoteretes/cognee) — ⭐34.2k — Open-source memory layer for agents: an extract–cognify–load pipeline that turns your data into a queryable knowledge graph plus vector store, so agents recall facts and relationships across sessions instead of re-reading context.
- [Graphiti (Zep)](https://github.com/getzep/graphiti) — ⭐34k — Zep's open-source memory engine: real-time temporal knowledge graphs that track how facts about users and entities change over time, so agents can answer "what was true when." The layer behind Zep's hosted memory platform.

**Evaluation and benchmarking harnesses**

- [Agent Lightning](https://github.com/microsoft/agent-lightning) — ⭐19.3k — Microsoft's training-oriented harness: optimization loops for agent behavior—when you need to improve policies over rollouts, not only score a fixed prompt.
- [SWE-bench](https://github.com/SWE-bench/SWE-bench) — ⭐6.4k — LMs resolve real GitHub issues; Docker harness, instance IDs; standard for code-agent evals.
- [AgentBench](https://github.com/THUDM/AgentBench) — ⭐3.9k — ICLR'24 benchmark: agents across AlfWorld, DB, knowledge graphs, OS, webshop; Docker Compose, function-calling interface.
- [inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) — ⭐3.7k — Inspect AI core: composable eval tasks, sandboxes, scorers, and multi-model runs; the framework behind inspect_evals, not just the task bundle.
- [WebArena](https://github.com/web-arena-x/webarena) — ⭐1.7k — Realistic web env (e.g. e‑commerce, CMS, dev tools); 812 tasks; measures end-to-end web agent success.
- [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench) — ⭐1.5k — Open web-agent evaluation **harness**: runs selectable agents in isolated Docker containers across 153 live-site tasks (plus 130 in V2), intercepts irreversible requests, and records video, screenshots, HTTP traffic, actions, and agent messages for replayable scoring.
- [Terminal-Bench](https://github.com/harbor-framework/terminal-bench) — ⭐1.4k — The terminal-task benchmark coding agents now cite next to SWE-bench: hard, containerized terminal tasks scored end to end. Terminal-Bench 2.0 runs on the harbor evaluation framework; the 1.0 tasks live on in the org's terminal-bench-1 repo.
- [swe-smith](https://github.com/SWE-bench/SWE-smith) — ⭐857 — Data generation for SWE agents; 50k+ instances across 128 repos; used for SWE-agent-LM training.
- [SWE-Gym](https://github.com/SWE-Gym/SWE-Gym) — ⭐782 — Training and evaluation for SWE agents and verifiers (ICML 2025).
- [arc-agi-benchmarking](https://github.com/arcprize/arc-agi-benchmarking) — ⭐365 — Runner for ARC-AGI: multi-provider (OpenAI, Anthropic, Gemini, etc.), rate limits, retries, and scoring.
- [AgencyBench](https://github.com/GAIR-NLP/AgencyBench) — ⭐106 — Long-horizon agent benchmark: 32 scenarios, 138 tasks, ~1M tokens and ~90 tool calls; Docker sandbox and rubric-based + LLM judges.
- [letta-evals](https://github.com/letta-ai/letta-evals) — ⭐86 — Eval harness for stateful Letta agents; configurable suites and grading (LLM or rule-based) so you can measure what you ship.
- [SUPER](https://github.com/allenai/super-benchmark) — ⭐58 — Agents that set up and run ML/NLP from GitHub repos; 45 expert problems, 152 masked tasks, 602 AutoGen tasks; Docker-based.

**Observability and eval-ops**

- [MLflow](https://github.com/mlflow/mlflow) — ⭐30.6k — Mature ML platform now covering GenAI: MLflow Tracing captures every agent step, tool call, and token, with built-in LLM evals and prompt versioning—observability for teams already standardized on MLflow.
- [Opik](https://github.com/comet-ml/opik) — ⭐23.7k — Comet's open-source agent observability and evaluation platform: tracing, scoring, and experiment comparison with the whole core feature set free to self-host under Apache-2.0.
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) — ⭐12.8k — Arize's source-available, local-first tracing and eval layer: run it on your laptop or your own infra, and graduate to the managed Arize AX platform only when you need it.

**Research and task-specific harnesses**

- [DeerFlow](https://github.com/bytedance/deer-flow) — ⭐86.8k — ByteDance's long-horizon research **harness**: a LangGraph-based agent loop that researches, codes, and creates using sandboxes, memory, tools, and subagents behind a message gateway—an alternative to the reference gpt-researcher stack for multi-hour tasks.
- [gpt-researcher](https://github.com/assafelovic/gpt-researcher) — ⭐31.4k — Autonomous deep-research agent: web + local sources, citation-grounded reports, multi-agent and deep-research modes. The reference open-source research harness.

**Libraries and SDKs**

- [LiteLLM](https://github.com/BerriAI/litellm) — ⭐66.2k — One interface to 100+ LLMs; routing, caching, budgets. Not an agent framework—the pipe every agent framework uses.
- [deepagents](https://github.com/langchain-ai/deepagents) — ⭐32.3k — LangChain's Python+TypeScript agent harness on top of LangGraph: planning tool, virtual filesystem, shell sandbox, sub-agent spawning—the "Claude Code-style" harness as a reusable library.
- [Composio](https://github.com/ComposioHQ/composio) — ⭐31.8k — 1,000+ toolkits with auth, tool search, and a sandboxed workbench—drop-in tool layer so agents stop reinventing OAuth + integrations. Python and TypeScript.
- [smolagents](https://github.com/huggingface/smolagents) — ⭐31k — Code-as-action agents: model outputs Python executed in sandbox (E2B, Modal, etc.); ~1k LOC core.
- [pydantic-ai](https://github.com/pydantic/pydantic-ai) — ⭐22k — Type-safe Python agents with Pydantic I/O; multi-provider, MCP, Logfire observability, and human-in-the-loop.
- [E2B](https://github.com/e2b-dev/E2B) — ⭐15.4k — Firecracker sandboxes for executing agent-generated code; the hosted isolation layer many tool-calling demos use instead of running arbitrary LLM output on your laptop.
- [strands-agents](https://github.com/strands-agents/harness-sdk) — ⭐9.6k — Model-driven Python SDK; decorators for tools, native MCP, multi-agent; "minimal code" without sacrificing provider choice.

---

## `typescript`

**Progressive disclosure harnesses**

- [agents.md](https://github.com/agentsmd/agents.md) — ⭐26.2k — Open format for repo-scoped agent briefings; nested AGENTS.md files scope instructions per directory, so agents get a map of what exists and load only what's relevant. Read by 20+ tools including Codex, Cursor, and Copilot.

**Coding agent products (IDEs, CLIs, full suites)**

- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) — ⭐301k — DeepSeek's official open-source agent **harness** (`dsh`), built so that everything is a plugin: the model adapter, tool registry, session log, sandbox and approval policy, and the agent loop itself are Cordis plugins you replace from configuration, and one plugin tree boots as a Web UI, a headless runner, a desktop app, an SDK server, or an ACP server. Developer preview, with breaking changes expected.
- [opencode](https://github.com/anomalyco/opencode) — ⭐237k — Open-source terminal coding agent (formerly `sst/opencode`; transferred to anomalyco). The **harness** is a multi-provider tool-call loop (Claude, OpenAI, Gemini, local) with strong plugin and MCP support; the TUI is the shell. 100% OSS, very actively shipped.
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — ⭐110k — Google's first-party terminal agent for Gemini. The **harness** is the plugin/MCP tool-call loop; the terminal is the shell—Google's parallel to Claude Code / Codex, not just an API.
- [Cline](https://github.com/cline/cline) — ⭐72.4k — VS Code extension whose **harness** is a plan-then-act loop with per-step human approval and cost transparency; the VS Code integration is the UI shell. Open-source counterweight to Cursor.
- [qwen-code](https://github.com/QwenLM/qwen-code) — ⭐31.6k — Alibaba's official terminal coding agent, forked from Gemini CLI's agent loop and retuned for Qwen models. The **harness** is the same sandboxed tool-call loop as its upstream; the terminal is the shell.
- [Kilo Code](https://github.com/Kilo-Org/kilocode) — ⭐28.4k — VS Code extension and CLI in the Cline/Roo-Code lineage — a natural pick now that Roo-Code is archived upstream. The **harness** is an approval-gated autonomous-mode loop with a provider/tool marketplace; the IDE is the shell.
- [Roo Code](https://github.com/RooCodeInc/Roo-Code) — ⭐24.2k — VS Code/Cursor extension in the Cline lineage. The **harness** is the approval-gated agent with custom modes and a strong MCP story; the IDE is the UI. Popular community fork when you want that workflow without the upstream extension.
- [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) — ⭐23.3k — Prime Intellect's self-improving coding and research agent. The **harness** is a recursive language model loop (context as a variable, sub-agents as function calls inside a persistent IPython REPL) plus a Continual Harness that lets the agent create, read, update, and delete its own prompts, skills, memory, and sub-agents mid-run; daemon-backed sessions survive a closed terminal, and autonomous mode runs on turn, token, and time budgets. 95.5% on ARC-AGI-3 with Opus 5; the terminal UI is the shell.
- [cc-haha](https://github.com/NanmiCoder/cc-haha) — ⭐15.9k — Local-first desktop workspace **harness** for Claude Code and other agents: multi-agent sessions, Git worktrees, code diffs, a skill marketplace, and chat-app access (WeChat, Telegram, WhatsApp).
- [Empryo](https://github.com/proxysoul/Empryo) — ⭐1.7k — Coding agent for the desktop, the terminal, and CI. The **harness** builds a repo map before each task (tree-sitter symbols, import graph, git co-change), edits by symbol through AST and LSP, then runs typecheck, lint, and tests in the same turn. This repo holds the public SoulForge v2 core under BUSL-1.1; the current Empryo v3 app is developed privately under its own license.
- [Tianshu Harness](https://github.com/Primordial-Order/Tianshu-harness) — ⭐1.4k — TypeScript coding-agent runtime shared by a terminal TUI, a desktop app, and a VS Code extension. The **harness** keeps each task's goal, scope, and success criteria in a task contract outside the chat history, blocks a claim of done until tests, a diff, or a verification command back it, and takes a git checkpoint before each turn's first edit. The main README is Chinese; an English README is linked.
- [AgentBox](https://github.com/madarco/agentbox) — ⭐617 — Runs multiple coding agents in parallel, each in its own sandboxed VM, locally or in the cloud, from one command. The **harness** contribution is the VM-per-agent isolation and fleet fan-out layer; whichever agent runs inside owns the loop.
- [claw-code-agent](https://github.com/HarnessLab/claw-code-agent) — ⭐553 — Python reimplementation of the Claude Code agent architecture with zero external dependencies; interactive chat, streaming, plugin runtime, nested agent delegation, cost tracking, MCP transport—portable harness without the Rust/TS toolchain.
- [Proliferate](https://github.com/proliferate-ai/proliferate) — ⭐520 — Open-source AI IDE for Claude Code, Codex, OpenCode, and more. The **harness** contribution is the workspace/session orchestration layer: run multiple coding agents in parallel, locally or in the cloud, with isolated workspaces, reusable workflows, and shared team context.
- [YYLO](https://github.com/yylo-dev/yylo) — ⭐69 — Command-line orchestrator for coding agents (drives Pi and Codex subagents): every task gets a dedicated branch/worktree and a typed lifecycle — read-only preflight, risk-scaled merge-queue review, release-readiness gates — with receipt-backed changes. The **harness** contribution is the git-native task/merge orchestration layer on top of whichever agent executes; not an agent loop itself.

**Coding harness configs and SDKs**

- [GStack](https://github.com/garrytan/gstack) — ⭐146k — Garry Tan's Claude Code skill stack: 23 slash-command modes (CEO/eng/design review, QA, ship, browse, retro, …) that structure one assistant as a virtual engineering team. Daily driver while running YC.
- [oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) — ⭐71.6k — Orchestration layer over OpenCode: multi-model agent roles, skills, and an ultrawork ("ulw") keyword that fans a prompt into planned, parallel agent runs. The **harness** contribution is the role/skill pipeline; OpenCode's TUI is the shell.
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) — ⭐8.9k — Official Anthropic SDK (Python + [TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript), [demos](https://github.com/anthropics/claude-agent-sdk-demos), [quickstarts](https://github.com/anthropics/claude-quickstarts)): built-in tools, MCP, long-running coding agents with session bridging.
- [LoopTroop](https://github.com/looptroop-ai/LoopTroop) — ⭐189 — Config layer that chains LLM councils for planning, Ralph loops for iterative refinement, and OpenCode worktrees for shipping. The **harness** contribution is the council → loop → worktree pipeline; OpenCode underneath executes.

**Personal agent runtimes**

- [OpenClaw](https://github.com/openclaw/openclaw) — ⭐397k — Self-hosted, always-on personal agent (formerly Clawdbot/Moltbot): a gateway + event-loop runtime that treats messages, heartbeats, crons, and webhooks as one input queue, persists state to local files, and lives in your chat apps (WhatsApp, Telegram, Slack, Discord). 13,700+ community skills; the fastest-growing repo in GitHub history.
- [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) — ⭐69.7k — Self-hosted "AI second brain" **harness**: chat with your documents, run built-in agent skills (web search, code execution, browsing), and manage multi-user workspaces with a bundled vector DB, so there is no separate RAG stack to wire up.
- [Eliza](https://github.com/elizaOS/eliza) — ⭐20k — Open "agentic operating system" (elizaOS): persistent multi-agent runtime with character files, a plugin ecosystem, and social/platform integrations — the harness behind a large share of autonomous social agents.
- [QM](https://github.com/yc-software/qm) — ⭐16.7k — Y Combinator's multiplayer agent **harness** for work, open-sourced from months of internal use: every person and room gets scoped memory, files, credentials, permissions, crons, web apps, and a durable sandbox; sessions, memory, and the work queue live in Postgres, sandboxes are a resource the agent reaches for rather than the place it lives, and Pi, OpenCode, Codex, or Claude Code can drive the same core. Slack and the web app are the shells.
- [Talon](https://github.com/thefalconry/talon) — ⭐79 — Multi-platform personal agent living in Telegram, Discord, Teams, and the terminal. The **harness** is a pluggable-backend loop (Claude, Kilo, OpenCode, Codex, OpenAI Agents) with full MCP tool access and persistent background agents (Goals, Heartbeat, Dream); the chat apps are shells.

**Frameworks**

- [n8n](https://github.com/n8n-io/n8n) — ⭐216k — Fair-code workflow engine with 400+ nodes and native AI nodes; the self-hosted Zapier that actually does agents and LangChain.
- [Flowise](https://github.com/FlowiseAI/Flowise) — ⭐55.6k — Drag-and-drop LangChain UI; deploy flows without code. The low-code sibling to Langflow, with a different component and hosting story.
- [mastra](https://github.com/mastra-ai/mastra) — ⭐30.4k — TypeScript-first; agents, tools, and workflows with a single runtime and minimal boilerplate.
- [Stagehand](https://github.com/browserbase/stagehand) — ⭐26.4k — Browserbase's SDK for browser agents: natural-language actions (act, extract, observe) and deterministic Playwright code mix in one script, so agent flexibility and repeatable automation live in the same **harness**.
- [botpress](https://github.com/botpress/botpress) — ⭐15k — Visual bot builder and runtime; multi-channel, open-source alternative to commercial bot platforms.
- [Bee Agent Framework](https://github.com/i-am-bee/beeai-framework) — ⭐3.5k — Python + TypeScript, LF AI–backed; MCP/ACP, workflows, Requirement Agent; the one that pushes "production multi-agent" without LangChain.
- [Ailoy](https://github.com/brekkylab/ailoy) — ⭐343 — Agent SDK with Python, Node.js, and Rust bindings that runs the agent loop and tool calls for you and gives every agent its own Linux microVM, so installs, code execution, and GPU use stay isolated from the host.

**Multi-agent and orchestration**

- [RocketRide](https://github.com/rocketride-org/rocketride-server) — ⭐19.8k — C++ pipeline engine in which agent nodes (CrewAI, LangChain, LlamaIndex, Deep Agents, or its own agent) call other nodes as tools in a loop, alongside non-agent steps such as OCR, PII redaction, and vector stores, with every node traced for tokens, calls, and latency. The **harness** is the engine that runs the pipeline file; the VS Code canvas is the shell, and the same file runs from the CLI, the Python and TypeScript SDKs, or the built-in MCP server.
- [Open Multi-Agent](https://github.com/open-multi-agent/open-multi-agent) — ⭐7.2k — Self-hosted TypeScript multi-agent runtime. The **harness** is a coordinator that plans a task DAG from one goal at runtime and a deterministic scheduler that runs specialized agents, with durable approvals that pause before a plan, task, or tool call, PostgreSQL-backed checkpoints for restart recovery, and a verifiable run journal for replay; `runTasks()` keeps the graph fixed when the topology must not change.
- [Orkas](https://github.com/Orkas-AI/Orkas) — ⭐5.5k — Local-first desktop AI team. The **harness** is a Commander agent that turns one chat goal into a plan and runs specialist agents in parallel or in sequence, with tool approvals, session checkpoints, tool-round budgets and idle watchdogs for stalled runs, durable per-agent memory, and support for built-in or external agent runtimes.
- [Agent Teams AI](https://github.com/777genius/agent-teams-ai) — ⭐2.7k — Desktop app that runs a team of coding agents (Claude Code, Codex, OpenCode, Cursor, Copilot, and others) on a kanban board: agents take tasks, message each other, and review each other's work before it is accepted. The **harness** contribution is the team-coordination layer over existing agent CLIs, with per-action approval or full autonomy; the kanban board is the shell.
- [Desplega Agent Swarm](https://github.com/desplega-ai/agent-swarm) — ⭐1.3k — Self-hosted multi-agent orchestration service: a lead agent delegates queued tasks to Claude Code, Codex, and other workers in isolated containers. The **harness** contribution is the lead-to-worker hierarchy, the task queue, shared memory, and review gates, with MCP tools and Slack and GitHub integrations; the workers own their inner loops.
- [Claudexor](https://github.com/razzant/claudexor) — ⭐552 — Local-first control plane that routes one coding thread across Claude Code, Codex, Cursor, and OpenCode. The **harness** contribution is the layer around those agents: quota-aware rotation across isolated subscription profiles, bounded context handoffs between agents and accounts, best-of-N races, cross-family review, and typed apply gates.

**Plugins, MCPs, CLI tools**

- [MCP Servers](https://github.com/modelcontextprotocol/servers) — ⭐93.2k — The official reference collection of Model Context Protocol servers (filesystem, git, fetch, memory, time, and more)—the canonical, vetted toolset agents connect to, and the pattern every other MCP server is measured against.
- [Context7](https://github.com/upstash/context7) — ⭐67k — MCP server that injects up-to-date, version-specific library docs into an agent's context on demand; kills the stale-training-data hallucinations that plague codegen.
- [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) — ⭐64.8k — Google's official Chrome DevTools MCP server: exposes console, network, and performance-trace inspection as tool calls agents can drive directly, instead of a human clicking through the DevTools panel.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — ⭐41.5k — Playwright's official MCP server: structured browser control (navigate, click, fill, extract) via the accessibility tree rather than screenshots, so web tasks stay fast and deterministic.
- [continue](https://github.com/continuedev/continue) — ⭐36.7k — Open-source IDE extension (VS Code, JetBrains); in-editor completion and chat with local or API models.
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) — ⭐14k — Official MCP implementation for Node/TS; reference for the protocol.
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) — ⭐11.6k — GUI to test and debug MCP servers; inspect tools, resources, and prompts.
- [puppeteer-real-browser-mcp](https://github.com/withLinda/puppeteer-real-browser-mcp-server) — ⭐27 — Puppeteer MCP with real-browser and anti-detection; for agents that need to drive sites that block headless.
- [Better-OpenCodeMCP](https://github.com/ajhcs/Better-OpenCodeMCP) — ⭐9 — MCP server for OpenCode/Crush: async task execution, model bridging (e.g. Claude→Gemini), process pooling.

**Evaluation and benchmarking harnesses**

- [agent-qa](https://github.com/vostride/agent-qa) — ⭐847 — Self-improving QA **harness** for web and mobile apps: natural-language tests, memory-backed self-healing, dashboard/CLI, MCP and skills support, plus sandboxed hooks for production regression checks.

**Observability and eval-ops**

- [Langfuse](https://github.com/langfuse/langfuse) — ⭐39.1k — Open-source LLM engineering platform: full-trace observability, online and offline evals, prompt management, and cost metrics for agent runs in production—the monitoring layer most harnesses lack out of the box.

**Research and task-specific harnesses**

- [Jev Social](https://github.com/socai-io/jev-social) — ⭐255 — Local-first social media research agent for Instagram, TikTok, and LinkedIn. The **harness** is a bounded decide-act-observe loop: the agent picks a typed, read-only operation from the currently valid candidates, the socai CLI runs it in the user's own Chrome session and returns evidence, and the run ends on an explicit finish or a step cap, keeping partial evidence and recoverable checkpoints when access is blocked.

**Libraries and SDKs**

- [deepagents](https://github.com/langchain-ai/deepagents) — ⭐32.3k — LangChain's Python+TypeScript agent harness on top of LangGraph: planning tool, virtual filesystem, shell sandbox, sub-agent spawning—the "Claude Code-style" harness as a reusable library.
- [Composio](https://github.com/ComposioHQ/composio) — ⭐31.8k — 1,000+ toolkits with auth, tool search, and a sandboxed workbench—drop-in tool layer so agents stop reinventing OAuth + integrations. Python and TypeScript.
- [vercel/ai](https://github.com/vercel/ai) — ⭐28.8k — React and Node SDK for streaming, tool calls, and agent-style UIs; provider-agnostic.
- [Cloudflare Agents](https://github.com/cloudflare/agents) — ⭐6.3k — Persistent, stateful agents on Durable Objects: state, websockets, scheduling, and AI chat baked in. The serverless answer to "where does the agent live?"
- [openai-agents-js](https://github.com/openai/openai-agents-js) — ⭐4.2k — Official OpenAI Agents SDK for Node/TS: handoffs, guardrails, voice; the JS counterpart to openai-agents-python.
- [open-harness](https://github.com/MaxGfeller/open-harness) — ⭐629 — TypeScript Agent class on Vercel AI SDK; streaming events, filesystem/bash tools, MCP, and subagent delegation.
