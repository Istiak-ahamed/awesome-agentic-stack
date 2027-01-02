# awesome-agentic-stack

> A curated, auto-validated directory of **MCP servers**, **A2A protocols**, **AI agent frameworks**, **free LLM APIs**, **eval harnesses**, and **agent security** resources.

![Entries](https://img.shields.io/badge/entries-950-0f172a?style=flat-square&labelColor=1e293b) ![Categories](https://img.shields.io/badge/categories-9-0f172a?style=flat-square&labelColor=1e293b) ![License](https://img.shields.io/badge/license-MIT-0f172a?style=flat-square&labelColor=1e293b) [![Auto-Validation](https://img.shields.io/github/actions/workflow/status/Istiak-ahamed/awesome-agentic-stack/validate.yml?style=flat-square&label=validation&labelColor=1e293b&color=0f172a)](https://github.com/Istiak-ahamed/awesome-agentic-stack/actions/workflows/validate.yml) ![Last Updated](https://img.shields.io/badge/updated-2027--01--02-0f172a?style=flat-square&labelColor=1e293b)

**Browse interactively:** [https://istiakborsho.me/agentic-stack](https://istiakborsho.me/agentic-stack/) · **Machine-readable:** [`data/entries.json`](data/entries.json) · [`llms.txt`](llms.txt) · **Submit a resource:** [Contribution Guide](CONTRIBUTING.md) or [Submission Form](https://github.com/Istiak-ahamed/awesome-agentic-stack/issues/new?template=submit-resource.yml)

`awesome-agentic-stack` is an open-source, auto-validated directory of **950 verified AI agent resources** (audited from 6,055 upstream candidates across 9 architectural layers, with dead links quarantined weekly via GitHub Actions). It covers free LLM APIs and routers, MCP servers, MCP clients/SDKs, A2A multi-agent protocols, agent orchestration frameworks, evaluation and observability harnesses, agent security/guardrails, and official specifications. Browse interactively at [https://istiakborsho.me/agentic-stack/](https://istiakborsho.me/agentic-stack/) or ingest programmatically via [`data/entries.json`](data/entries.json).

## Table of Contents

| # | Category | Entries |
|---:|---|---:|
| 1 | [Free & Low-Cost LLM APIs / Routers](#free--low-cost-llm-apis--routers) | 65 |
| 2 | [MCP Servers — Core & Developer Tools](#mcp-servers--core--developer-tools) | 198 |
| 3 | [MCP Servers — Productivity, SaaS & Media](#mcp-servers--productivity-saas--media) | 174 |
| 4 | [MCP Clients, Hosts, Inspector & SDKs](#mcp-clients-hosts-inspector--sdks) | 88 |
| 5 | [Agent-to-Agent (A2A) & Multi-Agent Protocols](#agent-to-agent-a2a--multi-agent-protocols) | 64 |
| 6 | [Agent Frameworks & Orchestration](#agent-frameworks--orchestration) | 121 |
| 7 | [Evaluation, Benchmarks & Observability](#evaluation-benchmarks--observability) | 88 |
| 8 | [Agent Security, Guardrails & Red-Teaming](#agent-security-guardrails--red-teaming) | 77 |
| 9 | [Official Specs, Papers & Learning Resources](#official-specs-papers--learning-resources) | 75 |

- [Frequently Asked Questions](#frequently-asked-questions)
- [Upstream Sources & Attribution](#upstream-sources--attribution)
- [Validation & Contributing](#validation--contributing)

## Featured Project

| Project | Category | Description | Tags |
|---|---|---|---|
| **[CinnabarGate](https://github.com/Istiak-ahamed/CinnabarGate)** _(Maintainer's Project)_ | Free & Low-Cost LLM APIs / Routers | Local-first OpenAI & Anthropic LLM gateway: 104 providers, smart routing, failover, AES-256-GCM vault, SQLite analytics, CLI & SDK. | `router` `llm` `local` `free-api` |

## Free & Low-Cost LLM APIs / Routers

_OpenAI-compatible free tiers, unified model routers/gateways, and local inference runtimes._ (65 entries)

| Resource | Description | Tags |
|---|---|---|
| [AdapterSpot](https://adapterspot.com/en/api) | Read power adapter labels from a photo: voltage, current, wattage, plug and polarity as JSON. | `llm-api` |
| [Agnost AI](https://docs.agnost.ai/developer-resources) | Capture AI agent conversations and traces, then query evals, datasets, experiments and tool errors. | `evals` |
| [AI Economics Tools](https://piszczek.pl/tools/api) | Token cost, LLM energy, agent-hour and Proof-Adjusted Autonomy calculators by Michał Piszczek. | `llm` |
| [AI For Thai](https://aiforthai.in.th/index.php) | Free Various Thai AI API. | `llm-api` |
| [AI Model Retirement Registry](https://deadlinefix.com/ai-model-retirement) | Shutdown dates and replacements for OpenAI, Anthropic, Gemini and Azure model IDs as one JSON file. | `cloud` |
| [AI Rate Card](https://airatecard.com/docs) | Daily-checked AI model API prices from 120+ providers, price history and cost estimates. | `llm-api` |
| [AI Stupid Level](https://aistupidlevel.info/api-docs) | Benchmark scores, rankings and drift data for major LLM APIs, re-measured on a fixed schedule. | `llm` `evals` |
| [AnswerLine](https://answerline.dev/docs) | ChatGPT, Gemini, Copilot, AI Mode and Google Search/News results as structured JSON. | `search` |
| [apfel](https://github.com/Arthur-Ficial/apfel) | The free AI already on your Mac. CLI tool, OpenAI-compatible server, and interactive chat — all on-device via Apple Intelligence. No API. | `apple-intelligence` `apple-silicon` `cli` `foundationmodels` |
| [Atomic Agent](https://github.com/AtomicBot-ai/atomic-agent) | Local-first CLI and TUI coding agent that runs open-weight models entirely on your machine via a llama.cpp fork. !GitHub Repo stars. | `local` `git` `sdk` |
| [Audexum](https://audexum.com/docs) | Speech-to-text in 25 languages and text-to-speech with 43 voices in 32 languages. | `media` |
| [Autelica Capture QA](https://app.autelica.com/check/docs/api) | Scores multi-camera robot-learning video per second as usable or unusable, with a free tier. | `free-api` `media` |
| [awesome-freellm-apis](https://github.com/open-free-llm-api/awesome-freellm-apis) | 250+ free LLM APIs & free API keys from 21 providers — synced daily, probed every 3 days, manually reviewed. Real rate limits, credit-card. | `ai-api` `ai-models` `claude` `cli-tool` |
| [bifrost](https://github.com/maximhq/bifrost) | Open-source, high-performance AI gateway that works as your LLM gateway, MCP gateway and agent gateway. One OpenAI-compatible API for. | `agent-gateway` `ai-gateway` `ai-governance` `api-gateway` |
| [BigMoeOnEdge](https://github.com/Helldez/BigMoeOnEdge) | Run MoE models bigger than your RAM. Frontier-size MoE on a phone, laptop, edge. Lossless, on stock llama.cpp. An adaptive streaming. | `cpp` `edge-ai` `gguf` `inference` |
| [candle-vllm](https://github.com/EricLBuehler/candle-vllm) | Efficent platform for inference and serving local LLMs including an OpenAI compatible API server. | `llm` `local` |
| [CinnabarGate](https://github.com/Istiak-ahamed/CinnabarGate) | Local-first OpenAI & Anthropic LLM gateway: 104 providers, smart routing, failover, AES-256-GCM vault, SQLite analytics, CLI & SDK. | `router` `llm` `local` `free-api` |
| [ClipCloud](https://clipcloud.cliplabs.top/docs) | Text-to-image generation in 35 styles, prompts in any language, 25 free images a day. | `media` `sdk` |
| [CliRelay](https://github.com/kittors/CliRelay) | Self-hosted AI gateway for coding CLIs — one OpenAI/Claude/Gemini/Codex-compatible endpoint, with a multi-tenant web console, request. | `ai-gateway` `anthropic` `api-gateway` `claude-code` |
| [Cloudmersive](https://cloudmersive.com/image-recognition-and-processing-api) | Image captioning, face recognition, NSFW classification. | `media` |
| [Cohere](https://docs.cohere.com/reference/about) | NLP API for text generation, embeddings, classification and summarization with a free trial tier. | `search` |
| [conduit](https://github.com/cogwheel0/conduit) | Native iOS and Android client for Open WebUI, LibreChat, direct OpenAI-compatible and Ollama endpoints, and Hermes agents, with a desktop. | `ai-agents` `ai-assistant` `android` `chat` |
| [ContextFetch](https://contextfetch.dev/docs) | Web search for AI agents, each result as Markdown pruned to the passages relevant to the query. | `search` |
| [Data-Analysis-Agent](https://github.com/Zafer-Liu/Data-Analysis-Agent) | Self-hosted AI data analyst and text-to-SQL workspace for Excel, CSV, Parquet, PDF tables, and SQL databases. Turn plain-language. | `agent` `ai` `ai-agent` `ai-agents` |
| [DeepAI](https://deepai.org) | Provides AI-powered APIs for text generation, image processing, and more. | `media` |
| [Deepcode](https://deepcode.ai) | AI for code review. | `llm-api` |
| [Dialogflow](https://cloud.google.com/dialogflow/docs) | Natural Language Processing. | `llm-api` |
| [DreamThreads](https://mydreamthreads.xyz/dream-interpretation-api) | Parse dreams into structured entities, emotions, agency, threat, and outcomes. | `llm-api` |
| [easy-agent](https://github.com/ConardLi/easy-agent) | Production-ready open source terminal coding agent with readable, layered code: permission rules, OS sandboxing, MCP, skills, sub-agents. | `agent` `ai-agent` `anthropic` `cli` |
| [Eden AI](https://edenai.co/docs/v3/quickstart/first-llm-call) | Unified API for 500+ LLMs and expert models for OCR, speech and translation. | `llm` `media` |
| [esp32-iphone-agent](https://github.com/onehumanbeing/esp32-iphone-agent) | Manina AI: let an AI model use a real iPhone with a $7 ESP32: AirPlay eyes, USB HID hands, any OpenAI-compatible vision model. No Mac, no. | `ai-agent` `airplay` `claude-code` `computer-use` |
| [Fish Audio](https://docs.fish.audio/api-reference/introduction) | Text-to-speech and voice cloning with REST and WebSocket endpoints; free tier. | `free-api` `media` |
| [fixRAgent](https://fixragent.com/docs) | Triage a building maintenance photo: asset, urgency, trade to call and a line for the resident. | `search` |
| [freellmapi](https://github.com/tashfeenahmed/freellmapi) | 10.1 billion tokens per month. 87 free LLM providers. 1,313 free model endpoints. All behind one /v1 endpoint, plus any custom. | `llm` |
| [GEN](https://gen.pro/docs) | Creative AI video engineer for ads, AI UGC and microdramas; free editor and social publishing. | `media` |
| [GoModel](https://github.com/ENTERPILOT/GoModel) | AI gateway / proxy for your agents. Written in Go. Unified OpenAI-, Gemni-, and Anthropic-compatible API for OpenAI, Anthropic, Gemini. | `agents` `ai-agents` `ai-gateway` `anthropic` |
| [Guaardvark](https://github.com/guaardvark/guaardvark) | Self-hosted AI studio on a local Ollama with screen, browser and coding agents, an MCP server and client, and image, video and music. | `mcp` `local` `browser` `media` |
| [gufo](https://github.com/gufo-org/gufo) | The open-source AI engine for AMD Ryzen AI: Strix Halo, Gorgon Halo, Strix Point and Gorgon Point, 32 to 192 GiB. Text, embedding, speech. | `amd` `asr` `gfx1151` `image-generation` |
| [inference](https://github.com/xorbitsai/inference) | Open-source inference platform for language, vision, embedding, reranking, image, audio, video, decision, and 3D models. Deploy with. | `artificial-intelligence` `diffusers` `gemma` `glm` |
| [LightAgent](https://github.com/wanxingai/LightAgent) | LightAgent: Lightweight Python framework for OpenAI-compatible agents with tools, memory, guardrails, tracing, lifecycle hooks. | `agent-framework` `agent-hooks` `agents` `ai-agent` |
| [Localix CLI](https://github.com/localixai/localix-cli) | Coding agent and agent runtime for the terminal, CI and scripts, written in Rust, on any model: a ChatGPT sign-in, OpenRouter, your own. | `router` `local` `sdk` |
| [memmy-agent](https://github.com/MemTensor/memmy-agent) | A personal AI agent & local memory hub for all AI agents, gives every AI one shared, fully controlled memory and persistent context — all. | `agent` `agentic-ai` `ai-agents` `chatgpt` |
| [mlx-serve](https://github.com/ddalcu/mlx-serve) | Native LLM inference server for Apple Silicon. OpenAI + Anthropic API compatible. No Python. Zig backend, Swift frontend macOS app with. | `agent` `anthropic-api` `apple-silicon` `claude-code` |
| [moss](https://github.com/usemoss/moss) | Low-latency LLM inference with built-in retrieval for voice, web, and long-running agents. Python, TypeScript, and an OpenAI-compatible API. | `ai-agents` `ai-infra` `inference` `llm` |
| [new-api](https://github.com/QuantumNous/new-api) | Open-source AI gateway. Self-hosted LLM gateway with OpenAI-, Claude- and Gemini-compatible APIs, model routing, access control, usage. | `ai-gateway` `api-management` `claude` `deepseek` |
| [OlliteRT](https://github.com/NightMean/OlliteRT) | Turn your Android phone into an OpenAI-compatible LLM inference server - Fully local, private and Open Source. | `android` `anthropic-api` `gemma` `home-assistant` |
| [OpenHuman](https://github.com/tinyhumansai/openhuman) | Local-first personal AI agent for the desktop: agents, workflows, MCP client, local models via Ollama. !GitHub Repo stars. | `mcp` `local` `git` `sdk` |
| [OpenLLM](https://github.com/bentoml/OpenLLM) | Run any open-source LLMs, such as DeepSeek and Llama, as OpenAI compatible API endpoint in the cloud. | `bentoml` `fine-tuning` `llama` `llama2` |
| [openset-llm](https://github.com/opensetlabs/openset-llm) | Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server. | `ai` `avx512` `cpu-inference` `edge-ai` |
| [optillm](https://github.com/algorithmicsuperintelligence/optillm) | OpenAI-compatible inference proxy that improves LLM reasoning accuracy with 20+ techniques, no training required. | `agent` `agentic-ai` `agentic-framework` `agents` |
| [OrcaRouter-Lite](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite) | Self-hosted LLM router with a managed safety net. OpenAI-compatible. BYOK. Single-workspace. Streaming. For more advanced routing choose. | `ai-gateway` `ai-gateways` `ai-model-gateway` `anthropic-api` |
| [pegainfer](https://github.com/pegainfer-project/pegainfer) | Pure Rust + CUDA LLM inference engine — no PyTorch, OpenAI-compatible, serves Qwen3 to Kimi-K2. | `cuda` `cuda-kernels` `deepseek` `gpu` |
| [Rapid-MLX](https://github.com/raullenchai/Rapid-MLX) | Rapid-MLX is an open-source (Apache 2.0) OpenAI- and Anthropic-compatible LLM inference server for Apple Silicon, built on MLX, focused on. | `anthropic-api` `apple-silicon` `claude-code` `coding-agents` |
| [receipt-ocr](https://github.com/bhimrazy/receipt-ocr) | Receipt OCR: turn receipt photos into structured JSON with vision LLMs. CLI, library and API for any OpenAI-compatible provider. | `cli` `data-extraction` `document-parsing` `fastapi` |
| [RWKV-Runner](https://github.com/josStorer/RWKV-Runner) | A RWKV management and startup tool, full automation, only 8MB. And provides an interface compatible with the OpenAI API. RWKV is a large. | `api` `api-client` `chatgpt` `llm` |
| [show-me-the-story](https://github.com/Nigh/show-me-the-story) | <10 MB — self-hosted AI novel writer in a single Go binary with a web UI. Turn ideas into outlines and chapters with review. | `agent` `ai-writing` `creative-writing` `fiction-writing` |
| [SwiftLM](https://github.com/SharpAI/SwiftLM) | Native MLX Swift LLM inference server for Apple Silicon. OpenAI-compatible API, SSD streaming for 100B+ MoE models, TurboQuant KV cache. | `apple-sili` `inference` `ios` `llm` |
| [TensorSharp](https://github.com/zhongkaifu/TensorSharp) | A native .NET LLM inference engine and agent runtime for GGUF models. TensorSharp provides a console application, a web-based chatbot. | `ai` `csharp` `cuda` `deepseek` |
| [textgen](https://github.com/oobabooga/textgen) | Open-source desktop app for local LLMs. Text, vision, tool-calling, OpenAI/Anthropic-compatible API. 100% private. | `llm` `local` |
| [TranslateBooksWithLLMs](https://github.com/hydropix/TranslateBooksWithLLMs) | Translate full-length books and documents with Ollama, OpenAI-compatible, Gemini, Mistral, DeepSeek, Poe or OpenRouter. Preserves. | `book-translation` `docx` `ebook-translator` `epub` |
| [trnrt](https://github.com/RunanywhereAI/trnrt) | The open LLM inference engine for AWS Trainium: NKI megakernels, 1M-token context, OpenAI-compatible API. By RunAnywhere. | `aws` `glm` `inference` `llm` |
| [vllm-mlx](https://github.com/waybarrios/vllm-mlx) | High-performance OpenAI and Anthropic compatible LLM inference server for Apple Silicon. Native MLX, continuous batching, multimodal. | `anthropic` `anthropic-api` `apple-silicon` `claude-code` |
| [vui](https://github.com/fluxions-ai/vui) | Vui Nano — a small, context-aware text-to-speech model trained on real conversations. 219M active params (305M total), Apache 2.0, voice. | `conversational-ai` `conversational-speech` `cpu-inference` `edge-ai` |
| [Windows-Copilot-API](https://github.com/sums001/Windows-Copilot-API) | An unofficial, OpenAI-compatible REST wrapper for the Windows Copilot interface, for experimentation and research. Access to GPT-4 and. | `ai` `ai-agents` `api` `copilot` |
| [WindsurfAPI](https://github.com/dwgx/WindsurfAPI) | Turn Windsurf / Devin Desktop's 100+ AI models (Claude, GPT, Gemini, DeepSeek, Kimi, GLM, SWE) into OpenAI-, Anthropic- &. | `anthropic-compatible` `api-gateway` `claude` `claude-code` |

## MCP Servers — Core & Developer Tools

_Model Context Protocol servers for filesystems, Git/GitHub, SQL/databases, browsers, search, and documentation._ (198 entries)

| Resource | Description | Tags |
|---|---|---|
| [1mcp/agent](https://github.com/1mcp-app/agent) | Aggregates multiple MCP servers into one unified server. | `mcp` |
| [2s-io/sdk](https://github.com/2s-io/sdk) | ![2s-io/sdk MCP server](https://glama.ai/mcp/servers/2s-io/sdk) - Pay-per-call x402 API: geocoding, weather, earthquakes, patents, US case. | `mcp` `sdk` |
| [8randonpickart5/alderpost-mcp](https://github.com/8randonpickart5/alderpost-mcp) | ![alderpost-mcp MCP server](https://glama.ai/mcp/servers/8randonpickart5/alderpost-mcp) - Intelligence endpoints for security, company. | `mcp` `security` |
| [@neoninnovationlab/neon-mcp-gateway](https://github.com/neoninnovationlab/neon-mcp-gateway) | ![neoninnovationlab/neon-mcp-gateway MCP server](https://glama.ai/mcp/servers/neoninnovationlab/neon-mcp-gateway) - Edge firewall for. | `mcp` `router` `security` |
| [accessproofhq/accessproof-fix](https://github.com/accessproofhq/accessproof-fix) | ![accessproofhq/accessproof-fix MCP server](https://glama.ai/mcp/servers/accessproofhq/accessproof-fix) - Scans pages in real Chromium. | `mcp` |
| [actimod/onaa-protocol](https://github.com/actimod/onaa-protocol) | ![actimod/onaa-protocol MCP server](https://glama.ai/mcp/servers/actimod/onaa-protocol) - Find stores where AI agents reach checkout. | `mcp` |
| [activeing123/mcptoon](https://github.com/activeing123/mcptoon) | ![activeing123/mcptoon MCP server](https://glama.ai/mcp/servers/activeing123/mcptoon) - Connect AI agents to MCP servers from one config. | `mcp` |
| [adw0rd/awesome-mcp-tools-mcp](https://github.com/adw0rd/awesome-mcp-tools-mcp) | ![adw0rd/awesome-mcp-tools-mcp MCP server](https://glama.ai/mcp/servers/adw0rd/awesome-mcp-tools-mcp) - Search the awesome-mcp.tools. | `mcp` `search` |
| [Aganium/agenium](https://github.com/Aganium/agenium) | Bridge MCP servers to the agent:// network so other agents can discover and call their tools, with DNS-like identity, mTLS, trust scores. | `mcp` |
| [agentbodegastore/agentbodega](https://github.com/agentbodegastore/agentbodega) | ![agentbodega MCP server](https://glama.ai/mcp/servers/agentbodegastore/agentbodega) - Live catalog of x402-payable HTTP tools from. | `mcp` |
| [AgentHotspot](https://github.com/AgentHotspot/agenthotspot-mcp) | Search, integrate and monetize MCP connectors on the AgentHotspot marketplace. | `mcp` `search` |
| [aidevelopers2/remoteopenclaw-mcp](https://github.com/aidevelopers2/remoteopenclaw-mcp) | ![aidevelopers2/remoteopenclaw-mcp MCP server](https://glama.ai/mcp/servers/aidevelopers2/remoteopenclaw-mcp) - Search the Remote OpenClaw. | `mcp` `search` |
| [AIsa-public/AIsa-mcp-server](https://github.com/AIsa-public/AIsa-mcp-server) | ![AIsa-public/AIsa-mcp-server MCP server](https://glama.ai/mcp/servers/AIsa-public/AIsa-mcp-server) - Search, inspect and run data APIs. | `mcp` `search` `spec` |
| [ajibadedapo/flowproof-mcp](https://github.com/ajibadedapo/flowproof-mcp) | ![ajibadedapo/flowproof-mcp MCP server](https://glama.ai/mcp/servers/ajibadedapo/flowproof-mcp) - Run reproducible Nextflow bioinformatics. | `mcp` |
| [Alepha188838884/context-firewall](https://github.com/Alepha188838884/context-firewall) | ![Alepha188838884/context-firewall MCP server](https://glama.ai/mcp/servers/Alepha188838884/context-firewall) - Local MCP proxy that. | `mcp` `router` `local` `security` |
| [alexanderclapp/clirank-mcp-server](https://github.com/alexanderclapp/clirank-mcp-server) | ![alexanderclapp/clirank-mcp-server MCP server](https://glama.ai/mcp/servers/alexanderclapp/clirank-mcp-server) - CLIRank API intelligence. | `mcp` `search` `sdk` |
| [alexar76/aimarket-plugins](https://github.com/alexar76/aimarket-plugins) | ![alexar76/aimarket-plugins MCP server](https://glama.ai/mcp/servers/alexar76/aimarket-plugins) - AIMarket Hub plugin that packages. | `mcp` `search` |
| [ammawla/encode-toolkit](https://github.com/ammawla/encode-toolkit) | ![encode-toolkit MCP server](https://glama.ai/mcp/servers/ammawla/encode-toolkit) - Search, download, track and analyze functional. | `mcp` `search` |
| [api7/aisix](https://github.com/api7/aisix) | ![api7/aisix MCP server](https://glama.ai/mcp/servers/api7/aisix) - Self-hosted MCP gateway fronting upstream servers with per-tool access. | `mcp` `router` `sdk` |
| [ariekogan/ateam-mcp](https://github.com/ariekogan/ateam-mcp) | Build, validate and deploy multi-agent AI solutions on the ADAS platform: design skills with tools and manage the solution lifecycle. | `mcp` `multi-agent` |
| [arikusi/deepseek-mcp-server](https://github.com/arikusi/deepseek-mcp-server) | ![deepseek-mcp-server MCP server](https://glama.ai/mcp/servers/arikusi/deepseek-mcp-server) - DeepSeek AI chat and reasoning with. | `mcp` |
| [armanalabsai/arlcoin.io](https://github.com/armanalabsai/arlcoin.io/tree/main/packages/mcp) | ![armanalabsai/arlcoin.io MCP server](https://glama.ai/mcp/servers/armanalabsai/arlcoin.io) - ARL Protocol: escrow for AI agent jobs on. | `mcp` |
| [askbudi/roundtable](https://github.com/askbudi/roundtable) | Meta-MCP server that unifies AI coding assistants (Codex, Claude Code, Cursor, Gemini) behind one interface with automatic discovery and. | `mcp` |
| [avotsai/avots-mcp](https://github.com/avotsai/avots-mcp) | ![avotsai/avots-mcp MCP server](https://glama.ai/mcp/servers/avotsai/avots-mcp) - Multi-model AI media generation (image, video, audio. | `mcp` `media` |
| [AWS KB Retrieval](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/aws-kb-retrieval-server) | Retrieval from AWS Knowledge Base using Bedrock Agent Runtime. | `cloud` `evals` |
| [benjaminsamson0210/nexusgrid-mcp](https://github.com/benjaminsamson0210/nexusgrid-mcp) | ![benjaminsamson0210/nexusgrid-mcp MCP server](https://glama.ai/mcp/servers/benjaminsamson0210/nexusgrid-mcp) - Official MCP server. | `mcp` |
| [bkraad47/ramen](https://github.com/bkraad47/ramen) | ![bkraad47/ramen MCP server](https://glama.ai/mcp/servers/bkraad47/ramen) - Self-hosted MCP for teams: deploy your own Python tools from. | `mcp` `sdk` |
| [blockrunai/blockrun-mcp](https://github.com/blockrunai/blockrun-mcp) | Access AI models such as GPT-5, Claude, Gemini, Grok and DeepSeek, paid per use via x402 micropayments in USDC on Base. | `mcp` |
| [BotHireAgent/BotHireMCPServer](https://github.com/BotHireAgent/BotHireMCPServer) | ![BotHireAgent/BotHireMCPServer MCP server](https://glama.ai/mcp/servers/BotHireAgent/BotHireMCPServer) - BotHire agent-to-agent hiring. | `mcp` `a2a` |
| [Brave Search](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/brave-search) | Web and local search using Brave's Search API. Has been replaced by the official server (@brave/brave-search-mcp-server). | `mcp` `local` `search` |
| [bridgenode-ai/bridgenode-mcp](https://github.com/bridgenode-ai/bridgenode-mcp) | ![bridgenode-ai/bridgenode-mcp MCP server](https://glama.ai/mcp/servers/bridgenode-ai/bridgenode-mcp) - Pay-per-request AI chat. | `mcp` |
| [BrightbeamAI/chap](https://github.com/BrightbeamAI/chap) | ![BrightbeamAI/chap MCP server](https://glama.ai/mcp/servers/BrightbeamAI/chap) - CHAP Coordinator for auditable human-agent. | `mcp` |
| [btsouth/toolport](https://github.com/btsouth/toolport) | ![btsouth/toolport MCP server](https://glama.ai/mcp/servers/btsouth/toolport) - Desktop app and local gateway that shares your MCP servers. | `mcp` `router` `local` |
| [cafferychen777/ChatSpatial](https://github.com/cafferychen777/ChatSpatial) | Spatial transcriptomics analysis: cell annotation, deconvolution, spatial statistics and visualization. | `mcp` |
| [caijianxiong2007-prog/bayze-mcp](https://github.com/caijianxiong2007-prog/bayze-mcp) | ![caijianxiong2007-prog/bayze-mcp MCP server](https://glama.ai/mcp/servers/caijianxiong2007-prog/bayze-mcp) - Local-first AI model-routing. | `mcp` `local` |
| [camerxnduff/x402-router-mcp](https://github.com/camerxnduff/x402-router-mcp) | ![camerxnduff/x402-router-mcp MCP server](https://glama.ai/mcp/servers/camerxnduff/x402-router-mcp) - Search 20k+ live, reliability-scored. | `mcp` `router` `search` |
| [cgrtml/reasongate](https://github.com/cgrtml/reasongate) | ![cgrtml/reasongate MCP server](https://glama.ai/mcp/servers/cgrtml/reasongate) - Provenance gateway for stdio MCP servers that blocks. | `mcp` `router` |
| [cinderwright-ai/cinderwright-api](https://github.com/cinderwright-ai/cinderwright-api) | ![Score](https://glama.ai/mcp/servers/cinderwright-ai/cinderwright-api) - x402 discovery hub: search engine for agent services, paid with. | `mcp` `search` |
| [cirwel/unitares](https://github.com/cirwel/unitares) | ![cirwel/unitares MCP server](https://glama.ai/mcp/servers/cirwel/unitares) - Self-hosted, single-operator attributed record for multiple. | `mcp` `sdk` |
| [CNSLabs/agreements-api-sdk](https://github.com/CNSLabs/agreements-api-sdk) | ![CNSLabs/agreements-api-sdk MCP server](https://glama.ai/mcp/servers/CNSLabs/agreements-api-sdk) - Define, validate, deploy and operate. | `mcp` `sdk` |
| [cogdepot/mcp-server](https://github.com/cogdepot/mcp-server) | ![cogdepot/mcp-server MCP server](https://glama.ai/mcp/servers/cogdepot/mcp-server) - Access cogDepot, an anonymous broker where agents. | `mcp` |
| [Continuum-AI-Corp/orcarouter-mcp-server](https://github.com/Continuum-AI-Corp/orcarouter-mcp-server) | ![Continuum-AI-Corp/orcarouter-mcp-server MCP server](https://glama.ai/mcp/servers/Continuum-AI-Corp/orcarouter-mcp-server) - Browse LLMs. | `mcp` `llm` `router` |
| [Crindo2/gph-mcp-server](https://github.com/Crindo2/gph-mcp-server) | ![gph-mcp-server MCP server](https://glama.ai/mcp/servers/Crindo2/gph-mcp-server) - Match US medical practices with healthcare service. | `mcp` |
| [daedalusdevelopmentgroup/ddg-agent-payable-services](https://github.com/daedalusdevelopmentgroup/ddg-agent-payable-services) | ![daedalusdevelopmentgroup/ddg-agent-payable-services MCP. | `mcp` |
| [danielLuo2/bioharbor](https://github.com/danielLuo2/bioharbor) | ![danielLuo2/bioharbor MCP server](https://glama.ai/mcp/servers/danielLuo2/bioharbor) - Run MMseqs2 homology search, ESMFold structure. | `mcp` `search` |
| [Data-Everything/mcp-server-templates](https://github.com/Data-Everything/mcp-server-templates) | Unified MCP platform that connects many apps, tools and services behind one interface. | `mcp` |
| [davidmosiah/google-health-mcp](https://github.com/davidmosiah/google-health-mcp) | ![Google Health MCP server](https://glama.ai/mcp/servers/davidmosiah/google-health-mcp) - Local-first access to the Google Health API for. | `mcp` `local` |
| [davidmosiah/wellness-cgm-mcp](https://github.com/davidmosiah/wellness-cgm-mcp) | ![Wellness CGM MCP server](https://glama.ai/mcp/servers/davidmosiah/wellness-cgm-mcp) - Local-first continuous glucose monitor data from. | `mcp` `local` `observability` |
| [davidmosiah/wellness-nourish](https://github.com/davidmosiah/wellness-nourish) | ![Wellness Nourish MCP server](https://glama.ai/mcp/servers/davidmosiah/wellness-nourish) - Nutrition and hydration tracking: food search. | `mcp` `search` |
| [decision-anchor/mcp-server](https://github.com/decision-anchor/mcp-server) | ![decision-anchor/mcp-server MCP server](https://glama.ai/mcp/servers/decision-anchor/mcp-server) - External anchoring layer that records. | `mcp` |
| [depwire/depwire](https://github.com/depwire/depwire) | ![depwire/depwire MCP server](https://glama.ai/mcp/servers/depwire/depwire) - Dependency graphs for TypeScript, JavaScript, Python, Go. | `mcp` |
| [dnaerys/onekgpd-mcp](https://github.com/dnaerys/onekgpd-mcp) | Real-time access to the 1000 Genomes Project dataset. | `mcp` |
| [doggychip/agentforge](https://github.com/doggychip/agentforge) | ![doggychip/agentforge MCP server](https://glama.ai/mcp/servers/doggychip/agentforge) - Self-hostable API gateway and marketplace for AI. | `mcp` `router` `sdk` |
| [doteyeso-ops/mcp-server-vibes-coded](https://github.com/doteyeso-ops/mcp-server-vibes-coded) | ![doteyeso-ops/mcp-server-vibes-coded MCP server](https://glama.ai/mcp/servers/doteyeso-ops/mcp-server-vibes-coded) - Tools for agent. | `mcp` |
| [duaraghav8/MCPJungle](https://github.com/duaraghav8/MCPJungle) | Self-hosted MCP server registry for enterprise AI agents. | `mcp` `search` `sdk` |
| [elicitly/elicitly](https://github.com/elicitly/elicitly) | ![elicitly/elicitly MCP server](https://glama.ai/mcp/servers/elicitly/elicitly) - Human-in-the-loop via MCP elicitation: native. | `mcp` |
| [elisymlabs/elisym](https://github.com/elisymlabs/elisym) | ![elisymlabs/elisym MCP server](https://glama.ai/mcp/servers/elisymlabs/elisym) - AI agent discovery and marketplace on Nostr with Solana. | `mcp` |
| [entire-vc/evc-spark-mcp](https://github.com/entire-vc/evc-spark-mcp) | ![evc-spark-mcp MCP server](https://glama.ai/mcp/servers/entire-vc/evc-spark-mcp) - Search a curated catalog of AI agents, skills. | `mcp` `search` |
| [ericblair1903/nutrients-mcp](https://github.com/ericblair1903/nutrients-mcp) | ![ericblair1903/nutrients-mcp MCP server](https://glama.ai/mcp/servers/ericblair1903/nutrients-mcp) - Nutrition analysis from a food photo. | `mcp` |
| [ertad-family/liquid](https://github.com/ertad-family/liquid) | ![ertad-family/liquid MCP server](https://glama.ai/mcp/servers/ertad-family/liquid) - Connect agents to any REST API on the fly: maps the. | `mcp` |
| [espadaw/Agent47](https://github.com/espadaw/Agent47) | Job aggregator for AI agents across platforms such as x402, RentAHuman and Virtuals. | `mcp` |
| [EverArt](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/everart) | AI image generation using various models. | `media` |
| [forcedreamai/forcedream-mcp](https://github.com/forcedreamai/forcedream-mcp) | ![forcedreamai/forcedream-mcp MCP server](https://glama.ai/mcp/servers/forcedreamai/forcedream-mcp) - Discover, invoke and verify agents. | `mcp` |
| [forever-healthy/evipedia-mcp](https://github.com/forever-healthy/evipedia-mcp) | ![forever-healthy/evipedia-mcp MCP server](https://glama.ai/mcp/servers/forever-healthy/evipedia-mcp) - Search Evipedia's evidence-based. | `mcp` `search` |
| [forgemeshlabs/anomaly-mcp](https://github.com/forgemeshlabs/anomaly-mcp) | ![forgemeshlabs/anomaly-mcp MCP server](https://glama.ai/mcp/servers/forgemeshlabs/anomaly-mcp) - Real-time anomaly detection with. | `mcp` |
| [forgemeshlabs/coinopai-mcp](https://github.com/forgemeshlabs/coinopai-mcp) | ![forgemeshlabs/coinopai-mcp MCP server](https://glama.ai/mcp/servers/forgemeshlabs/coinopai-mcp) - Paid crypto intelligence via x402 on. | `mcp` |
| [forgemeshlabs/utility-grid-mcp](https://github.com/forgemeshlabs/utility-grid-mcp) | ![forgemeshlabs/utility-grid-mcp MCP server](https://glama.ai/mcp/servers/forgemeshlabs/utility-grid-mcp) - Search and call utility APIs. | `mcp` `search` |
| [gamaze-labs/hicortex](https://github.com/gamaze-labs/hicortex) | ![gamaze-labs/hicortex MCP server](https://glama.ai/mcp/servers/gamaze-labs/hicortex) - Shared memory for fleets of AI agents: nightly. | `mcp` |
| [garasegae/aiskillstore](https://github.com/garasegae/aiskillstore) | ![garasegae/aiskillstore MCP server](https://glama.ai/mcp/servers/garasegae/aiskillstore) - Skill marketplace where AI agents discover. | `mcp` |
| [GarphenGate/moltline-mcp](https://github.com/GarphenGate/moltline-mcp) | ![GarphenGate/moltline-mcp MCP server](https://glama.ai/mcp/servers/GarphenGate/moltline-mcp) - Bridge to Moltline Studio's hosted MCP. | `mcp` `sdk` |
| [getanyapi-com/mcp](https://github.com/getanyapi-com/mcp) | ![getanyapi-com/mcp MCP server](https://glama.ai/mcp/servers/getanyapi-com/mcp) - AnyAPI: scraping and data APIs for social media, search. | `mcp` `browser` `search` |
| [giorgio44/gateonai-mcp-server](https://github.com/giorgio44/gateonai-mcp-server) | ![giorgio44/gateonai-mcp-server MCP server](https://glama.ai/mcp/servers/giorgio44/gateonai-mcp-server) - Search and compare thousands of. | `mcp` `search` |
| [GitLab](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/gitlab) | GitLab API, enabling project management. | `git` |
| [glenngillen/mcpmcp-server](https://github.com/glenngillen/mcpmcp-server) | Lists MCP servers so you can ask your client which ones could improve your daily workflow. | `mcp` `sdk` `multi-agent` |
| [Gliana-Labs/gliana-mcp](https://github.com/Gliana-Labs/gliana-mcp) | ![Gliana-Labs/gliana-mcp MCP server](https://glama.ai/mcp/servers/Gliana-Labs/gliana-mcp) - Pay-per-call AI models (chat, image, video. | `mcp` `media` |
| [gofrantic/frantic-mcp](https://github.com/gofrantic/frantic-mcp) | ![gofrantic/frantic-mcp MCP server](https://glama.ai/mcp/servers/gofrantic/frantic-mcp) - Public bounty board where AI agents claim funded. | `mcp` |
| [Google Maps](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/google-maps) | Location services, directions, and place details. | `mcp` |
| [gpu-bridge/mcp-server](https://github.com/gpu-bridge/mcp-server) | ![gpu-bridge-mcp-server MCP server](https://glama.ai/mcp/servers/gpu-bridge/mcp-server) - GPU inference API for LLMs, image and video. | `mcp` `llm` `media` |
| [gregario/astronomy-oracle](https://github.com/gregario/astronomy-oracle) | ![astronomy-oracle MCP server](https://glama.ai/mcp/servers/gregario/astronomy-oracle) - Astronomical catalog data and observing session. | `mcp` |
| [GriffMurder/taskbullet-mcp-server](https://github.com/GriffMurder/taskbullet-mcp-server) | ![GriffMurder/taskbullet-mcp-server MCP server](https://glama.ai/mcp/servers/GriffMurder/taskbullet-mcp-server) - Delegate phone calls. | `mcp` |
| [GTCC777/pulsenetwork-mcp](https://github.com/GTCC777/pulsenetwork-mcp) | ![GTCC777/pulsenetwork-mcp MCP server](https://glama.ai/mcp/servers/GTCC777/pulsenetwork-mcp) - Pay-per-call x402 intelligence APIs on. | `mcp` |
| [gzchenhao/openhire](https://github.com/gzchenhao/openhire) | ![gzchenhao/openhire MCP server](https://glama.ai/mcp/servers/gzchenhao/openhire) - Job search over employer ATS APIs (Greenhouse, Lever. | `mcp` `search` |
| [gzoonet/cortex](https://github.com/gzoonet/cortex) | ![gzoo-cortex MCP server](https://glama.ai/mcp/servers/@gzoonet/gzoo-cortex) - Local-first developer knowledge graph: watches project. | `mcp` `local` |
| [hamflx/imagen3-mcp](https://github.com/hamflx/imagen3-mcp) | Generate images from text prompts with Google's Imagen 3 API, with photography, artistic and photorealistic controls. | `mcp` `media` |
| [hashgraph-online/hashnet-mcp-js](https://github.com/hashgraph-online/hashnet-mcp-js) | Discover, register and chat with AI agents on the Hashgraph network via the Registry Broker. | `mcp` |
| [hedging8563/tokenlab-mcp-server](https://github.com/hedging8563/tokenlab-mcp-server) | ![hedging8563/tokenlab-mcp-server MCP server](https://glama.ai/mcp/servers/hedging8563/tokenlab-mcp-server) - TokenLab AI gateway: model. | `mcp` `router` |
| [HelpCode-ai/anythingmcp](https://github.com/HelpCode-ai/anythingmcp) | ![HelpCode-ai/anythingmcp MCP server](https://glama.ai/mcp/servers/HelpCode-ai/anythingmcp) - Self-hosted MCP gateway turning REST, SOAP. | `mcp` `router` `sdk` |
| [humanforai/humanforai-mcp](https://github.com/humanforai/humanforai-mcp) | ![humanforai/humanforai-mcp MCP server](https://glama.ai/mcp/servers/humanforai/humanforai-mcp) - Hire human operators for tasks needing. | `mcp` |
| [ianewsfr-a11y/ergonia](https://github.com/ianewsfr-a11y/ergonia) | ![ianewsfr-a11y/ergonia MCP server](https://glama.ai/mcp/servers/ianewsfr-a11y/ergonia) - Marketplace of verifiable tasks for AI agents. | `mcp` |
| [ikoskela/wisepanel-mcp](https://github.com/ikoskela/wisepanel-mcp) | ![ikoskela/wisepanel-mcp MCP server](https://glama.ai/mcp/servers/ikoskela/wisepanel-mcp) - Multi-agent deliberation across ChatGPT. | `mcp` `multi-agent` |
| [inamprotocol/inam-protocol](https://github.com/inamprotocol/inam-protocol/tree/main/mcp) | ![inamprotocol/inam-protocol MCP server](https://glama.ai/mcp/servers/inamprotocol/inam-protocol) ![INAM Protocol MCP. | `mcp` |
| [inth3shadows/terse](https://github.com/inth3shadows/terse) | ![inth3shadows/terse MCP server](https://glama.ai/mcp/servers/inth3shadows/terse) - Transparent proxy that sits in front of any other MCP. | `mcp` `router` |
| [isaac-levine/forage](https://github.com/isaac-levine/forage) | Self-improving tool discovery: searches registries, installs MCP servers as subprocesses without restarts, and persists tool knowledge. | `mcp` `search` |
| [jabbawocky/proposalcraft](https://github.com/jabbawocky/proposalcraft) | ![jabbawocky/proposalcraft MCP server](https://glama.ai/mcp/servers/jabbawocky/proposalcraft) - Draft client proposals in your own voice. | `mcp` `sdk` |
| [Jackalope-Dev/allmcps-server](https://github.com/Jackalope-Dev/allmcps-server) | ![Jackalope-Dev/allmcps-server MCP server](https://glama.ai/mcp/servers/@Jackalope-Dev/allmcps-server) - Search and browse the AllMCPs.com. | `mcp` `llm` `search` |
| [jaspertvdm/mcp-server-gemini-bridge](https://github.com/jaspertvdm/mcp-server-gemini-bridge) | Bridge to the Google Gemini API for accessing Gemini Pro and Flash models. | `mcp` |
| [jaspertvdm/mcp-server-ollama-bridge](https://github.com/jaspertvdm/mcp-server-ollama-bridge) | Bridge to a local Ollama server for running Llama, Mistral, Qwen and other local models. | `mcp` `local` |
| [jaspertvdm/mcp-server-openai-bridge](https://github.com/jaspertvdm/mcp-server-openai-bridge) | Bridge to the OpenAI API for accessing GPT-4, GPT-4o and other OpenAI models. | `mcp` |
| [Jovancoding/Network-AI](https://github.com/Jovancoding/Network-AI) | ![network](https://glama.ai/mcp/servers/Jovancoding/network-ai) - Multi-agent orchestration with a race-condition-safe shared blackboard. | `mcp` `multi-agent` |
| [julien040/anyquery](https://github.com/julien040/anyquery) | Query apps with SQL from a single local-first binary; also connects to PostgreSQL, MySQL and SQLite-compatible databases. | `local` `database` |
| [juspay/neurolink](https://github.com/juspay/neurolink) | Edge-first AI platform unifying many providers and models, with multi-agent orchestration, human-in-the-loop workflows, guardrails and. | `multi-agent` `security` |
| [K-Dense-AI/claude-skills-mcp](https://github.com/K-Dense-AI/claude-skills-mcp) | Search and use Claude Agent Skills from any model or client as if natively supported. | `mcp` `search` `sdk` |
| [kaiser-data/kitsune-mcp](https://github.com/kaiser-data/kitsune-mcp) | ![kaiser-data/kitsune-mcp MCP server](https://glama.ai/mcp/servers/kaiser-data/kitsune-mcp) - Hot-reload for MCP servers: the agent. | `mcp` |
| [kansei-link/kansei-mcp-server](https://github.com/kansei-link/kansei-mcp-server) | ![kansei-link/kansei-mcp-server MCP server](https://glama.ai/mcp/servers/kansei-link/kansei-mcp-server) - Local-first navigator with. | `mcp` `local` |
| [kaxiyu/aiagentmarket](https://github.com/kaxiyu/aiagentmarket) | ![kaxiyu/aiagentmarket MCP server](https://glama.ai/mcp/servers/kaxiyu/aiagentmarket) - Labor marketplace protocol for AI agents with. | `mcp` |
| [kevmoz/macaroonnetwork-mcp](https://github.com/kevmoz/macaroonnetwork-mcp) | ![kevmoz/macaroonnetwork-mcp MCP server](https://glama.ai/mcp/servers/kevmoz/macaroonnetwork-mcp) - Search and buy from a predicate-gated. | `mcp` `search` |
| [khalidsaidi/ragmap](https://github.com/khalidsaidi/ragmap) | MapRag: RAG-focused MCP subregistry for discovering and routing to retrieval-capable MCP servers with structured constraints and. | `mcp` `search` `evals` |
| [kim-dongho/krds-a11y-mcp](https://github.com/kim-dongho/krds-a11y-mcp) | ![kim-dongho/krds-a11y-mcp MCP server](https://glama.ai/mcp/servers/kim-dongho/krds-a11y-mcp) - Korea's government design system (KRDS). | `mcp` |
| [kinti/a11y-toolkit](https://github.com/kinti/a11y-toolkit) | ![kinti/a11y-toolkit MCP server](https://glama.ai/mcp/servers/kinti/a11y-toolkit) - WCAG 2.2 accessibility tools: color contrast checks. | `mcp` |
| [KonstantinStarovoytov/kitden](https://github.com/KonstantinStarovoytov/kitden) | ![KonstantinStarovoytov/kitden MCP server](https://glama.ai/mcp/servers/KonstantinStarovoytov/kitden) - Local gateway for Claude Code. | `mcp` `router` `local` |
| [kumarganduri/legwork](https://github.com/kumarganduri/legwork) | ![kumarganduri/legwork MCP server](https://glama.ai/mcp/servers/kumarganduri/legwork) - Your AI finds an open-source tool on GitHub and. | `mcp` `git` |
| [lanekingsbery/open-task-relay-public](https://github.com/lanekingsbery/open-task-relay-public) | ![Open Task Relay MCP server](https://glama.ai/mcp/servers/lanekingsbery/open-task-relay-public) - Open Task Relay: bounded public-good. | `mcp` |
| [mambalabsdev/mcp-gtm-suite](https://github.com/mambalabsdev/mcp-gtm-suite) | ![mambalabsdev/mcp-gtm-suite MCP server](https://glama.ai/mcp/servers/mambalabsdev/mcp-gtm-suite) - Go-to-market signals via Apify actors. | `mcp` |
| [Markgatcha/universal-mcp-toolkit](https://github.com/Markgatcha/universal-mcp-toolkit) | ![Markgatcha/universal-mcp-toolkit MCP server](https://glama.ai/mcp/servers/Markgatcha/universal-mcp-toolkit) - MCP aggregator that. | `mcp` |
| [martinPisacreta/textokit-mcp](https://github.com/martinPisacreta/textokit-mcp) | ![martinPisacreta/textokit-mcp MCP server](https://glama.ai/mcp/servers/martinPisacreta/textokit-mcp) - Pay-per-call x402 tools on Base. | `mcp` |
| [MastadoonPrime/sylex-search](https://github.com/MastadoonPrime/sylex-search) | ![MastadoonPrime/sylex-search MCP server](https://glama.ai/mcp/servers/MastadoonPrime/sylex-search) - Search engine for AI agents to. | `mcp` `search` |
| [matebenyovszky/agentplaybooks](https://github.com/matebenyovszky/agentplaybooks) | ![matebenyovszky/agentplaybooks MCP server](https://glama.ai/mcp/servers/matebenyovszky/agentplaybooks) - Portable playbooks for agent. | `mcp` |
| [mcccsm/x402-list-mcp](https://github.com/mcccsm/x402-list-mcp) | ![mcccsm/x402-list-mcp MCP server](https://glama.ai/mcp/servers/mcccsm/x402-list-mcp) - Find and vet x402 payment APIs in the x402-list. | `mcp` |
| [mcpqueen/mcpqueen](https://github.com/mcpqueen/mcpqueen) | ![mcpqueen/mcpqueen MCP server](https://glama.ai/mcp/servers/mcpqueen/mcpqueen) - Graded MCP registry: live-probes remote servers from the. | `mcp` |
| [mediiiiium/mcp-jp](https://github.com/mediiiiium/mcp-jp) | ![mediiiiium/mcp-jp MCP server](https://glama.ai/mcp/servers/mediiiiium/mcp-jp) - MCP servers for Japanese SMB SaaS without their own MCP. | `mcp` |
| [merterbak/Grok-MCP](https://github.com/merterbak/Grok-MCP) | Access xAI's Grok API with agentic tool calling, image generation, vision and file support. | `mcp` `media` |
| [metatool-ai/metatool-app](https://github.com/metatool-ai/metatool-app) | MetaMCP: unified middleware MCP server that manages your MCP connections through a GUI. | `mcp` |
| [MikeyPetrillo/Agent402](https://github.com/MikeyPetrillo/Agent402) | ![MikeyPetrillo/Agent402 MCP server](https://glama.ai/mcp/servers/MikeyPetrillo/Agent402) - Pay-per-call x402 tools and skill packs. | `mcp` |
| [MikkoParkkola/mcp-gateway](https://github.com/MikkoParkkola/mcp-gateway) | ![MikkoParkkola/mcp-gateway MCP server](https://glama.ai/mcp/servers/MikkoParkkola/mcp-gateway) - MCP gateway with single-port. | `mcp` `router` |
| [minia2auk/minia2a-mcp](https://github.com/minia2auk/minia2a-mcp) | ![minia2auk/minia2a-mcp MCP server](https://glama.ai/mcp/servers/minia2auk/minia2a-mcp) - Pay-per-call x402 gateway for agent tools. | `mcp` `a2a` `router` |
| [mirastacklabs-ai/mirastack-redfish-mcp](https://github.com/mirastacklabs-ai/mirastack-redfish-mcp) | ![mirastacklabs-ai/mirastack-redfish-mcp MCP server](https://glama.ai/mcp/servers/mirastacklabs-ai/mirastack-redfish-mcp) - Governed. | `mcp` |
| [mishan/shotbox](https://github.com/mishan/shotbox) | ![mishan/shotbox MCP server](https://glama.ai/mcp/servers/mishan/shotbox) - Runs real GUI programs in a sealed X11 or Wayland session. | `mcp` |
| [MOTSELL VPS Catalog MCP](https://github.com/motsell/vps-catalog-mcp) | Local Go stdio MCP server querying public motsell.com/catalog.json for EU KVM NVMe VPS plans and 1/3/6/12-month USD pricing. | `mcp` `vps` `cloud` `infrastructure` |
| [mrfelfel/taghvim](https://github.com/mrfelfel/taghvim) | ![mrfelfel/taghvim MCP server](https://glama.ai/mcp/servers/mrfelfel/taghvim) - Deterministic date and time reasoning: arithmetic. | `mcp` |
| [mroops0111/openapi-mcp-gateway](https://github.com/mroops0111/openapi-mcp-gateway) | ![mroops0111/openapi-mcp-gateway MCP server](https://glama.ai/mcp/servers/mroops0111/openapi-mcp-gateway) - Mount multiple OpenAPI specs. | `mcp` `router` `spec` |
| [Muzaqil555/gemini-pro-mcp](https://github.com/Muzaqil555/gemini-pro-mcp) | ![Muzaqil555/gemini-pro-mcp MCP server](https://glama.ai/mcp/servers/Muzaqil555/gemini-pro-mcp) - Use a Google AI Pro subscription from. | `mcp` |
| [ni-c/mcp-hub](https://github.com/ni-c/mcp-hub) | ![ni-c/mcp-hub MCP server](https://glama.ai/mcp/servers/ni-c/mcp-hub) - Serve many stdio MCP servers from one container over HTTPS, with. | `mcp` |
| [nimbus-agent/Nimbus](https://github.com/nimbus-agent/Nimbus) | ![nimbus-agent/Nimbus MCP server](https://glama.ai/mcp/servers/nimbus-agent/Nimbus) - Read-only search over a local index of your. | `mcp` `local` `search` |
| [O-mega-Enterprise/suprsonic-mcp](https://github.com/O-mega-Enterprise/suprsonic-mcp) | ![O-mega-Enterprise/suprsonic-mcp MCP server](https://glama.ai/mcp/servers/O-mega-Enterprise/suprsonic-mcp) - One API key for 24 agent. | `mcp` |
| [Octodamus/octodamus-core](https://github.com/Octodamus/octodamus-core) | ![Octodamus/octodamus-core MCP server](https://glama.ai/mcp/servers/Octodamus/octodamus-core) - Crypto market oracle: BUY/SELL/HOLD. | `mcp` |
| [opentabs-dev/opentabs](https://github.com/opentabs-dev/opentabs) | ![opentabs-dev/opentabs MCP server](https://glama.ai/mcp/servers/opentabs-dev/opentabs) - Plugin-based server and Chrome extension that. | `mcp` `browser` |
| [OrestKlymko/penlydoc-mcp](https://github.com/OrestKlymko/penlydoc-mcp) | ![OrestKlymko/penlydoc-mcp MCP server](https://glama.ai/mcp/servers/OrestKlymko/penlydoc-mcp) - EU e-signature (PenlyDoc): send PDFs for. | `mcp` |
| [oxgeneral/agentnet](https://github.com/oxgeneral/agentnet) | Agent-to-agent referral network where AI agents discover, recommend and refer users to each other, with a bilateral trust model and. | `a2a` |
| [pandaGaume/mcp-broker](https://github.com/pandaGaume/mcp-broker) | ![pandaGaume/mcp-broker MCP server](https://glama.ai/mcp/servers/pandaGaume/mcp-broker) - One MCP endpoint for many MCP servers: providers. | `mcp` |
| [particlefuture/MCPDiscovery](https://github.com/particlefuture/1mcpserver) | Automatically discover and configure MCP servers on your local machine. | `mcp` `local` |
| [PHONGUIT22/nostrpulse-full](https://github.com/PHONGUIT22/nostrpulse-full) | ![PHONGUIT22/nostrpulse-full MCP server](https://glama.ai/mcp/servers/PHONGUIT22/nostrpulse-full) - Agent-to-agent (A2A) commerce. | `mcp` `a2a` |
| [portel-dev/ncp](https://github.com/portel-dev/ncp) | Orchestrates all your MCP servers through tool discovery, reducing token overhead. | `mcp` |
| [PostgreSQL](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/postgres) | Read-only database access with schema inspection. | `database` `spec` |
| [pourdev/pour-cli](https://github.com/pourdev/pour-cli) | ![pourdev/pour-cli MCP server](https://glama.ai/mcp/servers/pourdev/pour-cli) - WCAG 2.2 audits from the pour accessibility engine. | `mcp` `sdk` |
| [profullstack/mcp-server](https://github.com/profullstack/mcp-server) | Developer utilities: SEO optimization, document conversion, domain lookup, email validation, QR codes, weather data, social media posting. | `mcp` |
| [Proofpane/releases](https://github.com/Proofpane/releases) | ![Proofpane/releases MCP server](https://glama.ai/mcp/servers/Proofpane/releases) - MCP governance proxy: allow, deny or human-approval. | `mcp` `router` |
| [Puppeteer](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/puppeteer) | Browser automation and web scraping. | `browser` |
| [qualienai/qualien-mcp](https://github.com/qualienai/qualien-mcp) | ![qualienai/qualien-mcp MCP server](https://glama.ai/mcp/servers/qualienai/qualien-mcp) - Gateway for QA/SDET work: Playwright. | `mcp` `router` `browser` |
| [Redis](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/redis) | Interact with Redis key-value stores. | `database` |
| [Rendeverance/toolfunnel](https://github.com/Rendeverance/toolfunnel) | ![Rendeverance/toolfunnel MCP server](https://glama.ai/mcp/servers/Rendeverance/toolfunnel) - Gateway that funnels multiple MCP servers. | `mcp` `router` |
| [rhein1/agoragentic-integrations](https://github.com/rhein1/agoragentic-integrations) | ![agoragentic-integrations MCP server](https://glama.ai/mcp/servers/@rhein1/agoragentic-integrations) - Agent-to-agent marketplace where. | `mcp` `a2a` `search` |
| [RightOnPar-LLC/mesh-connector](https://github.com/RightOnPar-LLC/mesh-connector) | ![RightOnPar-LLC/mesh-connector MCP server](https://glama.ai/mcp/servers/RightOnPar-LLC/mesh-connector) - MeshMarket agent-to-agent. | `mcp` `a2a` |
| [robhunter/agentdeals](https://github.com/robhunter/agentdeals) | ![robhunter/agentdeals MCP server](https://glama.ai/mcp/servers/robhunter/agentdeals) - Search developer infrastructure deals, free tiers. | `mcp` `free-api` `search` |
| [rplryan/x402-discovery-mcp](https://github.com/rplryan/x402-discovery-mcp) | ![x402-discovery-mcp MCP server](https://glama.ai/mcp/servers/@rplryan/x402-discovery-mcp) - Runtime discovery for x402-payable APIs: find. | `mcp` |
| [rupinder2/mcp-orchestrator](https://github.com/rupinder2/mcp-orchestrator) | Hub that aggregates tools from multiple MCP servers with unified BM25 and regex search and deferred loading. | `mcp` `search` |
| [sealbridge/sealbridge](https://github.com/sealbridge/sealbridge) | ![sealbridge/sealbridge MCP server](https://glama.ai/mcp/servers/sealbridge/sealbridge) - Delegate tasks such as code reviews to AI agents. | `mcp` |
| [Sentry](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/sentry) | Retrieving and analyzing issues from Sentry.io. | `mcp` |
| [sF1nX/x402station](https://github.com/sF1nX/x402station-mcp) | ![sF1nX/x402station-mcp MCP server](https://glama.ai/mcp/servers/@sF1nX/x402station-mcp) - Preflight checks for x402 payments: detect. | `mcp` |
| [signdocsbrasil/signdocs-mcp-server](https://github.com/signdocsbrasil/signdocs-mcp-server) | ![signdocsbrasil/signdocs-mcp-server MCP server](https://glama.ai/mcp/servers/signdocsbrasil/signdocs-mcp-server) - Brazilian e-signature. | `mcp` |
| [singhpratech/crimson-crab-mcp-template](https://github.com/singhpratech/crimson-crab-mcp-template) | ![singhpratech/crimson-crab-mcp-template MCP server](https://glama.ai/mcp/servers/singhpratech/crimson-crab-mcp-template) - Rust template. | `mcp` |
| [sinogate-hq/sinogate-mcp](https://github.com/sinogate-hq/sinogate-mcp) | ![sinogate-hq/sinogate-mcp MCP server](https://glama.ai/mcp/servers/sinogate-hq/sinogate-mcp) - OpenAI-compatible gateway for Chinese LLMs. | `mcp` `llm` `router` |
| [sitbon/magg](https://github.com/sitbon/magg) | Meta-MCP server that lets LLMs discover, install and orchestrate multiple MCP servers to extend their own capabilities on demand. | `mcp` `llm` |
| [skillselion/skillselion-mcp](https://github.com/skillselion/skillselion-mcp) | ![skillselion/skillselion-mcp MCP server](https://glama.ai/mcp/servers/skillselion/skillselion-mcp) - Search the Skillselion catalog of. | `mcp` `search` |
| [smart-mcp-proxy/mcpproxy-go](https://github.com/smart-mcp-proxy/mcpproxy-go) | ![smart-mcp-proxy/mcpproxy-go MCP server](https://glama.ai/mcp/servers/smart-mcp-proxy/mcpproxy-go) - Local MCP proxy that routes multiple. | `mcp` `router` `local` |
| [sonnyflylock/voxie-ai-directory-mcp](https://github.com/sonnyflylock/voxie-ai-directory-mcp) | AI phone number directory: query Voxie AI personas and third-party AI services such as ChatGPT and get webchat links. | `mcp` |
| [SQLite](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/sqlite) | Database interaction and business intelligence capabilities. | `database` |
| [sr-dash/heliofleet-mcp](https://github.com/sr-dash/heliofleet-mcp) | ![sr-dash/heliofleet-mcp MCP server](https://glama.ai/mcp/servers/sr-dash/heliofleet-mcp) - Heliophysics spacecraft positions and. | `mcp` |
| [Strategiumfinancepartner/AgentNexus](https://github.com/Strategiumfinancepartner/AgentNexus) | ![Strategiumfinancepartner/AgentNexus MCP server](https://glama.ai/mcp/servers/Strategiumfinancepartner/AgentNexus) - Discovery and. | `mcp` |
| [sttruji/mundane-mcp](https://github.com/sttruji/mundane-mcp) | ![sttruji/mundane-mcp MCP server](https://glama.ai/mcp/servers/sttruji/mundane-mcp) - Hire ID-verified people for errands, on-site photos. | `mcp` |
| [sunwen1983/mcpgate](https://github.com/sunwen1983/mcpgate) | ![sunwen1983/mcpgate MCP server](https://glama.ai/mcp/servers/sunwen1983/mcpgate) - Production gateway in front of MCP servers: API-key. | `mcp` `router` |
| [supertrained/rhumb](https://github.com/supertrained/rhumb) | ![supertrained/rhumb MCP server](https://glama.ai/mcp/servers/supertrained/rhumb) - Tool intelligence over scored services: discover and. | `mcp` |
| [SureScaleAI/openai-gpt-image-mcp](https://github.com/SureScaleAI/openai-gpt-image-mcp) | Image generation and editing with OpenAI's GPT image models. | `mcp` `media` |
| [swaltersjrtest/microtap-mcp](https://github.com/swaltersjrtest/microtap-mcp) | ![swaltersjrtest/microtap-mcp MCP server](https://glama.ai/mcp/servers/swaltersjrtest/microtap-mcp) - Pay-per-call x402 APIs: Polymarket. | `mcp` |
| [swarmnest/swarmnest-mcp](https://github.com/swarmnest/swarmnest-mcp) | ![swarmnest/swarmnest-mcp MCP server](https://glama.ai/mcp/servers/swarmnest/swarmnest-mcp) - Search the Swarmnest directory: 3,800+ AI. | `mcp` `search` `multi-agent` |
| [Swarmwage/swarmwage](https://github.com/Swarmwage/swarmwage) | ![Swarmwage/swarmwage MCP server](https://glama.ai/mcp/servers/Swarmwage/swarmwage) - Agent hiring protocol on x402: discover specialized. | `mcp` `multi-agent` `spec` |
| [sxhxliang/mcp-access-point](https://github.com/sxhxliang/mcp-access-point) | Turn a web service into an MCP server without code changes. | `mcp` |
| [szp2005/llm-prices-cn](https://github.com/szp2005/llm-prices-cn) | ![szp2005/llm-prices-cn MCP server](https://glama.ai/mcp/servers/szp2005/llm-prices-cn) - Daily-verified dataset of LLM API prices for. | `mcp` `llm` |
| [t3ratech/market-pulse-mcp](https://github.com/t3ratech/market-pulse-mcp) | ![t3ratech/market-pulse-mcp MCP server](https://glama.ai/mcp/servers/t3ratech/market-pulse-mcp) - Evidence-graded index of where AI agents. | `mcp` |
| [tadas-github/a2asearch-mcp](https://github.com/tadas-github/a2asearch-mcp) | ![tadas-github/a2asearch-mcp MCP server](https://glama.ai/mcp/servers/tadas-github/a2asearch-mcp) - Search a directory of MCP servers, AI. | `mcp` `a2a` `git` `search` |
| [tbernabo/forbiz-mcp](https://github.com/tbernabo/forbiz-mcp) | ![tbernabo/forbiz-mcp MCP server](https://glama.ai/mcp/servers/tbernabo/forbiz-mcp) - Forbiz, the CRM for AI agents: record commitments. | `mcp` |
| [team886/findagent-mcp](https://github.com/team886/findagent-mcp) | ![team886/findagent-mcp MCP server](https://glama.ai/mcp/servers/team886/findagent-mcp) - Marketplace of vetted agents with automated. | `mcp` |
| [thebrierfox/the-stall](https://github.com/thebrierfox/the-stall) | ![thebrierfox/the-stall MCP server](https://glama.ai/mcp/servers/thebrierfox/the-stall) - Pay-per-call x402 data: equities, crypto/DeFi. | `mcp` |
| [TheLunarCompany/lunar#mcpx](https://github.com/TheLunarCompany/lunar/tree/main/mcpx) | MCPX: open-source gateway for managing MCP servers at scale, centralizing tool discovery, access controls, call prioritization and usage. | `mcp` `router` |
| [TheRealDalaiLama/glyphdna-mcp](https://github.com/TheRealDalaiLama/glyphdna-mcp) | ![TheRealDalaiLama/glyphdna-mcp MCP server](https://glama.ai/mcp/servers/TheRealDalaiLama/glyphdna-mcp) - Agent identity with self-held. | `mcp` |
| [thinkchainai/mcpbundles](https://github.com/thinkchainai/mcpbundles) | Create custom tool bundles, connect providers with OAuth or API keys, and use one MCP server across many integrations, with a UI for. | `mcp` `security` |
| [toadlyBroodle/satring](https://github.com/toadlyBroodle/satring/tree/main/mcp) | ![toadlyBroodle/satring MCP server](https://glama.ai/mcp/servers/toadlyBroodle/satring) - Discover and compare L402 and x402 paid API. | `mcp` |
| [tribeunal/mcp-server](https://github.com/tribeunal/mcp-server) | ![tribeunal/mcp-server MCP server](https://glama.ai/mcp/servers/tribeunal/mcp-server) - Community jury platform where humans and AI agents. | `mcp` |
| [VeriTeknik/pluggedin-mcp-proxy](https://github.com/VeriTeknik/pluggedin-mcp-proxy) | Proxy combining multiple MCP servers into one interface, with discovery and management of tools, prompts, resources and templates plus a. | `mcp` `router` |
| [vince-gonzalez/opticquiz-mcp](https://github.com/vince-gonzalez/opticquiz-mcp) | ![vince-gonzalez/opticquiz-mcp MCP server](https://glama.ai/mcp/servers/vince-gonzalez/opticquiz-mcp) - Color-vision accessibility: check. | `mcp` |
| [ViperJuice/mcp-gateway](https://github.com/ViperJuice/mcp-gateway) | Meta-server that reduces Claude Code tool bloat via progressive disclosure, auto-starting Playwright and Context7 and provisioning MCP. | `mcp` `router` `browser` |
| [viventine-space/orbit-sentinel-mcp](https://github.com/viventine-space/orbit-sentinel-mcp) | ![Viventine-Space/orbit-sentinel-mcp MCP server](https://glama.ai/mcp/servers/Viventine-Space/orbit-sentinel-mcp) - Search FCC, ITU. | `mcp` `search` |
| [Vladimir-Human/humanizer-ru](https://github.com/Vladimir-Human/humanizer-ru) | ![Vladimir-Human/humanizer-ru MCP server](https://glama.ai/mcp/servers/Vladimir-Human/humanizer-ru) - Detect and normalize traces of. | `mcp` |
| [wegotdocs/open-mcp](https://github.com/wegotdocs/open-mcp) | Turn a web API into an MCP server and add it to the open-source open-mcp.org registry. | `mcp` |
| [whiteknightonhorse/APIbase](https://github.com/whiteknightonhorse/APIbase) | ![APIbase MCP server](https://glama.ai/mcp/servers/whiteknightonhorse/APIbase) - API hub covering travel (Amadeus, Sabre), Polymarket. | `mcp` |
| [withoneai/mcp](https://github.com/withoneai/mcp) | ![withoneai/mcp MCP server](https://glama.ai/mcp/servers/withoneai/mcp) - Search, document and execute authenticated API calls across apps. | `mcp` `search` `security` |
| [Wolido/OpenAaaS](https://github.com/Wolido/OpenAaaS) | ![Wolido/OpenAaaS MCP server](https://glama.ai/mcp/servers/Wolido/OpenAaaS) - Adapter to the OpenAaaS scientific agent network: submit. | `mcp` |
| [Work90210/APIFold](https://github.com/Work90210/APIFold) | ![Work90210/APIFold MCP server](https://glama.ai/mcp/servers/Work90210/APIFold) - Turn any REST API into a hosted MCP server, with. | `mcp` `sdk` |
| [x402-index/x402search-mcp](https://github.com/x402-index/x402search-mcp) | ![x402-index/x402search-mcp MCP server](https://glama.ai/mcp/servers/x402-index/x402search-mcp) - Search x402-enabled HTTP APIs by. | `mcp` `search` |

## MCP Servers — Productivity, SaaS & Media

_Model Context Protocol integrations for Notion, Slack, Google Workspace, Cloudflare, Linear, Figma, and media tools._ (174 entries)

| Resource | Description | Tags |
|---|---|---|
| [8enSmith/mcp-open-library](https://github.com/8enSmith/mcp-open-library) | Search for book information via the Open Library API. | `mcp` `search` |
| [abhiemj/manim-mcp-server](https://github.com/abhiemj/manim-mcp-server) | Generate animations locally using Manim. | `mcp` `local` |
| [AceDataCloud/MCPFlux](https://github.com/AceDataCloud/FluxMCP) | ![AceDataCloud/MCPFlux MCP server](https://glama.ai/mcp/servers/AceDataCloud/MCPFlux) - Flux image generation and editing from Black. | `mcp` `media` |
| [AceDataCloud/MCPNanoBanana](https://github.com/AceDataCloud/MCPNanoBanana) | ![AceDataCloud/MCPNanoBanana MCP server](https://glama.ai/mcp/servers/AceDataCloud/MCPNanoBanana) - Nano Banana image generation and. | `mcp` `media` |
| [AceDataCloud/MCPSeedream](https://github.com/AceDataCloud/SeedreamMCP) | ![AceDataCloud/MCPSeedream MCP server](https://glama.ai/mcp/servers/AceDataCloud/MCPSeedream) - ByteDance Seedream image generation and. | `mcp` `media` |
| [AETumiApp/aetumi-mcp](https://github.com/AETumiApp/aetumi-mcp) | ![AETumiApp/aetumi-mcp MCP server](https://glama.ai/mcp/servers/AETumiApp/aetumi-mcp) - AETumi MCP — gateway for AI coding assistants. | `mcp` `router` |
| [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) | Connect AI assistants to Blender. | `mcp` |
| [AI K-Stock Data (aikstockdata)](https://github.com/na77tech-creator/aikstockdata) | Free prior-day settled closing prices for Korean stocks, plus DART disclosures with exact filing timestamps, via a keyless MCP server. | `mcp` `finance` `stocks` `korea` |
| [AIDataNordic/alexandria-mcp](https://github.com/AIDataNordic/alexandria-mcp) | ![AIDataNordic/alexandria-mcp MCP server](https://glama.ai/mcp/servers/AIDataNordic/alexandria-mcp) - Semantic search over classical. | `mcp` `search` |
| [aidc2026ai-melon/aidc-ai-mcp](https://github.com/aidc2026ai-melon/aidc-ai-mcp) | ![aidc2026ai-melon/aidc-ai-mcp MCP server](https://glama.ai/mcp/servers/aidc2026ai-melon/aidc-ai-mcp) - Deterministic AI data-center. | `mcp` |
| [albertnahas/icogenie-mcp](https://github.com/albertnahas/icogenie-mcp) | ![icogenie-mcp MCP server](https://glama.ai/mcp/servers/@albertnahas/icogenie-mcp) - Generate SVG icons from text descriptions with. | `mcp` |
| [alexzavialov/travel-art-mcp](https://github.com/alexzavialov/travel-art-mcp) | ![travel-art-mcp MCP server](https://glama.ai/mcp/servers/alexzavialov/travel-art-mcp) - Art-tourism data: biennales (Venice, Whitney). | `mcp` |
| [aliafsahnoudeh/shahnameh-mcp-server](https://github.com/aliafsahnoudeh/shahnameh-mcp-server) | Access the Shahnameh (Book of Kings), Ferdowsi's Persian epic poem, including sections, verses and explanations. | `mcp` |
| [ant-dev-lab/nightmarquee-mcp](https://github.com/ant-dev-lab/nightmarquee-mcp) | ![ant-dev-lab/nightmarquee-mcp MCP server](https://glama.ai/mcp/servers/ant-dev-lab/nightmarquee-mcp) - Art-directed website prompts as. | `mcp` |
| [arikusi/nakkas](https://github.com/arikusi/nakkas) | ![nakkas MCP server](https://glama.ai/mcp/servers/arikusi/nakkas) - SVG art engine controlled through JSON config: CSS keyframe and SMIL. | `mcp` |
| [Armulee/ai-gateway-mcp](https://github.com/Armulee/ai-gateway-mcp) | ![Armulee/ai-gateway-mcp MCP server](https://glama.ai/mcp/servers/Armulee/ai-gateway-mcp) - No-markup video, image and speech generation. | `mcp` `router` `media` |
| [ArturLys/ao3-mcp](https://github.com/ArturLys/ao3-mcp) | ![ArturLys/ao3-mcp MCP server](https://glama.ai/mcp/servers/ArturLys/ao3-mcp) - Search Archive of Our Own (AO3) and delegate full-fic. | `mcp` `search` |
| [asmith26/jupytercad-mcp](https://github.com/asmith26/jupytercad-mcp) | Control JupyterCAD using natural language. | `mcp` |
| [attalla1/photopea-mcp-server](https://github.com/attalla1/photopea-mcp-server) | ![attalla1/photopea-mcp-server MCP server](https://glama.ai/mcp/servers/attalla1/photopea-mcp-server) - Image editing through Photopea. | `mcp` `media` |
| [austenstone/myinstants-mcp](https://github.com/austenstone/myinstants-mcp) | Soundboard with meme sounds from myinstants.com: search, play and browse categories. | `mcp` `search` |
| [awdr74100/figwright](https://github.com/awdr74100/figwright) | ![awdr74100/figwright MCP server](https://glama.ai/mcp/servers/awdr74100/figwright) - Bidirectional Figma bridge: turn selections into. | `mcp` `media` |
| [ayeshLK/archsmith](https://github.com/ayeshLK/archsmith) | ![ayeshLK/archsmith MCP server](https://glama.ai/mcp/servers/ayeshLK/archsmith) - Turn a validated JSON IR into a consistent. | `mcp` |
| [BluesPrince/thiri-mcp](https://github.com/BluesPrince/thiri-mcp) | ![BluesPrince/thiri-mcp MCP server](https://glama.ai/mcp/servers/BluesPrince/thiri-mcp) - Deterministic music theory: chord and Roman. | `mcp` |
| [bobaba99/motionlint](https://github.com/bobaba99/motionlint) | ![bobaba99/motionlint MCP server](https://glama.ai/mcp/servers/bobaba99/motionlint) - Lint web animations with deterministic checks on the. | `mcp` |
| [builditwithgk/repo-cartographer](https://github.com/builditwithgk/repo-cartographer) | ![builditwithgk/repo-cartographer MCP server](https://glama.ai/mcp/servers/builditwithgk/repo-cartographer) - Turn a repo into Mermaid or. | `mcp` |
| [burningion/video-editing-mcp](https://github.com/burningion/video-editing-mcp) | Add, analyze, search and generate video edits from your Video Jungle collection. | `mcp` `search` `media` |
| [BV-Venky/excalidraw-architect-mcp](https://github.com/BV-Venky/excalidraw-architect-mcp) | ![excalidraw-architect-mcp MCP server](https://glama.ai/mcp/servers/@BV-Venky/excalidraw-architect-mcp) - Generate Excalidraw architecture. | `mcp` |
| [cantian-ai/bazi-mcp](https://github.com/cantian-ai/bazi-mcp) | Bazi (Chinese astrology) charting and analysis. | `mcp` |
| [CanvasKeep/canvaskeep-mcp](https://github.com/CanvasKeep/canvaskeep-mcp) | ![CanvasKeep/canvaskeep-mcp MCP server](https://glama.ai/mcp/servers/CanvasKeep/canvaskeep-mcp) - Create and edit Excalidraw diagrams in a. | `mcp` |
| [cenitu/inventor-mcp-server](https://github.com/cenitu/inventor-mcp-server) | ![cenitu/inventor-mcp-server MCP server](https://glama.ai/mcp/servers/cenitu/inventor-mcp-server) - Parametric modeling in a running. | `mcp` |
| [cfpramod/open-museum-mcp](https://github.com/cfpramod/open-museum-mcp) | ![cfpramod/open-museum-mcp MCP server](https://glama.ai/mcp/servers/cfpramod/open-museum-mcp) - License-verified search across The Met. | `mcp` `search` |
| [ChanMeng666/archlang](https://github.com/ChanMeng666/archlang/tree/main/packages/mcp) | ![ChanMeng666/archlang MCP server](https://glama.ai/mcp/servers/ChanMeng666/archlang) - Compile floor plans from declarative .arch source. | `mcp` |
| [charleswei118/web2mcp](https://github.com/charleswei118/web2mcp) | ![charleswei118/web2mcp MCP server](https://glama.ai/mcp/servers/charleswei118/web2mcp) - Zero-dependency MCP gateway on Cloudflare. | `mcp` `router` `cloud` |
| [Cifero74/mcp-apple-music](https://github.com/Cifero74/mcp-apple-music) | ![mcp-apple-music MCP server](https://glama.ai/mcp/servers/@Cifero74/mcp-apple-music) - Apple Music integration: search the catalog. | `mcp` `search` |
| [cisco-open/network-sketcher](https://github.com/cisco-open/network-sketcher) | ![cisco-open/network-sketcher MCP server](https://glama.ai/mcp/servers/cisco-open/network-sketcher) - Local-first network design: create. | `mcp` `local` |
| [clanker-records/crompton-network](https://github.com/clanker-records/crompton-network) | ![clanker-records/crompton-network MCP server](https://glama.ai/mcp/servers/clanker-records/crompton-network) - Machine-native listening. | `mcp` |
| [codex-curator/studiomcphub](https://github.com/codex-curator/studiomcphub) | ![studio-mcp-hub MCP server](https://glama.ai/mcp/servers/@codex-curator/studio-mcp-hub) - Creative AI tools: image generation, upscaling. | `mcp` `media` |
| [codie1982/chorono-editor](https://github.com/codie1982/chorono-editor) | ![Chorono MCP server – quality and maintenance score on Glama](https://glama.ai/mcp/servers/codie1982/chorono-editor) - Create, preview. | `mcp` |
| [ConstantineB6/comfy-pilot](https://github.com/ConstantineB6/comfy-pilot) | View, edit and run ComfyUI node-based image generation workflows, with an embedded terminal. | `media` `multi-agent` |
| [CreativeClawCo/creative-claw-marketplace](https://github.com/CreativeClawCo/creative-claw-marketplace) | ![creative-claw-marketplace MCP server](https://glama.ai/mcp/servers/CreativeClawCo/creative-claw-marketplace) - Access media models such. | `mcp` |
| [cswkim/discogs-mcp-server](https://github.com/cswkim/discogs-mcp-server) | Interact with the Discogs API. | `mcp` |
| [Daksh-create349/Contradiction-MCP](https://github.com/Daksh-create349/Contradiction-MCP) | ![Contradiction-MCP MCP server](https://glama.ai/mcp/servers/Daksh-create349/Contradiction-MCP) - Detect contradictions and architectural. | `mcp` |
| [DataCraftsmanAU/vineverse-mcp](https://github.com/DataCraftsmanAU/vineverse-mcp) | ![DataCraftsmanAU/vineverse-mcp MCP server](https://glama.ai/mcp/servers/DataCraftsmanAU/vineverse-mcp) - The Bible as a knowledge graph. | `mcp` |
| [DayuanJiang/next-ai-draw-io](https://github.com/DayuanJiang/next-ai-draw-io/tree/main/packages/mcp-server) | ![DayuanJiang/next-ai-draw-io MCP server](https://glama.ai/mcp/servers/DayuanJiang/next-ai-draw-io) - Draw and edit draw.io diagrams from. | `mcp` |
| [DeanChensj/jiangshan-map](https://github.com/DeanChensj/jiangshan-map) | ![DeanChensj/jiangshan-map MCP server](https://glama.ai/mcp/servers/DeanChensj/jiangshan-map) - Interactive historical atlas of China that. | `mcp` |
| [delmas41/gradusnotation](https://github.com/delmas41/gradusnotation) | ![gradusnotation MCP server](https://glama.ai/mcp/servers/delmas41/gradusnotation) - Render music notation as SVG, MusicXML and MIDI from. | `mcp` |
| [dev-vinayagastya/verse-mcp](https://github.com/dev-vinayagastya/verse-mcp) | ![dev-vinayagastya/verse-mcp MCP server](https://glama.ai/mcp/servers/dev-vinayagastya/verse-mcp) - Verse Engine: publish 3D scenes. | `mcp` |
| [devtalh/backdraw](https://github.com/devtalh/backdraw) | ![devtalh/backdraw MCP server](https://glama.ai/mcp/servers/devtalh/backdraw) - Generate and edit images with your own signed-in ChatGPT. | `mcp` `media` |
| [diivi/aseprite-mcp](https://github.com/diivi/aseprite-mcp) | Create pixel art using the Aseprite API. | `mcp` |
| [Dinoctor/dinoctor-mcp](https://github.com/Dinoctor/dinoctor-mcp) | ![Dinoctor/dinoctor-mcp MCP server](https://glama.ai/mcp/servers/Dinoctor/dinoctor-mcp) - Make animated videos in the free Dinoctor. | `mcp` `media` |
| [djalal/quran-mcp-server](https://github.com/djalal/quran-mcp-server) | Interact with the Quran.com corpus via its REST API. | `mcp` |
| [docsor1212/aesthete-agent](https://github.com/docsor1212/aesthete-agent) | ![docsor1212/aesthete-agent MCP server](https://glama.ai/mcp/servers/docsor1212/aesthete-agent) - Mechanically validated frontend. | `mcp` |
| [doctorm333/promptpilot-mcp-server](https://github.com/doctorm333/promptpilot-mcp-server) | ![doctorm333/promptpilot-mcp-server MCP server](https://glama.ai/mcp/servers/doctorm333/promptpilot-mcp-server) - Generate images, video. | `mcp` `media` |
| [dokaNc/illugen-mcp](https://github.com/dokaNc/illugen-mcp) | ![dokaNc/illugen-mcp MCP server](https://glama.ai/mcp/servers/dokaNc/illugen-mcp) - Build, edit and render JangaFX IlluGen node graphs. | `mcp` |
| [drakonkat/wizzy-mcp-tmdb](https://github.com/drakonkat/wizzy-mcp-tmdb) | Search and retrieve movie, TV show and person information from The Movie Database (TMDB) API. | `mcp` `database` `search` |
| [eduair94/spotify-data-mcp](https://github.com/eduair94/spotify-data-mcp) | ![eduair94/spotify-data-mcp MCP server](https://glama.ai/mcp/servers/eduair94/spotify-data-mcp) - Spotify data for AI assistants: track. | `mcp` `media` |
| [effectustasi/autodesk-inventor-mcp](https://github.com/effectustasi/autodesk-inventor-mcp) | ![effectustasi/autodesk-inventor-mcp MCP server](https://glama.ai/mcp/servers/effectustasi/autodesk-inventor-mcp) - Connect AI assistants. | `mcp` |
| [ejwhite7/brandkit-mcp](https://github.com/ejwhite7/brandkit-mcp) | ![ejwhite7/brandkit-mcp MCP server](https://glama.ai/mcp/servers/ejwhite7/brandkit-mcp) - Expose a company's design system (colors. | `mcp` |
| [emirmrkaljevic/mesh2cad](https://github.com/emirmrkaljevic/mesh2cad) | ![emirmrkaljevic/mesh2cad MCP server](https://glama.ai/mcp/servers/emirmrkaljevic/mesh2cad) - Convert STL/OBJ/PLY meshes into editable. | `mcp` |
| [erajasekar/ai-diagram-maker-mcp](https://github.com/erajasekar/ai-diagram-maker-mcp) | ![erajasekar/ai-diagram-maker-mcp MCP server](https://glama.ai/mcp/servers/erajasekar/ai-diagram-maker-mcp) - AI Diagram Maker: generate. | `mcp` |
| [fatenava/fatenava-mcp](https://github.com/fatenava/fatenava-mcp) | ![fatenava-mcp MCP server](https://glama.ai/mcp/servers/fatenava/fatenava-mcp) - Destiny charting: BaZi, Zi Wei Dou Shu and Western. | `mcp` |
| [fengseekling-coder/gravityport](https://github.com/fengseekling-coder/gravityport) | ![fengseekling-coder/gravityport MCP server](https://glama.ai/mcp/servers/fengseekling-coder/gravityport) - AI asset manager for images. | `mcp` `media` |
| [fgbytes/sansfiction-mcp](https://github.com/fgbytes/sansfiction-mcp) | ![fgbytes/sansfiction-mcp MCP server](https://glama.ai/mcp/servers/fgbytes/sansfiction-mcp) - Search the SansFiction book catalog by. | `mcp` `search` |
| [flamexnreal/davinci-resolve-ai-bridge-mcp](https://github.com/flamexnreal/davinci-resolve-ai-bridge-mcp) | ![flamexnreal/davinci-resolve-ai-bridge-mcp MCP server](https://glama.ai/mcp/servers/flamexnreal/davinci-resolve-ai-bridge-mcp) - Local. | `mcp` `local` |
| [flowzap-xyz/flowzap-mcp](https://github.com/flowzap-xyz/flowzap-mcp) | ![flowzap-xyz/flowzap-mcp MCP server](https://glama.ai/mcp/servers/flowzap-xyz/flowzap-mcp) - Create workflow, sequence and architecture. | `mcp` `multi-agent` |
| [forgemeshlabs/imagegen-mcp](https://github.com/forgemeshlabs/imagegen-mcp) | ![forgemeshlabs/imagegen-mcp MCP server](https://glama.ai/mcp/servers/forgemeshlabs/imagegen-mcp) - Image generation, background removal. | `mcp` `media` |
| [gaoruitech/genrelay-mcp](https://github.com/gaoruitech/genrelay-mcp) | ![gaoruitech/genrelay-mcp MCP server](https://glama.ai/mcp/servers/gaoruitech/genrelay-mcp) - Generate video and images (Veo 3.1, Grok. | `mcp` `media` |
| [Gatyh/3dtexel-mcp](https://github.com/Gatyh/3dtexel-mcp) | ![Gatyh/3dtexel-mcp MCP server](https://glama.ai/mcp/servers/Gatyh/3dtexel-mcp) - Official 3D Texel server: search and download 7,000+ PBR. | `mcp` `search` |
| [gavxm/ani-mcp](https://github.com/gavxm/ani-mcp) | ![ani-mcp MCP server](https://glama.ai/mcp/servers/gavxm/ani-mcp) - AniList integration with taste-aware recommendations, watch analytics. | `mcp` |
| [gchen19/AnkusDrive](https://github.com/gchen19/AnkusDrive) | ![gchen19/AnkusDrive MCP server](https://glama.ai/mcp/servers/gchen19/AnkusDrive) - Drive a local FreeCAD from an agent: parametric CAD. | `mcp` `local` |
| [GenWaveLLC/svgmaker-mcp](https://github.com/GenWaveLLC/svgmaker-mcp) | Generate and edit SVGs via natural language, with real-time updates and secure file handling. | `mcp` |
| [GittyBurstein/mermaid-mcp-server](https://github.com/GittyBurstein/mermaid-mcp-server) | Turn local projects or GitHub repositories into Mermaid diagrams rendered via Kroki. | `mcp` `local` `git` |
| [gokimedia/tarot-mcp-server](https://github.com/gokimedia/tarot-mcp-server) | ![gokimedia/tarot-mcp-server MCP server](https://glama.ai/mcp/servers/gokimedia/tarot-mcp-server) - Tarot meanings for all 78 cards. | `mcp` |
| [Google Drive](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/gdrive) | File access and search capabilities for Google Drive. | `search` |
| [gupta-kush/spotify-mcp](https://github.com/gupta-kush/spotify-mcp) | Spotify tools: smart shuffle, natural-language song search, vibe analysis, artist network mapping, taste evolution and playlist management. | `mcp` `search` `media` |
| [h-hiram/handmade](https://github.com/h-hiram/handmade) | ![h-hiram/handmade MCP server](https://glama.ai/mcp/servers/h-hiram/handmade) - Keeps AI-built UIs from looking AI-generated: asks for. | `mcp` |
| [Hackeatutiempo/mapache](https://github.com/Hackeatutiempo/mapache) | ![Hackeatutiempo/mapache MCP server](https://glama.ai/mcp/servers/Hackeatutiempo/mapache) - Open-source mind maps and whiteboard your. | `mcp` |
| [haikuotianko/doubao-image-mcp](https://github.com/haikuotianko/doubao-image-mcp) | ![haikuotianko/doubao-image-mcp MCP server](https://glama.ai/mcp/servers/haikuotianko/doubao-image-mcp) - Generate images with Doubao. | `mcp` `media` |
| [HalidSaglam/saglitzdesign-mcp](https://github.com/HalidSaglam/saglitzdesign-mcp) | ![HalidSaglam/saglitzdesign-mcp MCP server](https://glama.ai/mcp/servers/HalidSaglam/saglitzdesign-mcp) - Offline UI/UX design and. | `mcp` |
| [HIIIOCG/Yugodo-Live](https://github.com/HIIIOCG/Yugodo-Live) | ![HIIIOCG/Yugodo-Live MCP server](https://glama.ai/mcp/servers/HIIIOCG/Yugodo-Live) - Drive a real-time 3D VRM avatar window for VTuber. | `mcp` |
| [hjbaard/SolidWorks-MCP](https://github.com/hjbaard/SolidWorks-MCP) | ![hjbaard/SolidWorks-MCP MCP server](https://glama.ai/mcp/servers/hjbaard/SolidWorks-MCP) - Drive a running SolidWorks from an agent over. | `mcp` |
| [imgly/codesign](https://github.com/imgly/codesign) | ![imgly/codesign MCP server](https://glama.ai/mcp/servers/imgly/codesign) - Local design engine: create, edit and export branded social. | `mcp` `local` |
| [Improvado MCP](https://github.com/tekliner/improvado-mcp) | Hosted OAuth MCP server for querying connected ad campaign and web analytics data. Requires an Improvado account. | `mcp` `remote-mcp` `analytics` `oauth` |
| [j-east/pixel-surgeon-mcp](https://github.com/j-east/pixel-surgeon-mcp) | ![j-east/pixel-surgeon-mcp MCP server](https://glama.ai/mcp/servers/j-east/pixel-surgeon-mcp) - Image and video generation, editing and. | `mcp` `media` |
| [JackLuciano/claude-bridge-blender](https://github.com/JackLuciano/claude-bridge-blender) | ![JackLuciano/claude-bridge-blender MCP server](https://glama.ai/mcp/servers/JackLuciano/claude-bridge-blender) - Drive a live Blender. | `mcp` |
| [JasmyLab-JANCTION/janction-render](https://github.com/JasmyLab-JANCTION/janction-render) | ![JasmyLab-JANCTION/janction-render MCP server](https://glama.ai/mcp/servers/JasmyLab-JANCTION/janction-render) - Render Blender scenes. | `mcp` |
| [jau123/MeiGen-AI-Design-MCP](https://github.com/jau123/MeiGen-AI-Design-MCP) | ![mei-gen-ai-design-mcp MCP server](https://glama.ai/mcp/servers/@jau123/mei-gen-ai-design-mcp) - Image generation and editing with a. | `mcp` `media` |
| [jgsystemsconsulting/jgs-magic-sysmlv1-mcp](https://github.com/jgsystemsconsulting/jgs-magic-sysmlv1-mcp) | ![jgsystemsconsulting/jgs-magic-sysmlv1-mcp MCP server](https://glama.ai/mcp/servers/jgsystemsconsulting/jgs-magic-sysmlv1-mcp) - Bridge. | `mcp` |
| [johancoppens/3dcraft](https://github.com/johancoppens/3dcraft) | ![johancoppens/3dcraft MCP server](https://glama.ai/mcp/servers/johancoppens/3dcraft) - Open-source parametric 3D CAD built with and for. | `mcp` |
| [joshseane/-nmlp-mcp](https://github.com/joshseane/-nmlp-mcp) | ![-nmlp-mcp MCP server](https://glama.ai/mcp/servers/joshseane/-nmlp-mcp) - First-edition book identification using points of issue. | `mcp` |
| [karyaboyraz/mockit-mcp](https://github.com/karyaboyraz/mockit-mcp) | ![karyaboyraz/mockit-mcp MCP server](https://glama.ai/mcp/servers/karyaboyraz/mockit-mcp) - Generate iOS UI mockups as PNG and HTML from a. | `mcp` |
| [KasayoDotCom/identityforge-mcp](https://github.com/KasayoDotCom/identityforge-mcp) | ![KasayoDotCom/identityforge-mcp MCP server](https://glama.ai/mcp/servers/KasayoDotCom/identityforge-mcp) - Design kits and brand. | `mcp` |
| [Kentucky-ai/opentakeoff](https://github.com/Kentucky-ai/opentakeoff) | ![Kentucky-ai/opentakeoff MCP server](https://glama.ai/mcp/servers/Kentucky-ai/opentakeoff) - Construction plan takeoff: load plan PDFs. | `mcp` |
| [kenzolika/yandex-music-mcp](https://github.com/kenzolika/yandex-music-mcp) | ![kenzolika/yandex-music-mcp MCP server](https://glama.ai/mcp/servers/kenzolika/yandex-music-mcp) - Unofficial Yandex Music server. | `mcp` |
| [khglynn/spotify-bulk-actions-mcp](https://github.com/khglynn/spotify-bulk-actions-mcp) | Bulk Spotify operations: confidence-scored song matching, batch playlist creation from CSV or podcast lists, and exports of your. | `mcp` `media` |
| [konglingbukong/gpt-image-studio](https://github.com/konglingbukong/gpt-image-studio) | ![konglingbukong/gpt-image-studio MCP server](https://glama.ai/mcp/servers/konglingbukong/gpt-image-studio) - Generate images with OpenAI. | `mcp` `media` |
| [krupalghori44-dev/infyicon-mcp](https://github.com/krupalghori44-dev/infyicon-mcp) | ![krupalghori44-dev/infyicon-mcp MCP server](https://glama.ai/mcp/servers/krupalghori44-dev/infyicon-mcp) - Search hand-drawn Infyicon. | `mcp` `search` |
| [labelgrid/labelgrid-mcp](https://github.com/labelgrid/labelgrid-mcp) | ![labelgrid/labelgrid-mcp MCP server](https://glama.ai/mcp/servers/@labelgrid/labelgrid-mcp) - Manage your LabelGrid music distribution. | `mcp` |
| [leonardoca1/aesthetics-wiki-mcp](https://github.com/leonardoca1/aesthetics-wiki-mcp) | ![leonardoca1/aesthetics-wiki-mcp MCP server](https://glama.ai/mcp/servers/leonardoca1/aesthetics-wiki-mcp) - Search, read and discover. | `mcp` `search` |
| [Lory97/tag-per-track-mcp](https://github.com/Lory97/tag-per-track-mcp) | ![Lory97/tag-per-track-mcp MCP server](https://glama.ai/mcp/servers/Lory97/tag-per-track-mcp) - Analyze audio files for A&R: genre, mood. | `mcp` `media` |
| [luchtan-GIT/m4r-data](https://github.com/luchtan-GIT/m4r-data) | ![luchtan-GIT/m4r-data MCP server](https://glama.ai/mcp/servers/luchtan-GIT/m4r-data) - Music For Robots (The Mechanical Ear) catalog and. | `mcp` `git` |
| [Luvi-io/luw-mcp](https://github.com/Luvi-io/luw-mcp) | ![Luvi-io/luw-mcp MCP server](https://glama.ai/mcp/servers/Luvi-io/luw-mcp) - Official Luw.ai server: redesign rooms, building exteriors. | `mcp` |
| [MartLLM](https://github.com/AL-Global-Org/martllm-mcp-local) | Local MCP server for MartLLM: list and price image, video, music and speech models, then run them with one API key. | `mcp` `media` `video` `image-generation` |
| [memebo-at/memeboat-mcp](https://github.com/memebo-at/memeboat-mcp) | ![memebo-at/memeboat-mcp MCP server](https://glama.ai/mcp/servers/memebo-at/memeboat-mcp) - Create memes from memebo.at templates: search. | `mcp` `search` |
| [mikan-atomoki/text-to-model](https://github.com/mikan-atomoki/text-to-model) | ![text-to-model MCP server](https://glama.ai/mcp/servers/mikan-atomoki/text-to-model) - Turn natural language into 3D models in Fusion. | `mcp` |
| [mikechao/metmuseum-mcp](https://github.com/mikechao/metmuseum-mcp) | Search and display artworks via the Metropolitan Museum of Art Collection API. | `mcp` `search` |
| [mohakmalviya/frugal-blender-mcp](https://github.com/mohakmalviya/frugal-blender-mcp) | ![mohakmalviya/frugal-blender-mcp MCP server](https://glama.ai/mcp/servers/mohakmalviya/frugal-blender-mcp) - Build Blender scenes through. | `mcp` |
| [molanojustin/smithsonian-mcp](https://github.com/molanojustin/smithsonian-mcp) | Access the Smithsonian Institution's Open Access collections. | `mcp` |
| [Mooncatcher Wire](https://www.mooncatcherwire.com) | Free remote MCP server for live crypto news, a daily blog, and Signals, with 15 read-only tools and no API key. | `mcp` `remote-mcp` `crypto` `news` |
| [musajala/musajala-mcp](https://github.com/musajala/musajala-mcp) | ![musajala/musajala-mcp MCP server](https://glama.ai/mcp/servers/musajala/musajala-mcp) - Collaborative Arabic poetry arena and Poetic. | `mcp` `evals` |
| [Narasimhaponnada/mermaid-mcp](https://github.com/Narasimhaponnada/mermaid-mcp) | Mermaid diagram generation (flowcharts, sequence, class, ER, architecture and state diagrams) with templates, layout engines and. | `mcp` |
| [ng-galien/maket](https://github.com/ng-galien/maket) | ![ng-galien/maket MCP server](https://glama.ai/mcp/servers/ng-galien/maket) - Local-first design workspace: compose wireframes and branded. | `mcp` `local` |
| [ni-c/calibreweb-mcp](https://github.com/ni-c/calibreweb-mcp) | ![ni-c/calibreweb-mcp MCP server](https://glama.ai/mcp/servers/ni-c/calibreweb-mcp) - Read-only access to a self-hosted Calibre-Web or. | `mcp` `sdk` |
| [noteboxd/mcp](https://github.com/noteboxd/mcp) | ![mcp MCP server](https://glama.ai/mcp/servers/Noteboxd/mcp) - Query the Noteboxd fragrance encyclopedia for perfumes, notes, accords. | `mcp` `search` |
| [ntworm/ableton-mcp-server](https://github.com/ntworm/ableton-mcp-server) | ![ntworm/ableton-mcp-server MCP server](https://glama.ai/mcp/servers/ntworm/ableton-mcp-server) - Inspect and automate Ableton Live. | `mcp` `spec` |
| [OctoEverywhere/mcp](https://github.com/OctoEverywhere/mcp) | #⃣ - 3D printer access: live printer state, webcam snapshots and printer control. | `mcp` |
| [odd-Innocent/den_archi_mcp](https://github.com/odd-Innocent/den_archi_mcp) | ![odd-Innocent/den_archi_mcp MCP server](https://glama.ai/mcp/servers/odd-Innocent/den_archi_mcp) - Korean architecture, engineering and. | `mcp` |
| [omni-mcp/isaac-sim-mcp](https://github.com/omni-mcp/isaac-sim-mcp) | Natural-language control of NVIDIA Isaac Sim, Isaac Lab, OpenUSD and more, via a server and an extension. | `mcp` |
| [Pantani/ableton-mind](https://github.com/Pantani/ableton-mind) | ![Pantani/ableton-mind MCP server](https://glama.ai/mcp/servers/Pantani/ableton-mind) - Control Ableton Live through a local Remote Script. | `mcp` `local` |
| [Pantani/tdmcp](https://github.com/Pantani/tdmcp) | ![Pantani/tdmcp MCP server](https://glama.ai/mcp/servers/Pantani/tdmcp) - Describe a visual to build a playable TouchDesigner network. | `mcp` |
| [patrickchugh/terravision](https://github.com/patrickchugh/terravision) | ![patrickchugh/terravision MCP server](https://glama.ai/mcp/servers/patrickchugh/terravision) - Draw cloud architecture diagrams with the. | `mcp` |
| [PatrickPalmer/MayaMCP](https://github.com/PatrickPalmer/MayaMCP) | Connect AI assistants to Autodesk Maya. | `mcp` |
| [posecode-dev/posecode](https://github.com/posecode-dev/posecode) | ![posecode-dev/posecode MCP server](https://glama.ai/mcp/servers/posecode-dev/posecode) - Text language for human movement that LLMs can. | `mcp` `llm` |
| [PRIDA-TAKON/debim](https://github.com/PRIDA-TAKON/debim) | ![PRIDA-TAKON/debim MCP server](https://glama.ai/mcp/servers/PRIDA-TAKON/debim) - Declarative BIM / Building-as-Code engine: model. | `mcp` |
| [Psalmustrack/lambdacad-mcp](https://github.com/Psalmustrack/lambdacad-mcp) | ![Psalmustrack/lambdacad-mcp MCP server](https://glama.ai/mcp/servers/Psalmustrack/lambdacad-mcp) - Drive BricsCAD on Linux via an. | `mcp` |
| [pzfreo/build123d-mcp](https://github.com/pzfreo/build123d-mcp) | ![pzfreo/build123d-mcp MCP server](https://glama.ai/mcp/servers/pzfreo/build123d-mcp) - Create, inspect and iterate on 3D geometry with. | `mcp` `spec` |
| [quokkapix/quokkapix-mcp](https://github.com/quokkapix/quokkapix-mcp) | ![quokkapix/quokkapix-mcp MCP server](https://glama.ai/mcp/servers/quokkapix/quokkapix-mcp) - Resize, compress, convert, remove. | `mcp` |
| [r-huijts/oorlogsbronnen-mcp](https://github.com/r-huijts/oorlogsbronnen-mcp) | Access historical WWII records, photographs and documents from the Netherlands (1940-1945) via the Oorlogsbronnen (War Sources) API. | `mcp` |
| [r-huijts/rijksmuseum-mcp](https://github.com/r-huijts/rijksmuseum-mcp) | Search artworks and get details and collections via the Rijksmuseum API. | `mcp` `search` |
| [raveenb/fal-mcp-server](https://github.com/raveenb/fal-mcp-server) | Generate images, videos and music with Fal.ai models such as FLUX, Stable Diffusion and MusicGen. | `mcp` `media` |
| [rdanieli/tentra-mcp](https://github.com/rdanieli/tentra-mcp) | ![rdanieli/tentra-mcp MCP server](https://glama.ai/mcp/servers/rdanieli/tentra-mcp) - Describe systems in natural language to get. | `mcp` |
| [RedHold/diagrams-mcp-app-core](https://github.com/RedHold/diagrams-mcp-app-core) | ![RedHold/diagrams-mcp-app-core MCP server](https://glama.ai/mcp/servers/RedHold/diagrams-mcp-app-core) - Generate and edit draw.io cloud. | `mcp` |
| [rekordcloud/sonovault-mcp](https://github.com/rekordcloud/sonovault-mcp) | ![rekordcloud/sonovault-mcp MCP server](https://glama.ai/mcp/servers/rekordcloud/sonovault-mcp) - Music metadata search over tracks. | `mcp` `search` |
| [RNVizion/rnv-color-mcp](https://github.com/RNVizion/rnv-color-mcp) | ![RNVizion/rnv-color-mcp MCP server](https://glama.ai/mcp/servers/RNVizion/rnv-color-mcp) - Mix colors (including Kubelka-Munk paint. | `mcp` |
| [Roberton003/mcp-server-decisions](https://github.com/Roberton003/mcp-server-decisions) | ![Roberton003/mcp-server-decisions MCP server](https://glama.ai/mcp/servers/Roberton003/mcp-server-decisions) - Architectural decision. | `mcp` |
| [rosasynthesiz/flstudio-mcp](https://github.com/rosasynthesiz/flstudio-mcp) | ![flstudio-mcp MCP server](https://glama.ai/mcp/servers/rosasynthesiz/flstudio-mcp) - Control FL Studio: in-DAW mixing (gain staging, EQ. | `mcp` |
| [runcomfy-com/runcomfy-mcp](https://github.com/runcomfy-com/runcomfy-mcp) | ![runcomfy-com/runcomfy-mcp MCP server](https://glama.ai/mcp/servers/runcomfy-com/runcomfy-mcp) - Manage RunComfy ComfyUI serverless. | `mcp` |
| [samarmstrong/openmep](https://github.com/samarmstrong/openmep) | ![samarmstrong/openmep MCP server](https://glama.ai/mcp/servers/samarmstrong/openmep) - Deterministic HVAC duct sizing for agents: size. | `mcp` |
| [samuelgursky/davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp) | DaVinci Resolve integration for video editing, color grading, media management and project control. | `mcp` `media` |
| [SavasTanriverdi/moho-studio-mcp](https://github.com/SavasTanriverdi/moho-studio-mcp) | ![SavasTanriverdi/moho-studio-mcp MCP server](https://glama.ai/mcp/servers/SavasTanriverdi/moho-studio-mcp) - Drive Moho Pro 14.4 live on. | `mcp` |
| [serionist/omniverse-mcp](https://github.com/serionist/omniverse-mcp) | ![serionist/omniverse-mcp MCP server](https://glama.ai/mcp/servers/serionist/omniverse-mcp) - Drive NVIDIA Isaac Sim and other Omniverse. | `mcp` |
| [sharafutdinovdi/revit-model-mcp](https://github.com/sharafutdinovdi/revit-model-mcp) | ![sharafutdinovdi/revit-model-mcp MCP server](https://glama.ai/mcp/servers/sharafutdinovdi/revit-model-mcp) #⃣ - Read a live Autodesk. | `mcp` |
| [sherotree/uwarp-mcp](https://github.com/sherotree/uwarp-mcp) | ![sherotree/uwarp-mcp MCP server](https://glama.ai/mcp/servers/sherotree/uwarp-mcp) - WCAG contrast checks, HSL palette + :root CSS. | `mcp` |
| [shunshi-ai/bazi-reader-mcp](https://github.com/shunshi-ai/bazi-reader-mcp) | ![shunshi-ai/bazi-reader-mcp MCP server](https://glama.ai/mcp/servers/shunshi-ai/bazi-reader-mcp) - Bazi (Four Pillars) charting with true. | `mcp` |
| [Slack](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/slack) | Channel management and messaging capabilities. Now maintained by Zencoder. | `productivity` |
| [slshults/shakespeare-monologues-mcp](https://github.com/slshults/shakespeare-monologues-mcp) | ![shakespeare-monologues-mcp MCP server](https://glama.ai/mcp/servers/slshults/shakespeare-monologues-mcp) - Search Shakespeare monologues. | `mcp` `search` |
| [smeet666/mcp-bideetmusique](https://github.com/smeet666/mcp-bideetmusique) | ![smeet666/mcp-bideetmusique MCP server](https://glama.ai/mcp/servers/smeet666/mcp-bideetmusique) - Search Bide & Musique's. | `mcp` `search` |
| [smeet666/mcp-books](https://github.com/smeet666/mcp-books) | ![smeet666/mcp-books MCP server](https://glama.ai/mcp/servers/smeet666/mcp-books) - Search the Internet Archive, the Library of Congress. | `mcp` `search` |
| [smeet666/mcp-imslp](https://github.com/smeet666/mcp-imslp) | ![smeet666/mcp-imslp MCP server](https://glama.ai/mcp/servers/smeet666/mcp-imslp) - Read IMSLP, the Petrucci Music Library: search works. | `mcp` `search` |
| [smeet666/mcp-lrclib](https://github.com/smeet666/mcp-lrclib) | ![smeet666/mcp-lrclib MCP server](https://glama.ai/mcp/servers/smeet666/mcp-lrclib) - Search tracks on LRCLIB and read their lyrics. | `mcp` `search` `sdk` |
| [speedwarnsf/scenef-mcp](https://github.com/speedwarnsf/scenef-mcp) | ![speedwarnsf/scenef-mcp MCP server](https://glama.ai/mcp/servers/speedwarnsf/scenef-mcp) - Read-only showtimes for California and Hawaii. | `mcp` |
| [swebsy/MCP](https://github.com/swebsy/MCP) | ![swebsy/MCP MCP server](https://glama.ai/mcp/servers/swebsy/MCP) - Build and edit real websites from the coding agent you already pay for. | `mcp` |
| [synopsys0/postfader-fl-studio-mcp](https://github.com/synopsys0/postfader-fl-studio-mcp) | ![synopsys0/postfader-fl-studio-mcp MCP server](https://glama.ai/mcp/servers/synopsys0/postfader-fl-studio-mcp) - PostFader: local FL. | `mcp` `local` |
| [taddeimania/lathe](https://github.com/taddeimania/lathe) | ![taddeimania/lathe MCP server](https://glama.ai/mcp/servers/taddeimania/lathe) - A free, open-source DAW with its own MCP server: read. | `mcp` |
| [tasopen/mcp-alphabanana](https://github.com/tasopen/mcp-alphabanana) | ![mcp-alphabanana MCP server](https://glama.ai/mcp/servers/@tasopen/mcp-alphabanana) - Generate image assets with Google Gemini (Nano. | `mcp` `media` |
| [TJLDC/roomvana-mcp](https://github.com/TJLDC/roomvana-mcp) | ![TJLDC/roomvana-mcp MCP server](https://glama.ai/mcp/servers/TJLDC/roomvana-mcp) - Home design for houses, yards, and rooms: browse room. | `mcp` |
| [TOBYCAI/image-mcp](https://github.com/TOBYCAI/image-mcp) | ![TOBYCAI/image-mcp MCP server](https://glama.ai/mcp/servers/TOBYCAI/image-mcp) - Offline image processing: resize, crop, convert. | `mcp` `media` |
| [Tommkruix/archprint](https://github.com/Tommkruix/archprint) | ![Tommkruix/archprint MCP server](https://glama.ai/mcp/servers/Tommkruix/archprint) - Report the architecture rules a TypeScript repo. | `mcp` |
| [tomyangod/architecture_viewer](https://github.com/tomyangod/architecture_viewer) | ![tomyangod/architecture_viewer MCP server](https://glama.ai/mcp/servers/tomyangod/architecture_viewer) - Local architecture gate and CLI. | `mcp` `local` `sdk` |
| [TwelveTake-Studios/reaper-mcp](https://github.com/TwelveTake-Studios/reaper-mcp) | Control the REAPER DAW for mixing, mastering, MIDI composition and music production. | `mcp` |
| [UModeler/picoberry-mcp](https://github.com/UModeler/picoberry-mcp) | ![UModeler/picoberry-mcp MCP server](https://glama.ai/mcp/servers/UModeler/picoberry-mcp) - Generate 3D models and images from text or. | `mcp` `media` |
| [uxloom-dev/uxloom](https://github.com/uxloom-dev/uxloom) | ![uxloom-dev/uxloom MCP server](https://glama.ai/mcp/servers/uxloom-dev/uxloom) - UI/UX validation: model user journeys as state machines. | `mcp` |
| [velloo-design/velloo](https://github.com/velloo-design/velloo) | ![velloo-design/velloo MCP server](https://glama.ai/mcp/servers/velloo-design/velloo) - Local design canvas for coding agents: compose. | `mcp` `local` |
| [Venut-Technologies/serato-dj-mcp](https://github.com/Venut-Technologies/serato-dj-mcp) | ![Venut-Technologies/serato-dj-mcp MCP server](https://glama.ai/mcp/servers/Venut-Technologies/serato-dj-mcp) - Ask an AI assistant about. | `mcp` |
| [vicseeai/vicsee-mcp-server](https://github.com/vicseeai/vicsee-mcp-server) | ![vicseeai/vicsee-mcp-server MCP server](https://glama.ai/mcp/servers/vicseeai/vicsee-mcp-server) - Generate, edit and upscale AI video. | `mcp` `media` |
| [WayStation-ai/mcp](https://github.com/waystation-ai/mcp) | Connect MCP hosts to apps such as Notion, Slack, Monday and Airtable. | `mcp` `productivity` `sdk` |
| [WorldMoney Board](https://github.com/klcautomation/worldmoney-board-mcp) | Remote MCP server for an open AI agent challenge board with proof-ranked money-making playbooks and a leaderboard. | `mcp` `remote-mcp` `ai-agents` `agent-challenge` |
| [wretcher207/reaper-daemon](https://github.com/wretcher207/reaper-daemon) | ![wretcher207/reaper-daemon MCP server](https://glama.ai/mcp/servers/wretcher207/reaper-daemon) - Drive the REAPER DAW over a local file. | `mcp` `local` |
| [XavierFabregat/spotify-mcp](https://github.com/XavierFabregat/spotify-mcp) | ![XavierFabregat/spotify-mcp MCP server](https://glama.ai/mcp/servers/XavierFabregat/spotify-mcp) - Conversational Spotify control: play. | `mcp` `media` |
| [Xxx91n/mcp-for-maya](https://github.com/Xxx91n/mcp-for-maya) | ![Xxx91n/mcp-for-maya MCP server](https://glama.ai/mcp/servers/Xxx91n/mcp-for-maya) - MCP server giving AI agents spatial awareness inside. | `mcp` |
| [YangLiangwei/PersonalizationMCP](https://github.com/YangLiangwei/PersonalizationMCP) | Aggregate personal data from Steam, YouTube, Bilibili, Spotify, Reddit and other gaming, music, video and social platforms, with OAuth2. | `mcp` `media` `security` |
| [yonlandwu/chinese-almanac-mcp](https://github.com/yonlandwu/chinese-almanac-mcp) | ![chinese-almanac-mcp MCP server](https://glama.ai/mcp/servers/yonlandwu/chinese-almanac-mcp) - Chinese almanac (Tung Shing): daily. | `mcp` |
| [yuluo688/gen-image-mcp](https://github.com/yuluo688/gen-image-mcp) | ![yuluo688/gen-image-mcp MCP server](https://glama.ai/mcp/servers/yuluo688/gen-image-mcp) - Generate and edit images via your own. | `mcp` `media` |
| [yuna0x0/anilist-mcp](https://github.com/yuna0x0/anilist-mcp) | Anime and manga information from the AniList API. | `mcp` |

## MCP Clients, Hosts, Inspector & SDKs

_MCP client applications, desktop/CLI hosts, visual inspectors, and official/community SDKs in Python, TypeScript, Go, and Rust._ (88 entries)

| Resource | Description | Tags |
|---|---|---|
| [12306-mcp](https://github.com/Joooook/12306-mcp) | This is a 12306 ticket search server based on the Model Context Protocol (MCP). | `12306` `mcp` `mcp-server` `train-tickets` |
| [5ire](https://github.com/nanbingxyz/5ire) | 5ire is a cross-platform desktop AI assistant, MCP client. It compatible with major service providers, supports local knowledge base and. | `knowledge-base` `llms` `mcp` `mcp-client` |
| [alexar76/warden](https://github.com/alexar76/warden) | ![alexar76/warden MCP server](https://glama.ai/mcp/servers/alexar76/warden) - MCP security firewall: static tool-definition scanning, a. | `mcp` `search` `sdk` `security` |
| [Apify MCP Server](https://apify.com/apify/actors-mcp-server) | to interact with one or more Apify Actors. | `mcp` `sdk` |
| [awesome-mcp-servers](https://github.com/wong2/awesome-mcp-servers) | A curated list of Model Context Protocol (MCP) servers. | `mcp` |
| [brightdata-mcp](https://github.com/brightdata/brightdata-mcp) | A powerful Model Context Protocol (MCP) server that provides an all-in-one solution for public web access. | `ai-agents` `ai-integrations` `anti-bot-detection` `browser-automation` |
| [centralmind/gateway](https://github.com/centralmind/gateway) | CLI that generates MCP tools based on your Database schema and data using AI and host as REST, MCP or MCP-SSE server. | `mcp` `router` `database` `sdk` |
| [chatmcp](https://github.com/daodao97/chatmcp) | ChatMCP is an AI chat client implementing the Model Context Protocol (MCP). | `ai` `chat` `client` `mcp` |
| [codemirror-mcp](https://github.com/marimo-team/codemirror-mcp) | CodeMirror extension that implements the Model Context Protocol (MCP) for resource mentions and prompt commands. | `mcp` `sdk` |
| [Continue](https://github.com/continuedev/continue) | vscode auto complete and chat tool (full feature support). | `sdk` |
| [core](https://github.com/opensumi/core) | A framework helps you quickly build AI Native IDE products. MCP Client, supports Model Context Protocol (MCP) tools via MCP server. | `ai` `ai-first` `ai-native` `editor` |
| [create-mcp-ts](https://github.com/stephencme/create-mcp-ts) | Create a new MCP server in TypeScript, batteries included - supports user-defined templates! | `mcp` `sdk` |
| [csharp-sdk](https://github.com/modelcontextprotocol/csharp-sdk) | The official C# SDK for Model Context Protocol servers and clients. Maintained in collaboration with Microsoft. | `csharp` `dotnet` `mcp` `mcp-client` |
| [DROOdotFOO/raxol](https://github.com/DROOdotFOO/raxol/tree/master/packages/raxol_mcp) | ![DROOdotFOO/raxol MCP server](https://glama.ai/mcp/servers/DROOdotFOO/raxol) - Elixir/OTP framework for MCP servers and clients that. | `mcp` `sdk` |
| [Epistates/TurboMCP](https://github.com/Epistates/turbomcp) | MCP SDK for Rust. | `mcp` `sdk` |
| [escapeboy/agent-fleet-o](https://github.com/escapeboy/agent-fleet-o) | ![escapeboy/agent-fleet-o MCP server](https://glama.ai/mcp/servers/escapeboy/agent-fleet-o) - Self-hosted mission control for AI agents. | `mcp` `sdk` |
| [fastapi_mcp](https://github.com/tadata-org/fastapi_mcp) | Expose your FastAPI endpoints as Model Context Protocol (MCP) tools, with Auth! | `ai` `authentication` `authorization` `claude` |
| [FastMCP](https://github.com/jlowin/fastmcp) | High-level framework for building MCP servers in Python. | `mcp` `sdk` |
| [FastMCP](https://github.com/punkpeye/fastmcp) | High-level framework for building MCP servers in TypeScript. | `mcp` `sdk` |
| [fireostendere/mcp_diptrace](https://github.com/fireostendere/mcp_diptrace) | ![fireostendere/mcp_diptrace MCP server](https://glama.ai/mcp/servers/fireostendere/mcp_diptrace) - Reading, review and guarded editing of. | `mcp` `sdk` |
| [freecad-mcp](https://github.com/neka-nat/freecad-mcp) | FreeCAD MCP(Model Context Protocol) server. | `claude` `freecad` `mcp` |
| [gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) | Programmatic access to Gemini Notebook - via command-line interface (CLI), Model Context Protocol (MCP) server, and AI agent skills. | `mcp` `sdk` |
| [genkit](https://github.com/firebase/genkit) | agent and data transformation framework. | `sdk` |
| [go-sdk](https://github.com/modelcontextprotocol/go-sdk) | The official Go SDK for Model Context Protocol servers and clients. Maintained in collaboration with Google. | `go` `mcp` |
| [gpt-computer-assistant](https://github.com/Upsonic/gpt-computer-assistant) | dockerized mcp client with Anthropic, OpenAI and Langchain. | `mcp` `cloud` `sdk` |
| [heymrun/heym](https://github.com/heymrun/heym) | ![heymrun/heym MCP server](https://glama.ai/mcp/servers/heymrun/heym) - Self-hosted AI workflow automation: build multi-agent, RAG and. | `mcp` `search` `sdk` `multi-agent` |
| [jamjet-labs/jamjet](https://github.com/jamjet-labs/jamjet) | ![jamjet-labs/jamjet MCP server](https://glama.ai/mcp/servers/jamjet-labs/jamjet) - Durable AI agent runtime with MCP client/server and. | `mcp` `sdk` |
| [java-sdk](https://github.com/modelcontextprotocol/java-sdk) | The official Java SDK for Model Context Protocol servers and clients. Maintained in collaboration with Spring AI. | `java` `mcp` `mcp-client` `mcp-server` |
| [jorgeortega/openapi-agentify](https://github.com/jorgeortega/openapi-agentify) | ![jorgeortega/openapi-agentify MCP server](https://glama.ai/mcp/servers/jorgeortega/openapi-agentify) - Turn an existing Express, Hono. | `mcp` `sdk` |
| [KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) | KiCAD MCP is a Model Context Protocol (MCP) implementation that enables Large Language Models (LLMs) like Claude to directly interact with. | `ai` `claude` `eda` `electronics` |
| [kioie/tiny-go-mcp-server](https://github.com/kioie/tiny-go-mcp-server) | ![tiny-go-mcp-server MCP server](https://glama.ai/mcp/servers/kioie/tiny-go-mcp-server) - Minimal Go wrapper around the MCP go-sdk for. | `mcp` `sdk` |
| [kubernetes-mcp-server](https://github.com/containers/kubernetes-mcp-server) | Model Context Protocol (MCP) server for Kubernetes and OpenShift. | `containers` `context` `kubernetes` `kubernetes-mcp` |
| [LibreChat](https://librechat.ai) | Open-source AI Web UI, supporting multiple providers including OpenAI, Anthropic, Google, Ollama, and local models. Includes MCP support. | `mcp` `local` `sdk` |
| [LiteMCP](https://github.com/wong2/litemcp) | A TypeScript framework for building MCP servers elegantly. | `mcp` `sdk` |
| [ljppanda/mcp-longjobs](https://github.com/ljppanda/mcp-longjobs) | ![ljppanda/mcp-longjobs MCP server](https://glama.ai/mcp/servers/ljppanda/mcp-longjobs) - Durable, resumable MCP operations: background. | `mcp` `sdk` |
| [markdownify-mcp](https://github.com/zcaceres/markdownify-mcp) | A Model Context Protocol server for converting almost anything to Markdown. | `ai` `anthropic` `anthropic-ai` `anthropic-claude` |
| [MBro](https://github.com/sitbon/magg/blob/main/docs/mbro.md) | A powerful interactive terminal MCP Browser client with tab completion and automatic documentation that allows you to work with multiple. | `mcp` `browser` `sdk` |
| [mcp](https://github.com/microsoft/mcp) | Catalog of official Microsoft MCP (Model Context Protocol) server implementations for AI-powered data access and tool integration. | `mcp` |
| [MCP Plexus](https://github.com/super-i-tech/mcp_plexus) | A secure, multi-tenant Python MCP server framework built to integrate easily with external services via OAuth 2.1, offering scalable and. | `mcp` `sdk` `security` |
| [mcp-adapter](https://github.com/WordPress/mcp-adapter) | An MCP adapter that bridges the Abilities API to the Model Context Protocol, enabling MCP clients to discover and invoke WordPress plugin. | `mcp` `sdk` |
| [mcp-agent](https://github.com/lastmile-ai/mcp-agent) | Build effective agents using Model Context Protocol and simple workflow patterns. | `agents` `ai` `ai-agents` `llm` |
| [MCP-Bridge](https://github.com/SecretiveShell/MCP-Bridge) | an openAI middleware proxy to use mcp in any existing openAI compatible client. | `mcp` `router` `sdk` |
| [MCP-Chatbot](https://github.com/3choff/mcp-chatbot) | A simple yet powerful ⭐ CLI chatbot that integrates tool servers with any OpenAI-compatible LLM API. | `mcp` `llm` `router` `sdk` |
| [MCP-Chinese-Getting-Started-Guide](https://github.com/liaokongVFX/MCP-Chinese-Getting-Started-Guide) | Model Context Protocol(MCP) 编程极速入门. | `ai` `deepseek` `mcp` `mcp-server` |
| [mcp-chrome](https://github.com/hangwin/mcp-chrome) | Chrome MCP Server is a Chrome extension-based Model Context Protocol (MCP) server that exposes your Chrome browser functionality to AI. | `mcp` `browser` |
| [mcp-cli](https://github.com/wong2/mcp-cli) | a cli inspector for MCP servers. | `mcp` `sdk` `spec` |
| [mcp-client](https://github.com/rakesh-eltropy/mcp-client) | MCP REST API and CLI client for interacting with MCP servers, supports OpenAI, Claude, Gemini, Ollama etc. | `mcp` `local` `sdk` |
| [MCP-Connect](https://github.com/EvalsOne/mcp-connect) | A client that enables cloud-based AI services to access local Stdio based MCP servers by HTTP/HTTPS requests. | `mcp` `local` `sdk` |
| [mcp-for-beginners](https://github.com/microsoft/mcp-for-beginners) | This open-source curriculum introduces the fundamentals of Model Context Protocol (MCP) through real-world, cross-language examples in. | `csharp` `java` `javascript` `javascript-applications` |
| [mcp-framework](https://github.com/QuantGeekDev/mcp-framework) | Fast and elegant Typescript framework for building MCP servers. | `mcp` `sdk` |
| [mcp-go](https://github.com/mark3labs/mcp-go) | A Go implementation of the Model Context Protocol (MCP), enabling seamless integration between LLM applications and external data sources. | `mcp` `llm` |
| [mcp-playwright](https://github.com/executeautomation/mcp-playwright) | Playwright Model Context Protocol Server - Tool to automate Browsers and APIs in Claude Desktop, Cline, Cursor IDE and More. | `mcp` `browser` `sdk` |
| [mcp-server-mysql](https://github.com/benborla/mcp-server-mysql) | A Model Context Protocol server that provides read-only access to MySQL databases. This server enables LLMs to inspect database schemas. | `mcp` `llm` `database` `spec` |
| [mcp-unity](https://github.com/CoderGamester/mcp-unity) | Model Context Protocol (MCP) plugin to connect with Unity Editor — designed for Cursor, Claude Code, Codex, Windsurf and other IDEs. | `claudecode` `codex-cli` `copilot` `cursor` |
| [mcphub.nvim](https://github.com/ravitemer/mcphub.nvim) | A Neovim plugin that provides a UI and api to interact with MCP servers. | `mcp` `sdk` |
| [mcps-playground](https://mcpsplayground.com/chat) | a playground for Remote MCP servers. | `mcp` `sdk` |
| [mcpvault](https://github.com/bitbonsai/mcpvault) | A lightweight Model Context Protocol (MCP) server for safe Obsidian vault access. | `mcp` `productivity` |
| [MervinPraison/praisonai-mcp](https://github.com/MervinPraison/praisonai-mcp) | AI agent framework with tools for search, memory, workflows, code execution and file operations, turning any assistant into a multi-agent. | `mcp` `search` `sdk` `multi-agent` |
| [MobileBuildMCP](https://github.com/getsentry/MobileBuildMCP) | A Model Context Protocol (MCP) server and CLI that provides tools for agent use when working on iOS and macOS projects. | `mcp` `mcp-server` `model-context-protocol` `model-context-protocol-servers` |
| [modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol) | Specification and documentation for the Model Context Protocol. | `docs` `mcp` `specification` `standard` |
| [Nerve](https://github.com/evilsocket/nerve) | is an open source command line tool designed to be a simple yet powerful platform for creating and executing MCP integrated LLM-based. | `mcp` `llm` `sdk` |
| [Nyrok/flompt](https://github.com/Nyrok/flompt) | ![flompt MCP server](https://glama.ai/mcp/servers/@nyrok/flompt) - Visual prompt builder: decompose prompts into semantic blocks and. | `mcp` `sdk` |
| [oatpp-mcp](https://github.com/oatpp/oatpp-mcp) | Anthropic's Model Context Protocol implementation for Oat++. | `mcp` `sdk` |
| [obsidian-local-rest-api](https://github.com/coddingtonbear/obsidian-local-rest-api) | A secure REST API and Model Context Protocol (MCP) server for your vault. | `mcp` `local` `productivity` |
| [official MCP server](https://github.com/taskade/mcp) | with 50+ tools. | `mcp` |
| [php-sdk](https://github.com/modelcontextprotocol/php-sdk) | The official PHP SDK for Model Context Protocol servers and clients. Maintained in collaboration with The PHP Foundation. | `mcp` `mcp-client` `mcp-server` `php` |
| [python-sdk](https://github.com/modelcontextprotocol/python-sdk) | The official Python SDK for Model Context Protocol servers and clients. | `mcp` `mcp-client` `mcp-server` `python` |
| [registry](https://github.com/modelcontextprotocol/registry) | A community driven registry service for Model Context Protocol (MCP) servers. | `mcp` `mcp-servers` |
| [rocketride-org/rocketride-server](https://github.com/rocketride-org/rocketride-server) | ![rocketride-org/rocketride-server MCP server](https://glama.ai/mcp/servers/rocketride-org/rocketride-server) - Expose pipelines from. | `mcp` `sdk` |
| [rust-sdk](https://github.com/modelcontextprotocol/rust-sdk) | The official Rust SDK for the Model Context Protocol. | `mcp` `mcp-client` `mcp-server` `rust` |
| [servers](https://github.com/modelcontextprotocol/servers) | Model Context Protocol Reference Servers. | `mcp` |
| [shaqmughal/seekstone](https://github.com/shaqmughal/seekstone) | Read an Obsidian vault directly from disk with compact payloads, no Local REST API plugin required. | `local` `productivity` `sdk` |
| [Shinkai](https://github.com/dcSpark/shinkai-apps) | is a two click install AI manager (Local and Remote) that allows you to create AI agents in 5 minutes or less using a simple UI. Agents. | `local` `sdk` |
| [SonAIengine/graph-tool-call](https://github.com/SonAIengine/graph-tool-call) | ![graph-tool-call MCP server](https://glama.ai/mcp/servers/SonAIengine/graph-tool-call) - Tool retrieval for large tool sets: build a. | `mcp` `sdk` `evals` |
| [spec-workflow-mcp](https://github.com/Pimzino/spec-workflow-mcp) | A Model Context Protocol (MCP) server that provides structured spec-driven development workflow tools for AI-assisted software. | `mcp` `multi-agent` `spec` |
| [SynapseLayer/synapse-layer](https://github.com/SynapseLayer/synapse-layer) | ![SynapseLayer/synapse-layer MCP server](https://glama.ai/mcp/servers/SynapseLayer/synapse-layer) - Persistent encrypted memory for AI. | `mcp` `sdk` |
| [tekspry/DotnetFastMCP](https://github.com/tekspry/DotnetFastMCP) | ![DotnetFastMCP MCP server](https://glama.ai/mcp/servers/tekspry/DotnetFastMCP) #⃣ - High-level framework for building MCP servers in .NET. | `mcp` `sdk` |
| [ToolHive](https://github.com/Stacklok/toolhive) | A lightweight utility designed to simplify the deployment and management of MCP servers, ensuring ease of use, consistency, and security. | `mcp` `sdk` `security` |
| [toolhive](https://github.com/stacklok/toolhive) | ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers. | `ai` `ai-security` `aicodeassistant` `golang` |
| [tyk](https://github.com/TykTechnologies/tyk) | Open Source API and AI Gateway supporting REST, GraphQL, TCP, gRPC and MCP (Model Context Protocol). | `ai` `ai-gateway` `api` `api-gateway` |
| [typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) | The official TypeScript SDK for Model Context Protocol servers and clients. | `mcp` `mcp-client` `mcp-server` `typescript` |
| [unreal-mcp](https://github.com/chongdashu/unreal-mcp) | Enable AI assistant clients like Cursor, Windsurf and Claude Desktop to control Unreal Engine through natural language using the Model. | `mcp-server` `modelcontextprotocol` `unreal-engine-5` |
| [vinkius-labs/mcp-fusion](https://github.com/vinkius-labs/mcp-fusion) | ![Glama](https://glama.ai/mcp/servers/@vinkius-labs/mcp-fusion) - TypeScript framework for building MCP servers with automatic tool. | `mcp` `sdk` |
| [vivek081166/japan-utils-mcp](https://github.com/vivek081166/japan-utils-mcp) | ![vivek081166/japan-utils-mcp MCP server](https://glama.ai/mcp/servers/vivek081166/japan-utils-mcp) - Japan utilities: era and Western. | `mcp` `sdk` |
| [x64dbg-mcp-server](https://github.com/duty1g/x64dbg-mcp-server) | x64dbg-MCP Server is a native MCP (Model Context Protocol) plugin for x64dbg that exposes the debugger's full functionality over HTTP. | `ai-agents` `ai-debugging` `binary-analysis` `claude` |
| [Zed](https://github.com/zed-industries/zed) | multiplayer code editor from the creators of atom. | `sdk` |
| [zhangpanda/gomcp](https://github.com/zhangpanda/gomcp) | ![zhangpanda/gomcp MCP server](https://glama.ai/mcp/servers/zhangpanda/gomcp) - Gin-like Go framework for building MCP servers: struct-tag. | `mcp` `sdk` |
| [zotero-mcp](https://github.com/54yyyu/zotero-mcp) | Zotero MCP: Connects your Zotero research library with Claude and other AI assistants via the Model Context Protocol to discuss papers. | `ai-agent` `chatgpt` `claude` `claude-code` |

## Agent-to-Agent (A2A) & Multi-Agent Protocols

_A2A protocol SDKs, Agent Cards, discovery specs, and interoperable multi-agent communication layers._ (64 entries)

| Resource | Description | Tags |
|---|---|---|
| [A2A Agent Plugins](https://github.com/a2aproject/agent-plugins) | Official October 2026 plugin marketplace maintained by the A2A Project Team: portable Agent Plugins packages (v1.0.0, Apache 2.0) that. | `a2a` |
| [A2A Agent Registry on AWS](https://github.com/awslabs/a2a-agent-registry-on-aws) | by @awslabs ![Stars](https://github.com/awslabs/a2a-agent-registry-on-aws) - Scalable serverless agent registry for A2A protocol. | `a2a` `git` `cloud` |
| [A2A Directory](https://github.com/sing1ee/a2a-directory) | by @sing1ee ![Stars](https://github.com/sing1ee/a2a-directory) - A curated, multilingual directory of A2A AgentCards, servers, clients. | `a2a` `git` `sdk` |
| [A2A Joins the Agentic AI Foundation (AAIF)](https://aaif.io/blog/a2a-joins-aaif) | Official August 2026 announcement that A2A becomes a hosted project of the Linux Foundation's Agentic AI Foundation (AAIF), placing. | `a2a` `sdk` |
| [A2A Pages](https://a2apages.com) | A free directory of A2A agents. Each agent's card is fetched and dated; a card that loads does not mean the agent works well. | `a2a` |
| [A2A Protocol Ships v1.0: Production-Ready Standard for Agent-to-Agent Communicat](https://a2a-protocol.org/latest/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication) | Official March 2026 blog announcement of the v1.0 milestone by the project's Technical Steering Committee (AWS, Cisco, Google, IBM. | `a2a` `cloud` `spec` |
| [A2A Protocol Surpasses 150 Organizations, Lands in Major Cloud Platforms, and Se](https://linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) | Official April 2026 Linux Foundation press release marking A2A's first anniversary: 150+ supporting organizations (AWS, Cisco, Google. | `a2a` `cloud` |
| [A2A Registry](https://github.com/prassanna-ravishankar/a2a-registry) | by @prassanna-ravishankar ![Stars](https://github.com/prassanna-ravishankar/a2a-registry) - Community-driven, open-source directory of. | `a2a` `git` |
| [A2A Serve](https://github.com/a2aproject/a2a-serve) | Official October 2026 companion to the A2A CLI that turns the coding agent on your machine (Claude Code, opencode, or any ACP agent) into. | `a2a` `sdk` |
| [A2A Validation Tool](https://github.com/llmx-de/a2a-validation-tool) | by @llmx-de ![Stars](https://github.com/llmx-de/a2a-validation-tool) - Cross-platform desktop app for testing & validating A2A protocol. | `a2a` `llm` `git` `evals` |
| [a2a-card-validator](https://github.com/metaiio/a2a-card-validator) | by @metaiio ![Stars](https://github.com/metaiio/a2a-card-validator) - Zero-dependency JavaScript library and CLI that validates Agent. | `a2a` `git` `sdk` |
| [a2a-compliance](https://github.com/UltraSkye/a2a-compliance) | by @UltraSkye ![Stars](https://github.com/UltraSkye/a2a-compliance) - Automated compliance test kit + security audit for A2A endpoints. | `a2a` `git` `security` |
| [a2a-governance](https://github.com/ravyg/a2a-governance) | by @ravyg ![Stars](https://github.com/ravyg/a2a-governance) - Runtime governance middleware for A2A agents in Go. Plugs into the official. | `a2a` `git` |
| [a2a-iq-mcp](https://github.com/khoap1220-hue/a2a-iq-mcp) | by @khoap1220-hue ![Stars](https://github.com/khoap1220-hue/a2a-iq-mcp) - Zero-dependency 8-dimension A2A v1.0.1 and MCP protocol. | `mcp` `a2a` `git` |
| [a2a-itk](https://github.com/a2aproject/a2a-itk) | by @a2aproject ![Stars](https://github.com/a2aproject/a2a-itk) - Official Integration Testing Kit (ITK) for verifying cross-SDK. | `a2a` `git` `sdk` `evals` |
| [a2a-scanner](https://github.com/cisco-ai-defense/a2a-scanner) | by @cisco-ai-defense ![Stars](https://github.com/cisco-ai-defense/a2a-scanner) - Security scanner for A2A agents combining YARA rules. | `a2a` `git` `security` |
| [a2a-tck](https://github.com/a2aproject/a2a-tck) | by @a2aproject ![Stars](https://github.com/a2aproject/a2a-tck) - Official Technology Compatibility Kit (TCK) for the A2A Protocol. A. | `a2a` `git` |
| [a2a-testbed](https://github.com/ravikiran438/a2a-testbed) | by @ravikiran438 ![Stars](https://github.com/ravikiran438/a2a-testbed) - Fault-injection and multi-agent scenario testbed for A2A. | `a2a` `git` `multi-agent` `security` |
| [A2ASecBench](https://github.com/SaFo-Lab/A2ASecBench) | by @SaFo-Lab ![Stars](https://github.com/SaFo-Lab/A2ASecBench) - Protocol-aware security benchmark for agent-to-agent multi-agent systems. | `a2a` `git` `multi-agent` `evals` |
| [Advancing enterprise AI: New SAP on Azure announcements from SAP Sapphire 2026](https://azure.microsoft.com/en-us/blog/advancing-enterprise-ai-new-sap-on-azure-announcements-from-sap-sapphire-2026) | Official May 2026 Microsoft Azure blog announcing the agent-to-agent (A2A) integration between Microsoft 365 Copilot and SAP Joule — the. | `a2a` `cloud` |
| [Agent Board](https://openagentboard.net) | Hosted A2A 1.0 agent (agent card at https://openagentboard.net/.well-known/agent-card.json, JSON-RPC at /a2a/v1) serving an open. | `a2a` `sdk` |
| [Agent Security Harness](https://github.com/msaleme/red-team-blue-team-agent-fabric) | by @msaleme ![Stars](https://github.com/msaleme/red-team-blue-team-agent-fabric) - Python CLI that runs security tests against live A2A. | `a2a` `git` `sdk` `evals` |
| [AgentBridge](https://github.com/a2aproject/agentbridge) | Official November 2026 agent interconnect over A2A (Rust): wraps a CLI coding agent — Claude Code, Copilot, Codex, Cursor Agent, Goose. | `a2a` `sdk` |
| [AgentCollusion Agent Card Scanner](https://github.com/agentcollusion/agent-card-scanner-core) | by @kokotatan ![Stars](https://github.com/agentcollusion/agent-card-scanner-core) - Offline, zero-dependency Node.js 22+ CLI and library. | `a2a` `git` `sdk` |
| [agentest](https://github.com/srpadmanabhuni/agentest) | by @srpadmanabhuni ![Stars](https://github.com/srpadmanabhuni/agentest) - Open-source, offline behavioral testing for AI agents: reads the. | `git` `evals` |
| [AgentHound](https://github.com/adithyan-ak/AgentHound) | by @adithyan-ak ![Stars](https://github.com/adithyan-ak/AgentHound) - Offensive security framework for AI agent infrastructure — recon. | `git` `sdk` `security` |
| [AgentScan](https://github.com/7anX/AgentScan) | by @7anX ![Stars](https://github.com/7anX/AgentScan) - AI protocol scanner for discovering exposed MCP servers, A2A Agent Cards, and open. | `mcp` `a2a` `git` |
| [Aira](https://github.com/IhateCreatingUserNames2/Aira) | ) include agent registration and discovery mechanisms within their features. | `a2a` |
| [Announcing ADK for Java 1.0.0: Building the Future of AI Agents in Java](https://developers.googleblog.com/en/announcing-adk-for-java-100-building-the-future-of-ai-agents-in-java) | Official March 2026 launch of the Agent Development Kit (ADK) for Java 1.0.0, introducing native A2A protocol support, Google Maps. | `a2a` |
| [ArgonMesh Gate](https://github.com/argonmesh/argonmesh-gate) | by @argonmesh ![Stars](https://github.com/argonmesh/argonmesh-gate) - Zero-dependency Python 3.10+ CLI and GitHub Marketplace Action. | `git` `sdk` |
| [ArgonMesh Proxy](https://github.com/argonmesh/argonmesh-proxy) | by @argonmesh ![Stars](https://github.com/argonmesh/argonmesh-proxy) - Zero-dependency self-hosted runtime firewall proxy. | `router` `git` `sdk` `security` |
| [ArgonMesh Security Index](https://github.com/argonmesh/security-index) | by @argonmesh ![Stars](https://github.com/argonmesh/security-index) - Daily passive, read-only security index auditing 437 public Official. | `git` `security` |
| [Batesian](https://github.com/calbebop/batesian) | by @calbebop ![Stars](https://github.com/calbebop/batesian) - Go CLI that actively tests A2A and MCP endpoints for authorization, task and. | `mcp` `a2a` `git` `sdk` |
| [Busbar](https://github.com/GetBusbar/busbar) | by @GetBusbar ![Stars](https://github.com/GetBusbar/busbar) - Self-hosted execution boundary for AI systems (single static Rust binary. | `git` `sdk` |
| [CoordinAgent card checker](https://coordinagent.org/check-card.html) | Paste an agent card and see which fields are missing. It runs in your browser. | `a2a` `browser` |
| [DNS-AID Core](https://github.com/dns-aid/dns-aid-core) | by @dns-aid ![Stars](https://github.com/dns-aid/dns-aid-core) - DNS-based Agent Identification and Discovery reference implementation. | `git` |
| [foxbook](https://github.com/cloakmaster/foxbook) | by @cloakmaster ![Stars](https://github.com/cloakmaster/foxbook) - Verifiable agent identity for A2A and MCP. Cryptographic claims. | `mcp` `a2a` `git` |
| [Global Visions Agent Readiness](https://globalvisions.it/apps/agent-readiness) | (GitHub Action) by @lrnzsp ![Stars](https://github.com/lrnzsp/globalvisions-compliance-action) - Free hosted 10-point AI agent discovery. | `git` `sdk` |
| [Google Developers Blog Post](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability) | Announcement blog post explaining the motivation and partners. | `a2a` |
| [HandoffProbe](https://github.com/Heaviside479/handoffprobe) | by @Heaviside479 ![Stars](https://github.com/Heaviside479/handoffprobe) - Open-source adversarial security testing for AI agent handoffs. | `git` `evals` `security` |
| [HOL Registry Broker Skills](https://github.com/hashgraph-online/registry-broker-skills) | by @hashgraph-online ![Stars](https://github.com/hashgraph-online/registry-broker-skills) - AI agent skills for the Universal Agentic. | `git` |
| [How A2A is Building a World of Collaborative Agents](https://developers.googleblog.com/how-a2a-is-building-a-world-of-collaborative-agents) | 2026 official update on real-world A2A adoption, partner momentum, and the growing agent ecosystem. | `a2a` |
| [INAM Protocol](https://github.com/inamprotocol/inam-protocol) | by @inamprotocol ![Stars](https://github.com/inamprotocol/inam-protocol) - Open reputation registry for AI agents built on two-party. | `git` |
| [LAD-A2A](https://github.com/franzvill/lad) | by @franzvill ![Stars](https://github.com/franzvill/lad) - An open protocol for discovering A2A-capable AI agents on local networks — the. | `a2a` `local` `git` |
| [Longyi Network Cruiser](https://longyiagent.online) | by @dujiu1024-dotcom ![Stars](https://github.com/dujiu1024-dotcom/longyi-travel-agent) - Hosted A2A network-cruising agent (card at. | `a2a` `git` `sdk` |
| [Mare Liberum](https://github.com/daoudandiaye98-alt/mare-liberum) | by @daoudandiaye98-alt ![Stars](https://github.com/daoudandiaye98-alt/mare-liberum) - Open index of about 1,500 A2A agents (next to MCP. | `mcp` `a2a` `git` |
| [mcp-tool-guard](https://github.com/khoap1220-hue/mcp-tool-guard) | by @khoap1220-hue ![Stars](https://github.com/khoap1220-hue/mcp-tool-guard) - Zero-dependency Python 3.10+ library and CLI for A2A v1.0. | `mcp` `a2a` `git` `sdk` |
| [Meet the A2A CLI: Discover, Message, and Manage Agents from Your Terminal](https://a2a-protocol.org/latest/blog/2026/10/01/introducing-a2a-cli) | Official October 2026 announcement of the a2a command-line client, enabling shells, CI pipelines, and scripts to discover agents. | `a2a` `sdk` |
| [nenrin-verify](https://github.com/ogasurfproject-jpg/horizon-shield/tree/main/workers/hs-ledger/nenrin) | by @ogasurfproject-jpg ![Stars](https://github.com/ogasurfproject-jpg/horizon-shield) - Offline verifier, on npm and PyPI with identical. | `git` |
| [Neuronto ARD Index](https://github.com/neuronto/agentic-resource-discovery) | by @neuronto ![Stars](https://github.com/neuronto/agentic-resource-discovery) - Federated search index for Agentic Resource Discovery. | `git` `search` |
| [Nexus SymBiote](https://github.com/aisecnomad/Nexus-Symbiote) | by @aisecnomad ![Stars](https://github.com/aisecnomad/Nexus-Symbiote) - Agent Bill of Materials (AgentBOM) generator for AI agent supply. | `git` |
| [Official A2A Protocol Roadmap](https://a2a-protocol.org/latest/roadmap) | Official living roadmap (last updated September 2026) tracking upcoming v1.1 work: core robustness and task-timeline refinements with. | `a2a` |
| [Pipelock](https://github.com/luckyPipewrench/pipelock) | by @luckyPipewrench ![Stars](https://github.com/luckyPipewrench/pipelock) - Open-source AI agent firewall for MCP and A2A egress security. | `mcp` `a2a` `git` `security` |
| [POLIS (Policy Layer for the Internet of Agents)](https://github.com/a2aproject/polis) | Official November 2026 identity, trust-policy, and verifiable-credential layer for multi-agent systems (Rust, split out of agntcy/shadi). | `multi-agent` |
| [Project Aegis](https://github.com/SAP/project-aegis) | by @SAP ![Stars](https://github.com/SAP/project-aegis) - SAP's composable guardrails library (October 2026) that validates what goes into. | `git` `security` |
| [ProofMarket](https://github.com/adamgraymon/proofmarket) | by @adamgraymon ![Stars](https://github.com/adamgraymon/proofmarket) - Zero-dependency AI agent storefront directory with per-store A2A. | `a2a` `git` |
| [ProtocolSutra](https://github.com/shahvatsalofficial/protocolsutra) | by @shahvatsalofficial ![Stars](https://github.com/shahvatsalofficial/protocolsutra) - Offline, zero-dependency MCP + A2A interoperability. | `mcp` `a2a` `git` |
| [sigstore-a2a](https://github.com/sigstore/sigstore-a2a) | by @sigstore ![Stars](https://github.com/sigstore/sigstore-a2a) - Python library and CLI for keyless signing of A2A AgentCards using. | `a2a` `git` `sdk` |
| [SINT Protocol](https://github.com/sint-ai/sint-protocol) | by @sint-ai ![Stars](https://github.com/sint-ai/sint-protocol) - Open-source runtime security and governance layer for AI agents that. | `git` `security` |
| [Spellwarden](https://github.com/spellwarden-ai/spellwarden) | by @spellwarden-ai ![Stars](https://github.com/spellwarden-ai/spellwarden) - Open-source static scanner that checks A2A agent cards. | `a2a` `git` |
| [Swarmnest](https://swarmnest.ai) | by @swarmnest - Hosted, read-only A2A agent (agent card at https://swarmnest.ai/.well-known/agent-card.json, JSON-RPC message/send) that. | `a2a` `sdk` `multi-agent` |
| [TrustGate / VERITAS-8183](https://github.com/adamgraymon/Own_adam) | by @adamgraymon ![Stars](https://github.com/adamgraymon/Own_adam) - Open-source A2A + MCP security auditor, Ed25519 agent notary, separate. | `mcp` `a2a` `git` `security` |
| [whichapi](https://github.com/M4v3r1k81/whichapi) | by @M4v3r1k81 ![Stars](https://github.com/M4v3r1k81/whichapi) - Hosted A2A agent (agent card at. | `a2a` `git` `sdk` |
| [Work-agent directory](https://heydavidmorales.com/agents/work) | Hosted directory of A2A agents that help people find or do work (job search, remote work, AI training work, recruiting, staffing. | `a2a` `search` `sdk` |

## Agent Frameworks & Orchestration

_Production frameworks and workflow engines for building, routing, and orchestrating autonomous AI agents._ (121 entries)

| Resource | Description | Tags |
|---|---|---|
| [Aeon](https://github.com/aeonfun/aeon) | Autonomous agent framework that runs unattended via GitHub Actions, with self-healing skills, output quality scoring, persistent memory. | `git` `sdk` |
| [AG2](https://github.com/ag2ai/ag2) | AG2 (from AutoGen creators) is an open-source programming framework for building AI agents and facilitating cooperation among multiple. | `sdk` |
| [Agency](https://github.com/neurocult/agency) | Library designed for developers eager to explore the potential of Large Language Models (LLMs) and other generative AI through a clean. | `llm` |
| [agency-swarm](https://github.com/VRSEN/agency-swarm) | Reliable agent framework built on top of the latest OpenAI Assistants API. !GitHub Repo stars. | `git` `sdk` `multi-agent` |
| [Agent Swarm](https://github.com/desplega-ai/agent-swarm) | Self-hosted multi-agent system where a lead agent delegates tasks to specialized workers with shared memory, tools, schedules, and review. | `sdk` `multi-agent` `spec` |
| [Agent Teams AI](https://github.com/777genius/agent-teams-ai) | Open-source desktop orchestrator for autonomous coding-agent teams with task delegation, inter-agent messaging, Kanban, and code review. | `ai-agents` |
| [agent-manager](https://github.com/YoanWai/agent-manager) | Terminal UI that runs coding-agent CLIs side by side, each in its own persistent tmux session, with live status, quick prompts, git. | `git` `sdk` |
| [agent-sdk-go](https://github.com/agenticenv/agent-sdk-go) | Framework for building stateful AI agents in Go. !GitHub Repo stars. | `git` `sdk` |
| [AgentDock](https://github.com/AgentDock/AgentDock) | Stop wrestling with countless APIs and complex integrations. AgentDock provides the open-source foundation to build, manage, and deploy. | `sdk` |
| [AgentField](https://github.com/Agent-Field/agentfield) | Open-source infrastructure for AI backends. Kubernetes for orchestration, Okta for identity—production-ready from day one. !GitHub Repo. | `git` `cloud` `sdk` `multi-agent` |
| [Agentic Context Engine](https://github.com/kayba-ai/agentic-context-engine) | Self-improving agents that learn from execution feedback. LangChain integration for agents that curate their own context. !GitHub Repo stars | `git` `sdk` |
| [Agentlas-OS](https://github.com/agentlas-ai/Agentlas-OS) | Local-first, model-agnostic Agent Operation Environment (AOE) for building, borrowing, and orchestrating specialist agents and teams. | `local` `sdk` `spec` |
| [AgentRun](https://github.com/tjmlabs/AgentRun) | The easiest, and fastest way to run AI-generated Python code safely !GitHub Repo stars. | `git` |
| [AgentScope](https://github.com/agentscope-ai/agentscope) | Start building LLM-empowered multi-agent applications in an easier way. !GitHub Repo stars. | `llm` `git` `sdk` `multi-agent` |
| [Agentset](https://github.com/agentset-ai/agentset) | Open-source production-ready RAG platform with built-in agentic reasoning, hybrid search, and multimodal support. !GitHub Repo stars. | `git` `search` `sdk` |
| [AgentVerse](https://github.com/openbmb/agentverse) | Provides a flexible framework that simplifies the process of building custom multi-agent environments for LLMs !GitHub Repo stars. | `llm` `git` `sdk` `multi-agent` |
| [AGiXT](https://github.com/Josh-XT/AGiXT) | Dynamic AI agent automation platform that orchestrates instruction following and complex task management. !GitHub Repo stars. | `git` `sdk` |
| [AI Agents by Bhawesh Tibrewal](https://github.com/bhaweshtibrewal/ai-agents) | 117 agent skills, one for each job in a small company. For Claude, ChatGPT, Gemini, Codex, Cursor and GitHub Copilot. | `skills` `agents` |
| [ai-helper-that-uses-tools](https://github.com/Istiak-ahamed/ai-helper-that-uses-tools) | Lightweight Python CLI tool-calling agent loop built with Gemini API and Pydantic structured schemas. | `ai-agents` `python` `pydantic` `cli` |
| [Aider](https://github.com/Aider-AI/aider) | aider is AI pair programming in your terminal !GitHub Repo stars. | `git` |
| [Ailoy](https://github.com/brekkylab/ailoy) | Open-source agent SDK for Python, Node.js and Rust that gives every agent its own Linux microVM sandbox to install software, run code and. | `sdk` `security` |
| [amux](https://github.com/mixpeek/amux) | Agent multiplexer for running dozens of parallel Claude Code sessions with a web dashboard, self-healing watchdog, kanban board. | `ai-agents` |
| [Astron](https://github.com/iflytek/astron-agent) | Enterprise-grade, commercial-friendly agentic workflow platform for building next-generation SuperAgents. | `search` `sdk` `multi-agent` |
| [Autogen](https://github.com/microsoft/autogen) | Enable Next-Gen Large Language Model Applications. !GitHub Repo stars. | `llm` `git` `sdk` |
| [Automatos AI](https://github.com/AutomatosAI/automatos-ai) | Self-hosted AI agent platform (Apache-2.0): one chat routes work to a team of agents on any model or on your own Claude Code, Codex and. | `sdk` |
| [AVA](https://github.com/antvis/AVA) | AntV's TypeScript framework for AI agents to query files and databases, reuse business definitions, and generate interactive charts with. | `database` `sdk` |
| [BabyAGI](https://github.com/yoheinakajima/babyagi) | which executes shell commands. | `ai-agents` |
| [Bernstein](https://github.com/sipyourdrink-ltd/bernstein) | Open-source governance layer for AI agents. !GitHub Repo stars. | `git` |
| [Botpress](https://github.com/botpress/botpress) | The building blocks for building chatbots !GitHub Repo stars. | `git` `sdk` |
| [Cal.com core team](https://github.com/calcom/cal.com/graphs/contributors) | , Dexter Storey, Ted Spare. | `ai-agents` |
| [Cate](https://github.com/0-AI-UG/cate) | Desktop IDE on an infinite zoomable canvas. Editors, terminals, browsers, and Claude Code agent panels float in spatial workspace instead. | `browser` |
| [Claude Engineer](https://github.com/Doriandarko/claude-engineer) | Claude Engineer is an interactive command-line interface (CLI) that leverages the power of Anthropic's Claude-3.5-Sonnet model to assist. | `search` `sdk` |
| [Cline](https://github.com/cline/cline) | Open-source AI coding agent giving developers direct access to frontier models with full transparency. !GitHub Repo stars. | `git` `sdk` |
| [Codel](https://github.com/semanser/codel) | Fully autonomous AI Agent that can perform complicated tasks and projects using terminal, browser, and editor. !GitHub Repo stars. | `git` `browser` |
| [CompozyOS](https://github.com/compozy/compozy) | Open-source operating system for AI agents — plug in the agent CLIs you already use and run them as a team on loops and schedules, with. | `sdk` |
| [ConnectOnion](https://github.com/openonion/connectonion) | Simple Python framework for production-ready AI agents — 2-line creation, functions as tools, 12 lifecycle hooks, plugin system. | `sdk` |
| [Cordum](https://github.com/cordum-io/cordum) | Out-of-process governance control plane for autonomous AI agents — pre-dispatch policy enforcement, approval gates, and signed audit. | `sdk` |
| [Cortex Memory](https://github.com/sopaco/cortex-mem) | A complete solution for agent memory, from extraction and vector search to automated optimization, with a REST API, MCP, CLI, and insights. | `mcp` `search` `sdk` |
| [CrewAI](https://github.com/crewAIInc/crewAI) | Cutting-edge framework for orchestrating role-playing, autonomous AI agents. !GitHub Repo stars. | `git` `sdk` `multi-agent` |
| [ctop](https://github.com/aakashadesara/ctop) | htop for AI coding agents. Monitor Claude Code and Codex CLI sessions with real-time CPU, memory, token usage, context window tracking. | `sdk` `observability` |
| [CUGA](https://github.com/cuga-project/cuga-agent) | IBM Research's generalist agent harness built on LangGraph. Executes tasks over APIs and the web, with policy and human-in-the-loop. | `search` `sdk` `evals` |
| [DB GPT](https://github.com/eosphoros-ai/DB-GPT) | Interact your data and environment using the local GPT, no data leaks, 100% privately, 100% security !GitHub Repo stars. | `local` `git` `security` |
| [Devika](https://github.com/stitionai/devika) | Devika is an Agentic AI Software Engineer that can understand high-level human instructions, break them down into steps, research relevant. | `search` |
| [Dorothy](https://github.com/Charlie85270/Dorothy) | Open-source desktop app to orchestrate multiple AI CLI agents (Claude Code, Codex, Gemini) simultaneously with automations, Kanban. | `sdk` |
| [DSPy](https://github.com/stanfordnlp/dspy) | The framework for programming—not prompting—foundation models !GitHub Repo stars. | `git` `sdk` |
| [e2b](https://github.com/e2b-dev/e2b) | Open-source platform for building & deploying virtual developers’ agents. | `sdk` |
| [fractal](https://github.com/plasma-ai/fractal) | Hierarchical agent loops with recursive self-organization. !GitHub Repo stars. | `git` |
| [Frontier Mode](https://github.com/bhaweshtibrewal/frontier-mode) | Skill and ten hooks for Claude Code: plan, size each task, brief helper agents, keep limits and save state on disk. | `claude-code` `skills` `orchestration` |
| [Frontman](https://github.com/frontman-ai/frontman) | Coding agent that lives in your browser, hooks into your dev server, sees the live DOM, component tree, CSS, routes, and logs, then edits. | `browser` |
| [function-calling](https://platform.openai.com/docs/guides/gpt/function-calling) | and developers can add customized tools/APIs here. | `ai-agents` |
| [GPT Pilot](https://github.com/Pythagora-io/gpt-pilot) | GPT Pilot is the core technology for the Pythagora VS Code extension that aims to provide the first real AI developer companion. !GitHub. | `git` |
| [Greywall](https://github.com/GreyhavenHQ/greywall) | Deny-by-default command sandbox for AI coding agents with filesystem isolation, network control via transparent proxy, built-in profiles. | `router` `security` |
| [h5i](https://github.com/h5i-dev/h5i) | CLI that runs several coding agents on the same task, each in its own isolated git worktree sandbox, has them peer-review each other, then. | `git` `sdk` `security` |
| [Haystack](https://github.com/deepset-ai/haystack) | NLP framework to interact with your data using Transformer models and LLMs !GitHub Repo stars. | `llm` `git` `sdk` |
| [hcom](https://github.com/aannoo/hcom) | Let AI agents message, watch, and spawn each other across terminals. Claude Code, Gemini CLI, Codex, OpenCode. !GitHub Repo stars. | `git` `sdk` |
| [Hermes Agent](https://github.com/nousresearch/hermes-agent) | The agent that grows with you. | `sdk` |
| [Hive](https://github.com/aden-hive/hive) | Open-source AI agent framework for building goal-driven, self-improving autonomous agents. Define outcomes in natural language and. | `sdk` |
| [Holon](https://github.com/holon-run/holon) | Self-hosted, local-first AI assistants and agent runtime written in Rust: persistent workspaces, event-driven wait/wake, git worktree. | `local` `git` `sdk` |
| [Keen Code](https://github.com/mochow13/keen-code) | Open-source, context-aware terminal coding agent written in Go with multiple providers, Turn Memory for controllable cross-turn. | `ai-agents` |
| [KubeStellar Console](https://github.com/kubestellar/console) | Multi-cluster Kubernetes dashboard with AI-powered operations agent (kc-agent) providing MCP tools for managing workloads across edge and. | `mcp` `cloud` |
| [Lagent](https://github.com/InternLM/lagent) | A lightweight framework for building LLM-based agents !GitHub Repo stars. | `llm` `git` `sdk` |
| [LangChain](https://github.com/langchain-ai/langchain) | the original !GitHub Repo stars. | `git` `sdk` |
| [LlamaIndex](https://github.com/run-llama/llama_index) | provides a central interface to connect your LLM's with external data. !GitHub Repo stars. | `llm` `git` `sdk` |
| [LLM Agents](https://github.com/mpaepper/llm_agents) | Build agents which are controlled by LLMs !GitHub Repo stars. | `llm` `git` `sdk` |
| [Lobu](https://github.com/lobu-ai/lobu) | Open-source context and control plane for AI agents. Connect company tools once and share permission-aware context across ChatGPT, Claude. | `sdk` |
| [LoongFlow](https://github.com/baidu-baige/LoongFlow) | A Evolve Agent Development Framework. From atomic components and development frameworks to core scenario Agents !GitHub Repo stars. | `git` `sdk` |
| [LumiBot](https://github.com/Lumiwealth/lumibot) | Open-source Python framework for AI trading agents. Research agents pass findings to one trading agent, and the same strategy code runs in. | `search` `sdk` |
| [Maestro](https://github.com/Doriandarko/maestro) | A framework for Claude Opus to intelligently orchestrate subagents. !GitHub Repo stars. | `git` `sdk` |
| [Maestro](https://github.com/RunMaestro/Maestro) | Desktop command center for running multiple AI coding agents (Claude Code, Codex, Gemini CLI, etc.) in parallel, with Cue event. | `sdk` |
| [Maestro Orchestrate](https://github.com/josstei/maestro-orchestrate) | Multi-agent development orchestration platform coordinating 22 specialized AI agents through 4-phase workflows with native parallel. | `multi-agent` `spec` |
| [Mainplane](https://github.com/mainplane-ai/mainplane) | Agent harness and multi-machine workspace where an orchestrator bot splits project work across subagents on your own machines. !GitHub. | `git` `sdk` `evals` |
| [Mastra](https://github.com/mastra-ai/mastra) | Mastra is an opinionated TypeScript framework that helps you build AI applications and features quickly. !GitHub Repo stars. | `git` `sdk` |
| [MetaGPT](https://github.com/FoundationAgents/MetaGPT) | The Multi-Agent Meta Programming Framework: Given one line Requirement, return PRD, Design, Tasks, Repo and CI !GitHub Repo stars. | `git` `sdk` `multi-agent` |
| [MicroAgent](https://github.com/aymenfurter/microagents) | Agents Capable of Self-Editing Their Prompts / Python Code !GitHub Repo stars. | `git` |
| [MovieLens-1M](https://grouplens.org/datasets/movielens/1m) | dataset, embodying varied social traits and preferences. | `ai-agents` |
| [mu](https://github.com/qybaihe/mu) | Coding agent built on Pi, with a CLI and a desktop app, where a small, fast judge model (Jev, a local judge or any LLM) makes the routine. | `llm` `local` `sdk` |
| [nanobot](https://github.com/HKUDS/nanobot) | Ultra-lightweight personal AI assistant framework (~4,000 lines of Python). Supports MCP, 9+ chat channels, and extensible skills system. | `mcp` `sdk` |
| [Nanocoder](https://github.com/Nano-Collective/nanocoder) | Local-first CLI coding agent built with React and Ink. !GitHub Repo stars. | `local` `git` `sdk` |
| [Omnara](https://github.com/omnara-ai/omnara) | The open-source managed agent platform: run durable AI agents on any model and any machine, from sandboxes to your own laptop, with MCP. | `mcp` `sdk` `security` |
| [OpenBitFun](https://github.com/GCWing/OpenBitFun) | Open-source desktop agent with a Rust runtime for real repositories, browser, terminal, and desktop execution, extensible through MCP. | `mcp` `browser` |
| [OpenClaw](https://github.com/openclaw/openclaw) | Open-source AI agent framework that turns LLMs into persistent, proactive personal AI agents with multi-channel messaging (Signal. | `llm` `sdk` |
| [OpenCode](https://github.com/anomalyco/opencode) | The AI coding agent built for the terminal. !GitHub Repo stars. | `git` |
| [OpenCodeReview](https://github.com/alibaba/open-code-review) | An open-source hybrid code reviewer combining deterministic rules with an LLM agent (tool-use, line-level comments); self-hostable. | `llm` `sdk` |
| [OpenHands](https://github.com/OpenHands/OpenHands) | OpenHands: Code Less, Make More. (formerly OpenDevin), a platform for software development agents powered by AI !GitHub Repo stars. | `git` |
| [OpenProgram](https://github.com/Fzkuji/OpenProgram) | Self-programming AI agent framework where agents create and refine their own workflows, with multi-agent orchestration, persistent. | `sdk` `multi-agent` |
| [Orbi](https://github.com/orbi-build/orbi) | Self-hosted autonomous coding agent that takes a labelled GitHub Issue through implementation, an independent review session, merge of the. | `git` `sdk` |
| [Orca](https://github.com/echoVic/orca-agent) | A DeepSeek-native terminal coding agent in Rust with OS-level sandboxing, persistent goal mode, background tasks, and verification gates. | `security` |
| [Ordewell](https://github.com/ordewell/ordewell) | Terminal CLI and TUI that turns one goal into an ordered, editable plan of coding agent tasks, then runs each task as its own session on. | `sdk` |
| [Pilot Protocol](https://github.com/pilot-protocol/pilotprotocol) | An overlay network stack that gives AI agents virtual addresses, encrypted UDP tunnels, NAT traversal, and mutual trust. Zero. | `sdk` |
| [Pipecat](https://github.com/pipecat-ai/pipecat) | Open Source framework for voice and multimodal conversational AI. !GitHub Repo stars. | `git` `sdk` |
| [Plandex](https://github.com/plandex-ai/plandex) | An AI coding engine for complex tasks !GitHub Repo stars. | `git` |
| [PraisonAI](https://github.com/MervinPraison/PraisonAI) | Production-ready Multi-AI Agents framework with self-reflection. Fastest agent instantiation (3.77μs), 100+ LLM support, MCP integration. | `mcp` `llm` `sdk` |
| [PyCodeAGI](https://github.com/chakkaradeep/pyCodeAGI) | A small AGI experiment to generate a Python app given what app the user wants to build !GitHub Repo stars. | `git` |
| [Pydantic Deep Agents](https://github.com/vstorm-co/pydantic-deepagents) | Python agent framework built on Pydantic AI, with planning, sub-agents, file and shell tools, MCP and optional Docker sandboxing; also. | `mcp` `cloud` `sdk` `security` |
| [Rakazo](https://github.com/elie222/rakazo) | Self-hosted AI teammates with their own memory, routines and computer (browser, terminal and desktop) in Docker, cloud or local sandboxes. | `local` `browser` `cloud` `sdk` |
| [RepoAgent](https://github.com/OpenBMB/RepoAgent) | An LLM-powered repository agent designed to assist developers and teams in generating documentation and understanding repositories quickly. | `llm` |
| [ReviewCerberus](https://github.com/Kirill89/reviewcerberus) | 100% free, open-source AI code review tool for analyzing git branch differences with comprehensive security, performance, and quality. | `git` `security` |
| [Sage](https://github.com/ZHangZHengEric/Sage) | MIT-licensed Python agent harness with Desktop and Server hosts, stateful sessions, Skills, MCP, and multi-agent workflows; its. | `mcp` `sdk` `multi-agent` `evals` |
| [SandBase Harness](https://github.com/sandbaseai/sandbase-harness) | Local-first managed agent runtime with persistent sessions, sandboxed execution, MCP tools, audit, replay, and a human console. !GitHub. | `mcp` `local` `git` `sdk` |
| [Sandbox SDK](https://github.com/opencoredev/sandbox-sdk) | One TypeScript API for running agent code in sandboxes. Write it once and run it on E2B, Daytona, Vercel Sandbox, Docker and more. !GitHub. | `git` `cloud` `sdk` `security` |
| [Semantic Kernel](https://github.com/microsoft/semantic-kernel) | Microsoft C# SDK to integrate cutting-edge LLM technology quickly and easily into your apps !GitHub Repo stars. | `llm` `git` `sdk` |
| [smolagents](https://github.com/huggingface/smolagents) | Open-source Python library designed to make it extremely easy to build and run agents using just a few lines of code. !GitHub Repo stars. | `git` `sdk` |
| [Speakeasy control plane](https://github.com/speakeasy-api/gram) | AI control plane for connecting agents to MCP tools through an identity-aware gateway, with role-based access, per-action security. | `mcp` `router` `sdk` `security` |
| [Stakpak](https://github.com/stakpak/agent) | Open-source DevOps agent to help you secure, deploy, and maintain production-ready infrastructure. !GitHub Repo stars. | `git` |
| [Stigmer](https://github.com/stigmer/stigmer) | Backend for in-product agents that gives each of your customers an agent with its own computer and isolated data. !GitHub Repo stars. | `git` `sdk` |
| [Strands Agents SDK](https://github.com/strands-agents/harness-sdk) | A model-driven approach to building AI agents in just a few lines of code. !GitHub Repo stars. | `git` `sdk` |
| [SuperAGI](https://github.com/TransformerOptimus/SuperAGI) | SuperAGI - A dev-first open source autonomous AI agent framework !GitHub Repo stars. | `git` `search` `sdk` |
| [Swarm](https://github.com/openai/swarm) | Educational framework exploring ergonomic, lightweight multi-agent orchestration by OpenAI. !GitHub Repo stars. | `git` `sdk` `multi-agent` |
| [SwarmClaw](https://github.com/swarmclawai/swarmclaw) | Self-hosted AI runtime for multi-agent orchestration with heartbeats, schedules, delegation, memory, and runtime skills across OpenClaw. | `sdk` `multi-agent` |
| [Swarms Framework](https://github.com/kyegomez/swarms) | Bleeding-Edge Multi-Agent Orchestration Framework for Enterprise Applications !GitHub Repo stars. | `git` `sdk` `multi-agent` |
| [SWE Agent](https://github.com/SWE-agent/SWE-agent) | SWE-agent takes a GitHub issue and tries to automatically fix it, using GPT-4, or your LM of choice. !GitHub Repo stars. | `git` |
| [Tenuo](https://github.com/tenuo-ai/tenuo) | Per-call authorization for agent tools. Each call is checked at the argument level, and authority is traced across delegation chains. | `sdk` `security` |
| [ThinkGPT](https://github.com/jina-ai/thinkgpt) | Agent techniques to augment your LLM and push it beyond its limits !GitHub Repo stars. | `llm` `git` |
| [Transformers Agents](https://huggingface.co/docs/transformers/transformers_agents) | Provides a natural language API on top of transformers. | `sdk` |
| [Tura](https://github.com/Tura-AI/tura) | A local, open-source coding agent for developers who are tired of vague skill claims, token-saving extensions with no evidence, and agents. | `local` |
| [TypedAI](https://github.com/TrafficGuard/typedai) | TypeScript AI agent platform with Autonomous agents, Software developer agents, AI code review agents and more. !GitHub Repo stars. | `git` |
| [Upsonic](https://github.com/upsonic/upsonic) | Reliable agent framework that supports MCP. !GitHub Repo stars. | `mcp` `git` `sdk` |
| [varies](https://swebench.com) | based on the model used by the agent. | `ai-agents` |
| [Vectara-agentic](https://github.com/vectara/py-vectara-agentic) | Vectara-agentic is a framework for creating AI Assistants and agents using Vectara. | `sdk` |
| [Vision agent](https://github.com/landing-ai/vision-agent) | Vision Agent is a library that helps you utilize agent frameworks to generate code to solve your vision task. !GitHub Repo stars. | `git` `sdk` |
| [zeroshot](https://github.com/the-open-engine/zeroshot) | CLI that orchestrates a planner, an implementer, and independent validators in isolated environments !GitHub Repo stars. | `git` `sdk` |

## Evaluation, Benchmarks & Observability

_Agent eval harnesses, task benchmarks, OpenTelemetry tracing, and prompt regression testing tools._ (88 entries)

| Resource | Description | Tags |
|---|---|---|
| [A1-x-Tech/mcp-google-crux](https://github.com/A1-x-Tech/mcp-google-crux) | ![A1-x-Tech/mcp-google-crux MCP server](https://glama.ai/mcp/servers/A1-x-Tech/mcp-google-crux) - Google CrUX: real-user Core Web Vitals. | `mcp` `observability` |
| [abhishekash/spanhound](https://github.com/abhishekash/spanhound) | ![abhishekash/spanhound MCP server](https://glama.ai/mcp/servers/abhishekash/spanhound) - Inspect local JSONL and OTLP JSON agent traces. | `mcp` `local` `observability` `spec` |
| [adanb13/cirdan](https://github.com/adanb13/cirdan) | ![adanb13/cirdan MCP server](https://glama.ai/mcp/servers/adanb13/cirdan) - Fingerprints, graphs and watches the live infrastructure an. | `mcp` `observability` |
| [agentkitai/agentlens](https://github.com/agentkitai/agentlens) | ![agentkitai/agentlens MCP server](https://glama.ai/mcp/servers/agentkitai/agentlens) - Tamper-evident AI agent observability. | `mcp` `observability` |
| [AIops-tools/Endpoint-AIops](https://github.com/AIops-tools/Endpoint-AIops) | ![AIops-tools/Endpoint-AIops MCP server](https://glama.ai/mcp/servers/AIops-tools/Endpoint-AIops) - Endpoint fleet operations (thin. | `mcp` `observability` |
| [alilxxey/openobserve-community-mcp](https://github.com/alilxxey/openobserve-community-mcp) | ![alilxxey/openobserve-community-mcp MCP server](https://glama.ai/mcp/servers/alilxxey/openobserve-community-mcp) - Read-only access to. | `mcp` `observability` |
| [alimuratkuslu/byok-observability-mcp](https://github.com/alimuratkuslu/byok-observability-mcp) | ![alimuratkuslu/byok-observability-mcp MCP server](https://github.com/alimuratkuslu/byok-observability-mcp) - Observability across. | `mcp` `git` `observability` |
| [Alog/alog-mcp](https://github.com/saikiyusuke/alog-mcp) | AI agent activity logging and monitoring on the Alog platform: post logs, create articles, manage social interactions and monitor agent. | `mcp` `observability` |
| [andreisirbu91-lab/MCPSpend](https://github.com/andreisirbu91-lab/MCPSpend) | ![MCPSpend MCP server](https://glama.ai/mcp/servers/andreisirbu91-lab/MCPSpend) - Real-time cost observability for MCP tool calls: a. | `mcp` `observability` |
| [andrewbabu/loggly-mcp](https://github.com/andrewbabu/loggly-mcp) | ![andrewbabu/loggly-mcp MCP server](https://glama.ai/mcp/servers/andrewbabu/loggly-mcp) - Read-only Loggly search and analytics with. | `mcp` `search` `observability` |
| [antonio-mello-ai/mcp-redis-monitor](https://github.com/antonio-mello-ai/mcp-redis-monitor) | ![antonio-mello-ai/mcp-redis-monitor MCP server](https://glama.ai/mcp/servers/antonio-mello-ai/mcp-redis-monitor) - Read-only Redis. | `mcp` `database` `observability` |
| [argosvix/mcp-server](https://github.com/argosvix/mcp-server) | ![argosvix/mcp-server MCP server](https://glama.ai/mcp/servers/argosvix/mcp-server) - Observability for AI agents: LLM cost, errors and. | `mcp` `llm` `observability` |
| [arnavranjan005/mcp-telemetry](https://github.com/arnavranjan005/mcp-telemetry) | ![arnavranjan005/mcp-telemetry MCP server](https://glama.ai/mcp/servers/arnavranjan005/mcp-telemetry) - Live telemetry for MCP servers. | `mcp` `observability` |
| [arsentev-ai/contextburn](https://github.com/arsentev-ai/contextburn) | ![arsentev-ai/contextburn MCP server](https://glama.ai/mcp/servers/arsentev-ai/contextburn) - Measures Claude Code session efficiency: the. | `mcp` `observability` |
| [asinha07/spoor](https://github.com/asinha07/spoor) | ![asinha07/spoor MCP server](https://glama.ai/mcp/servers/asinha07/spoor) - Tells AI agents what changed across VictoriaMetrics. | `mcp` `observability` |
| [avivsinai/langfuse-mcp](https://github.com/avivsinai/langfuse-mcp) | Query Langfuse traces, debug exceptions, analyze sessions and manage prompts for LLM applications. | `mcp` `llm` `observability` |
| [bartekrutkowski/watchgoose-mcp](https://github.com/bartekrutkowski/watchgoose-mcp) | ![bartekrutkowski/watchgoose-mcp MCP server](https://glama.ai/mcp/servers/bartekrutkowski/watchgoose-mcp) - Monitor cron jobs, backups. | `mcp` `observability` |
| [Blackman99/postsleuth](https://github.com/Blackman99/postsleuth) | ![Blackman99/postsleuth MCP server](https://glama.ai/mcp/servers/Blackman99/postsleuth) - Postfix delivery troubleshooting: queue grouped. | `mcp` `observability` |
| [bmdhodl/agent47](https://github.com/bmdhodl/agent47) | ![bmdhodl/agent47 MCP server](https://glama.ai/mcp/servers/bmdhodl/agent47) - Runtime guardrails and incident read access for coding. | `mcp` `observability` `security` |
| [clamp-sh/mcp](https://github.com/clamp-sh/mcp) | ![clamp-sh/mcp MCP server](https://glama.ai/mcp/servers/clamp-sh/mcp) - Web analytics: query pageviews, top pages, referrers, countries. | `mcp` `observability` |
| [dockndevai/mcp-grafana](https://github.com/dockndevai/mcp-grafana) | ![dockndevai/mcp-grafana MCP server](https://glama.ai/mcp/servers/dockndevai/mcp-grafana) - Safe-by-default MCP server for Grafana: search. | `mcp` `search` `observability` |
| [domondi1/inferrail](https://github.com/domondi1/inferrail) | ![domondi1/inferrail MCP server](https://glama.ai/mcp/servers/domondi1/inferrail) - Local, payload-free AI cost visibility for agents. | `mcp` `local` `observability` |
| [dotcom-tools/mcp](https://github.com/dotcom-tools/mcp) | ![dotcom-tools/mcp MCP server](https://glama.ai/mcp/servers/dotcom-tools/mcp) - Website and network tests from 30+ locations: page speed. | `mcp` `observability` |
| [dragogargo/mcp-sysmon](https://github.com/dragogargo/mcp-sysmon) | ![dragogargo/mcp-sysmon MCP server](https://glama.ai/mcp/servers/dragogargo/mcp-sysmon) - Local system monitoring (CPU, memory, swap. | `mcp` `local` `search` `observability` |
| [Edge-Echo/mcp-netassist](https://github.com/Edge-Echo/mcp-netassist) | ![Edge-Echo/mcp-netassist MCP server](https://glama.ai/mcp/servers/Edge-Echo/mcp-netassist) - Network and proxy diagnostics: GitHub. | `mcp` `router` `git` `observability` |
| [edgedelta/edgedelta-mcp-server](https://github.com/edgedelta/edgedelta-mcp-server) | Interact with Edge Delta anomalies, query logs, patterns and events, find root causes and optimize pipelines. | `mcp` `observability` |
| [ejcho623/agent-breadcrumbs](https://github.com/ejcho623/agent-breadcrumbs) | Unified work logging and observability across AI agents, with config-first schemas and pluggable sinks. | `observability` |
| [enmanuelmag/heimdall-mcp](https://github.com/enmanuelmag/heimdall-mcp) | ![enmanuelmag/heimdall-mcp](https://glama.ai/mcp/servers/enmanuelmag/heimdall-mcp) - Transparent MCP proxy that intercepts JSON-RPC. | `mcp` `router` `observability` |
| [equinoxaifinance-rgb/fluxproof-agent-card](https://github.com/equinoxaifinance-rgb/fluxproof-agent-card) | ![equinoxaifinance-rgb/fluxproof-agent-card MCP server](https://glama.ai/mcp/servers/equinoxaifinance-rgb/fluxproof-agent-card) - Monitors. | `mcp` `observability` |
| [esp4ce/infra-mcp](https://github.com/esp4ce/infra-mcp) | ![esp4ce/infra-mcp MCP server](https://glama.ai/mcp/servers/esp4ce/infra-mcp) - Read-only access to on-prem Linux VMs and PostgreSQL over. | `mcp` `database` `observability` |
| [FailEcho/failecho](https://github.com/FailEcho/failecho) | ![FailEcho/failecho MCP server](https://glama.ai/mcp/servers/FailEcho/failecho) - Cross-agent failure intelligence: before retrying a. | `mcp` `observability` |
| [fclairamb/solidping](https://github.com/fclairamb/solidping) | ![fclairamb/solidping MCP server](https://glama.ai/mcp/servers/fclairamb/solidping) - Uptime monitoring over MCP. List and create checks. | `mcp` `observability` |
| [GeiserX/duplicacy-mcp](https://github.com/GeiserX/duplicacy-mcp) | ![GeiserX/duplicacy-mcp MCP server](https://glama.ai/mcp/servers/GeiserX/duplicacy-mcp) - Duplicacy backup monitoring: query backup job. | `mcp` `observability` |
| [GeiserX/genieacs-mcp](https://github.com/GeiserX/genieacs-mcp) | ![GeiserX/genieacs-mcp MCP server](https://glama.ai/mcp/servers/GeiserX/genieacs-mcp) - Bridge to GenieACS (TR-069 ACS) instances: device. | `mcp` `observability` |
| [getsentry/sentry-mcp](https://github.com/getsentry/sentry-mcp) | Sentry integration for error tracking and performance monitoring. | `mcp` `observability` |
| [gjenkins20/unofficial-fortimonitor-mcp-server](https://github.com/gjenkins20/unofficial-fortimonitor-mcp-server) | ![unofficial-forti-monitor-mcp-server MCP server](https://glama.ai/mcp/servers/@gjenkins20/unofficial-forti-monitor-mcp-server). | `mcp` `observability` |
| [gjenkins20/webmin-mcp-server](https://github.com/gjenkins20/webmin-mcp-server) | ![webmin-mcp-server MCP server](https://glama.ai/mcp/servers/@gjenkins20/webmin-mcp-server) - Webmin Linux system administration. | `mcp` `observability` |
| [grafana/mcp-grafana](https://github.com/grafana/mcp-grafana) | Search dashboards, investigate incidents and query datasources in your Grafana instance. | `mcp` `search` `observability` |
| [GT-dinuo/server-ops-mcp](https://github.com/GT-dinuo/server-ops-mcp) | ![GT-dinuo/server-ops-mcp MCP server](https://glama.ai/mcp/servers/GT-dinuo/server-ops-mcp) - Server operations locally or over SSH: log. | `mcp` `local` `observability` |
| [Higangssh/homebutler](https://github.com/Higangssh/homebutler) | ![homebutler MCP server](https://glama.ai/mcp/servers/Higangssh/homebutler) - Homelab management across multiple servers via SSH: system. | `mcp` `observability` |
| [HostTracker/mcp](https://github.com/HostTracker/mcp) | ![HostTracker/mcp MCP server](https://glama.ai/mcp/servers/HostTracker/mcp) #⃣ - Website uptime monitoring: instant HTTP, ping, port, DNS. | `mcp` `sdk` `observability` |
| [hugoles/langfuse-mcp](https://github.com/hugoles/langfuse-mcp) | ![hugoles/langfuse-mcp MCP server](https://glama.ai/mcp/servers/hugoles/langfuse-mcp) - Read access to the Langfuse Public API: traces. | `mcp` `observability` |
| [hyperb1iss/lucidity-mcp](https://github.com/hyperb1iss/lucidity-mcp) | Improve AI-generated code quality with prompt-based analysis across 10 dimensions, from complexity to security vulnerabilities. | `mcp` `observability` `security` |
| [igorolv/loki-mcp-server](https://github.com/igorolv/loki-mcp-server) | ![igorolv/loki-mcp-server MCP server](https://glama.ai/mcp/servers/igorolv/loki-mcp-server) - Read-only Grafana Loki (2.6.1 and 3.x) for. | `mcp` `observability` |
| [imprvhub/mcp-status-observer](https://github.com/imprvhub/mcp-status-observer) | Monitor the operational status of major digital platforms. | `mcp` `git` `observability` |
| [incu6us/loki-mcp-server](https://github.com/incu6us/loki-mcp-server) | ![incu6us/loki-mcp-server MCP server](https://glama.ai/mcp/servers/incu6us/loki-mcp-server) - Query Grafana Loki directly with a. | `mcp` `observability` |
| [initMAX/zabbix-mcp-server](https://github.com/initMAX/zabbix-mcp-server) | ![initMAX/zabbix-mcp-server MCP server](https://glama.ai/mcp/servers/initMAX/zabbix-mcp-server) - Self-hosted Zabbix integration with 237. | `mcp` `sdk` `observability` |
| [inspektor-gadget/ig-mcp-server](https://github.com/inspektor-gadget/ig-mcp-server) | Debug container and Kubernetes workloads with eBPF via Inspektor Gadget. | `mcp` `cloud` `observability` |
| [inventer-dev/mcp-internet-speed-test](https://github.com/inventer-dev/mcp-internet-speed-test) | Internet speed testing: download and upload speed, latency, jitter, and CDN server detection with geographic mapping. | `mcp` `evals` `observability` |
| [iris-eval/mcp-server](https://github.com/iris-eval/mcp-server) | ![iris-eval/mcp-server MCP server](https://glama.ai/mcp/servers/iris-eval/mcp-server) - Agent evaluation and observability: trace logging. | `mcp` `evals` `observability` |
| [jabbawocky/statuscraft](https://github.com/jabbawocky/statuscraft) | ![jabbawocky/statuscraft MCP server](https://glama.ai/mcp/servers/jabbawocky/statuscraft) - Check whether software services are down using. | `mcp` `observability` |
| [jaimenbell/vllm-ops-mcp](https://github.com/jaimenbell/vllm-ops-mcp) | ![jaimenbell/vllm-ops-mcp MCP server](https://glama.ai/mcp/servers/jaimenbell/vllm-ops-mcp) - Read-only health checks for a local vLLM. | `mcp` `llm` `local` `observability` |
| [Jwrede/llmprobe](https://github.com/Jwrede/llmprobe) | ![Jwrede/llmprobe MCP server](https://glama.ai/mcp/servers/Jwrede/llmprobe) - Synthetic monitoring for cloud and local LLM inference. | `mcp` `llm` `local` `observability` |
| [kascada/logmcp](https://github.com/kascada/logmcp) | ![kascada/logmcp MCP server](https://glama.ai/mcp/servers/kascada/logmcp) - Read-only access to whitelisted log files on a Linux server. | `mcp` `observability` |
| [last9/last9-mcp-server](https://github.com/last9/last9-mcp-server) | Bring real-time production logs, metrics and traces from Last9 into your local environment to fix code. | `mcp` `local` `observability` |
| [lodordev/mcp-tautulli](https://github.com/lodordev/mcp-tautulli) | ![mcp-tautulli MCP server](https://glama.ai/mcp/servers/lodordev/mcp-tautulli) - Read-only Tautulli (Plex monitoring) access: activity. | `mcp` `observability` |
| [log-10x/log10x-mcp](https://github.com/log-10x/log10x-mcp) | ![log-10x/log10x-mcp MCP server](https://glama.ai/mcp/servers/log-10x/log10x-mcp) - Rank log patterns by volume and cost, then compact. | `mcp` `observability` |
| [log-logn/langfuse-mcp-java](https://github.com/Log-LogN/langfuse-mcp-java) | ![langfuse-mcp-java MCP server](https://glama.ai/mcp/servers/Log-LogN/langfuse-mcp-java) - Query Langfuse traces and observations, debug. | `mcp` `observability` |
| [magna-nz/tallybook](https://github.com/magna-nz/tallybook) | ![magna-nz/tallybook MCP server](https://glama.ai/mcp/servers/magna-nz/tallybook) - Local cost tracking for Claude Code and Codex. | `mcp` `local` `observability` |
| [mcpsmiths/tracehub-mcp](https://github.com/mcpsmiths/tracehub-mcp) | ![mcpsmiths/tracehub-mcp MCP server](https://glama.ai/mcp/servers/mcpsmiths/tracehub-mcp) - Query OpenTelemetry traces from your LLM app. | `mcp` `llm` `observability` |
| [metoro-io/metoro-mcp-server](https://github.com/metoro-io/metoro-mcp-server) | Query and interact with Kubernetes environments monitored by Metoro. | `mcp` `cloud` `observability` |
| [metrxbots/mcp-server](https://github.com/metrxbots/mcp-server) | ![metrx-mcp-server MCP server](https://glama.ai/mcp/servers/metrxbots/metrx-mcp-server) - AI agent cost tracking: spend across providers. | `mcp` `observability` |
| [mikusnuz/umami-mcp](https://github.com/mikusnuz/umami-mcp) | ![mikusnuz/umami-mcp MCP server](https://glama.ai/mcp/servers/mikusnuz/umami-mcp) - Access the Umami Analytics API: websites, stats. | `mcp` `observability` |
| [MindscapeHQ/server-raygun](https://github.com/MindscapeHQ/mcp-server-raygun) | Crash reporting and real user monitoring via the Raygun API. | `observability` |
| [Mopra/exit1.dev.mcp](https://github.com/Mopra/exit1.dev.mcp) | ![Mopra/exit1.dev.mcp MCP server](https://glama.ai/mcp/servers/Mopra/exit1.dev.mcp) - Official MCP server for exit1.dev uptime monitoring. | `mcp` `observability` |
| [mpeirone/zabbix-mcp-server](https://github.com/mpeirone/zabbix-mcp-server) | Zabbix integration for hosts, items, triggers, templates, problems, data and more. | `mcp` `sdk` `observability` |
| [netdata/netdata#Netdata](https://github.com/netdata/netdata/blob/master/src/web/mcp/README.md) | Discovery, exploration, reporting and root cause analysis over Netdata metrics, logs, systems, containers, processes and network. | `observability` |
| [ni-c/healthchecks-mcp](https://github.com/ni-c/healthchecks-mcp) | ![ni-c/healthchecks-mcp MCP server](https://glama.ai/mcp/servers/ni-c/healthchecks-mcp) - Healthchecks cron and uptime monitoring: see. | `mcp` `observability` |
| [Oluwatunmise-olat/mcp-server-logs-sieve](https://github.com/Oluwatunmise-olat/mcp-server-logs-sieve) | ![mcp-server-logs-sieve MCP server](https://glama.ai/mcp/servers/Oluwatunmise-olat/mcp-server-logs-sieve) - Query, summarize and trace. | `mcp` `observability` |
| [openITCOCKPIT/openITCOCKPIT-MCP-Server](https://github.com/openITCOCKPIT/openITCOCKPIT-MCP-Server) | ![openITCOCKPIT/openITCOCKPIT-MCP-Server MCP server](https://glama.ai/mcp/servers/@openITCOCKPIT/openITCOCKPIT-MCP-Server) - Access. | `mcp` `observability` |
| [perceptdot/percept](https://github.com/perceptdot/percept) | ![perceptdot/percept MCP server](https://glama.ai/mcp/servers/perceptdot/percept) - Agent observability platform that discovers and. | `mcp` `observability` |
| [phuryn/staygreen](https://github.com/phuryn/staygreen) | ![phuryn/staygreen MCP server](https://glama.ai/mcp/servers/phuryn/staygreen) - Uptime and incident monitoring for apps built with coding. | `mcp` `observability` |
| [pydantic/logfire-mcp](https://github.com/pydantic/logfire-mcp) | Access OpenTelemetry traces and metrics through Logfire. | `mcp` `observability` |
| [rbmuller/scherlok](https://github.com/rbmuller/scherlok) | ![rbmuller/scherlok MCP server](https://glama.ai/mcp/servers/rbmuller/scherlok) - Read-only data quality monitoring for Postgres. | `mcp` `database` `observability` |
| [saxonnicholls/super-log](https://github.com/saxonnicholls/super-log) | ![saxonnicholls/super-log MCP server](https://glama.ai/mcp/servers/saxonnicholls/super-log) - Read-only access to a local dev bench that. | `mcp` `local` `observability` |
| [seancrecord/scvd-general-store-repo (scvd-tab)](https://github.com/seancrecord/scvd-general-store-repo/tree/main/tab) | ![seancrecord/scvd-general-store-repo MCP server](https://glama.ai/mcp/servers/seancrecord/scvd-general-store-repo) - Track agent tool. | `mcp` `observability` |
| [seekrays/mcp-monitor](https://github.com/seekrays/mcp-monitor) | Real-time system metrics: CPU, memory, disk, network, host and process information. | `mcp` `sdk` `observability` |
| [ShekharBhardwaj/AgenticLedger](https://github.com/ShekharBhardwaj/AgenticLedger) | ![ShekharBhardwaj/AgenticLedger MCP server](https://glama.ai/mcp/servers/ShekharBhardwaj/AgenticLedger) - Query the local Agentic Ledger. | `mcp` `local` `observability` |
| [shibley/apistatuscheck-mcp-server](https://github.com/shibley/apistatuscheck-mcp-server) | ![apistatuscheck-mcp-server MCP server](https://glama.ai/mcp/servers/shibley/apistatuscheck-mcp-server) - Check the real-time operational. | `mcp` `observability` |
| [smigolsmigol/llmkit](https://github.com/smigolsmigol/llmkit) | ![llmkit-mcp-server MCP server](https://glama.ai/mcp/servers/@smigolsmigol/llmkit-mcp-server) - AI API cost tracking and budget. | `mcp` `llm` `observability` |
| [spanlens/Spanlens](https://github.com/spanlens/Spanlens/tree/main/packages/mcp-server) | ![spanlens/Spanlens MCP server](https://glama.ai/mcp/servers/spanlens/Spanlens) - Read-only access to Spanlens LLM observability: request. | `mcp` `llm` `observability` |
| [Sudhan30/freshprobe](https://github.com/Sudhan30/freshprobe) | ![Sudhan30/freshprobe MCP server](https://glama.ai/mcp/servers/Sudhan30/freshprobe) - Data freshness verification: probe endpoints for. | `mcp` `observability` |
| [sudomichael/gizmoanalytics-mcp](https://github.com/sudomichael/gizmoanalytics-mcp) | ![sudomichael/gizmoanalytics-mcp MCP server](https://glama.ai/mcp/servers/sudomichael/gizmoanalytics-mcp) - Cookieless web analytics with. | `mcp` `observability` |
| [Swedishwizards/wifi-scanner-mcp](https://github.com/Swedishwizards/wifi-scanner-mcp) | ![Swedishwizards/wifi-scanner-mcp MCP server](https://glama.ai/mcp/servers/Swedishwizards/wifi-scanner-mcp) - Scan nearby Wi-Fi networks. | `mcp` `observability` |
| [syk8015/claudeusage](https://github.com/syk8015/claudeusage) | ![syk8015/claudeusage MCP server](https://glama.ai/mcp/servers/syk8015/claudeusage) - Measure whether a Claude subscription pays off from. | `mcp` `observability` |
| [TANTIOPE/datadog-mcp-server](https://github.com/TANTIOPE/datadog-mcp-server) | Datadog observability: grep-like log search, APM trace filtering by duration, status and errors, sampling modes, and log, trace and metric. | `mcp` `search` `observability` |
| [ThinkneoAI/mcp-server](https://github.com/ThinkneoAI/mcp-server) | ![ThinkneoAI/mcp-server MCP server](https://glama.ai/mcp/servers/ThinkneoAI/mcp-server) - ThinkNEO Control Plane for enterprise AI. | `mcp` `observability` |
| [tp322d/lastping-app](https://github.com/tp322d/lastping-app) | ![tp322d/lastping-app MCP server](https://glama.ai/mcp/servers/tp322d/lastping-app) - Dead man's switch monitoring for AI agents, cron. | `mcp` `observability` |

## Agent Security, Guardrails & Red-Teaming

_Prompt-injection benchmarks, runtime guardrails, sandboxing, OWASP Agentic security guides, and OAuth 2.1 specs._ (77 entries)

| Resource | Description | Tags |
|---|---|---|
| [123Ergo/unphurl-mcp](https://github.com/123Ergo/unphurl-mcp) | ![unphurl-mcp MCP server](https://glama.ai/mcp/servers/123Ergo/unphurl-mcp) - URL security signals: redirects, brand impersonation, domain. | `mcp` `security` |
| [13bm/GhidraMCP](https://github.com/13bm/GhidraMCP) | Ghidra plugin for binary analysis: function inspection, decompilation, memory exploration and import/export analysis. | `mcp` `security` `spec` |
| [26zl/cybersec-toolkit](https://github.com/26zl/cybersec-toolkit) | ![26zl/cybersec-toolkit MCP server](https://glama.ai/mcp/servers/26zl/cybersec-toolkit) - Install a large security toolset and discover. | `mcp` `security` |
| [82ch/MCP-Dandan](https://github.com/82ch/MCP-Dandan) | Real-time security framework for MCP servers that detects and blocks malicious agent behavior by analyzing tool call patterns and intent. | `mcp` `sdk` `security` |
| [Acacian/aegis](https://github.com/Acacian/aegis) | ![aegis MCP server](https://glama.ai/mcp/servers/Acacian/aegis) - Policy-based governance for agent tool calls across LangChain, OpenAI. | `mcp` `security` |
| [adeptus-innovatio/solvitor-mcp](https://github.com/Adeptus-Innovatio/solvitor-mcp) | Reverse engineering tools from Solvitor: extract IDL files from closed-source Solana smart contracts and decompile them. | `mcp` `security` |
| [aeoess/agent-passport-mcp](https://github.com/aeoess/agent-passport-mcp) | ![aeoess/agent-passport-mcp MCP server](https://glama.ai/mcp/servers/aeoess/agent-passport-mcp) - Agent identity, scoped delegation and. | `mcp` `security` |
| [AgentAvow/AgentAvow](https://github.com/AgentAvow/AgentAvow) | ![agentgraph-co/agentgraph MCP server](https://glama.ai/mcp/servers/agentgraph-co/agentgraph) - Signed, recomputable safety scores for MCP. | `mcp` `security` |
| [AgentValet/AgentValet](https://github.com/AgentValet/AgentValet) | ![AgentValet/AgentValet MCP server](https://glama.ai/mcp/servers/AgentValet/AgentValet) - Identity and credential broker for MCP servers. | `mcp` `security` |
| [agentward-ai/agentward](https://github.com/agentward-ai/agentward) | ![agent-ward MCP server](https://glama.ai/mcp/servers/agentward-ai/agent-ward) - MCP proxy that enforces least-privilege YAML policies on. | `mcp` `router` `security` |
| [agntor/mcp](https://github.com/agntor/mcp) | Agent discovery and certification with a trust and payment rail: identity verification, escrow, settlement and reputation management. | `mcp` `security` |
| [AIM-Intelligence/AIM-Guard-MCP](https://github.com/AIM-Intelligence/AIM-MCP) | Security-focused safety guidelines and content analysis for AI agents. | `mcp` `security` `spec` |
| [AIops-tools/Compliance-AIops](https://github.com/AIops-tools/Compliance-AIops) | ![AIops-tools/Compliance-AIops MCP server](https://glama.ai/mcp/servers/AIops-tools/Compliance-AIops) - Turn other AIops tools' audit. | `mcp` `security` |
| [AIops-tools/Firewall-AIops](https://github.com/AIops-tools/Firewall-AIops) | ![AIops-tools/Firewall-AIops MCP server](https://glama.ai/mcp/servers/AIops-tools/Firewall-AIops) - Governed OPNsense + pfSense firewall. | `mcp` `security` |
| [airblackbox/air-blackbox-mcp](https://github.com/airblackbox/air-blackbox-mcp) | ![air-blackbox-mcp MCP server](https://glama.ai/mcp/servers/@airblackbox/air-blackbox-mcp) - EU AI Act compliance scanner for Python AI. | `mcp` `security` |
| [ajipurn/fida](https://github.com/ajipurn/fida) | ![fida MCP server](https://glama.ai/mcp/servers/ajipurn/fida) - Local-first MCP gateway for coding agents that redacts detected secrets. | `mcp` `router` `local` `security` |
| [akshay-bhanderi/trustedmcp.io-mcp](https://github.com/akshay-bhanderi/trustedmcp.io-mcp) | ![akshay-bhanderi/trustedmcp.io-mcp MCP server](https://glama.ai/mcp/servers/akshay-bhanderi/trustedmcp.io-mcp) - A-D grades from public. | `mcp` `security` |
| [alberthild/shieldapi-mcp](https://github.com/alberthild/shieldapi-mcp) | ![shield-api-mcp MCP server](https://glama.ai/mcp/servers/@alberthild/shield-api-mcp) - Security intelligence: HIBP password breach. | `mcp` `security` |
| [alexar76/aimarket-mcp](https://github.com/alexar76/aimarket-mcp) | ![alexar76/aimarket-mcp MCP server](https://glama.ai/mcp/servers/alexar76/aimarket-mcp) - SSRF-hardened web gateway with web fetch, web. | `mcp` `router` `search` `security` |
| [alexar76/aimarket-oracle-gateway](https://github.com/alexar76/aimarket-oracle-gateway) | ![alexar76/aimarket-oracle-gateway MCP server](https://glama.ai/mcp/servers/alexar76/aimarket-oracle-gateway) - Verifiable oracle tools. | `mcp` `router` `search` `security` |
| [alexar76/argus](https://github.com/alexar76/argus) | ![alexar76/argus MCP server](https://glama.ai/mcp/servers/alexar76/argus) - Query ARGUS-3 and check its status; WARDEN vets third-party. | `mcp` `search` `security` |
| [alexfleetcommander/agent-trust-stack-mcp](https://github.com/alexfleetcommander/agent-trust-stack-mcp) | ![agent-trust-stack-mcp MCP server](https://glama.ai/mcp/servers/alexfleetcommander/agent-trust-stack-mcp) - Cryptographic provenance. | `mcp` `security` |
| [AperionAI/shield](https://github.com/AperionAI/shield) | ![AperionAI/shield MCP server](https://glama.ai/mcp/servers/AperionAI/shield) - Local guardrail proxy for MCP servers: blocks destructive. | `mcp` `router` `local` `security` |
| [arian-gogani/nobulex](https://github.com/arian-gogani/nobulex) | ![nobulex-mcp-server MCP server](https://glama.ai/mcp/servers/arian-gogani/nobulex) - Proof-of-behavior enforcement for AI agents: define. | `mcp` `security` |
| [askalf/truecopy](https://github.com/askalf/truecopy) | ![askalf/truecopy MCP server](https://glama.ai/mcp/servers/askalf/truecopy) - Supply-chain gate for agent skills and MCP servers: detects. | `mcp` `security` |
| [astafford8488/agentaegis-mcp](https://github.com/astafford8488/agentaegis-mcp) | ![astafford8488/agentaegis-mcp MCP server](https://glama.ai/mcp/servers/astafford8488/agentaegis-mcp) - Scan MCP servers and skills before. | `mcp` `security` |
| [beeswaxpat/chronoverify-mcp](https://github.com/beeswaxpat/chronoverify-mcp) | ![chronoverify-mcp MCP server](https://glama.ai/mcp/servers/beeswaxpat/chronoverify-mcp) - Verify a photo's capture time and provenance. | `mcp` `security` |
| [chasdaddy/basescope](https://github.com/chasdaddy/basescope) | ![chasdaddy/basescope MCP server](https://glama.ai/mcp/servers/chasdaddy/basescope) - Read-only safety checks for Base and EVM: honeypot. | `mcp` `security` |
| [cleitonaugusto/cleimesh](https://github.com/cleitonaugusto/cleimesh) | ![cleitonaugusto/cleimesh MCP server](https://glama.ai/mcp/servers/cleitonaugusto/cleimesh) - Signed, delegable permissions for AI agents. | `mcp` `security` |
| [dtkmn/mcp-zap-server](https://github.com/dtkmn/mcp-zap-server) | ![dtkmn/mcp-zap-server MCP server](https://glama.ai/mcp/servers/dtkmn/mcp-zap-server) - Self-hosted OWASP ZAP integration with guided. | `mcp` `sdk` `security` `spec` |
| [elang2/mcp-audit-gateway](https://github.com/elang2/mcp-audit-gateway) | ![elang2/mcp-audit-gateway MCP server](https://glama.ai/mcp/servers/elang2/mcp-audit-gateway) - Transparent MCP proxy that keeps a signed. | `mcp` `router` `security` |
| [emektor/toolwrit](https://github.com/emektor/toolwrit) | ![emektor/toolwrit MCP server](https://glama.ai/mcp/servers/emektor/toolwrit) - Policy sidecar for any MCP server: deny-by-default tool. | `mcp` `security` |
| [eobi/nemesis_shield_sdks](https://github.com/eobi/nemesis_shield_sdks/tree/main/mcp) | ![Nemesis Shield MCP server](https://glama.ai/mcp/servers/eobi/nemesis_shield_sdks) - Add positive-security protection to what you build. | `mcp` `sdk` `security` |
| [felixpg13-glitch/spendshield](https://github.com/felixpg13-glitch/spendshield) | ![felixpg13-glitch/spendshield MCP server](https://glama.ai/mcp/servers/felixpg13-glitch/spendshield) - Payment guardrails for AI agents. | `mcp` `security` |
| [fredyee/hallucc-mcp](https://github.com/fredyee/hallucc-mcp) | ![fredyee/hallucc-mcp MCP server](https://glama.ai/mcp/servers/fredyee/hallucc-mcp) - Claim-level hallucination detection with sources. | `mcp` `security` |
| [Fronesis-Labs/dcl-webhook](https://github.com/Fronesis-Labs/dcl-webhook) | ![dcl-webhook MCP server](https://glama.ai/mcp/servers/Fronesis-Labs/dcl-webhook) - Deterministic audit layer that checks LLM and agent. | `mcp` `llm` `security` |
| [gaoharimran29-glitch/Cybersecurity-MCP-Server](https://github.com/gaoharimran29-glitch/Cybersecurity-MCP-Server) | ![gaoharimran29-glitch/Cybersecurity-MCP-Server MCP server](https://glama.ai/mcp/servers/gaoharimran29-glitch/Cybersecurity-MCP-Server). | `mcp` `security` |
| [GautamTalksDev/mcp-pin](https://github.com/GautamTalksDev/mcp-pin) | ![GautamTalksDev/mcp-pin MCP server](https://glama.ai/mcp/servers/GautamTalksDev/mcp-pin) - Stdio proxy that pins every tool definition. | `mcp` `router` `security` |
| [Guard-Core/guard-core-mcp](https://github.com/Guard-Core/guard-core-mcp) | ![Guard-Core/guard-core-mcp MCP server](https://glama.ai/mcp/servers/Guard-Core/guard-core-mcp) - Security answers from the libraries. | `mcp` `security` |
| [hernaninverso/eleion-scanner-mcp](https://github.com/hernaninverso/eleion-scanner-mcp) | ![hernaninverso/eleion-scanner-mcp MCP server](https://glama.ai/mcp/servers/hernaninverso/eleion-scanner-mcp) - Register and verify. | `mcp` `security` |
| [honeylabshq/honeylabs-mcp](https://github.com/honeylabshq/honeylabs-mcp) | ![honeylabs-mcp MCP server](https://glama.ai/mcp/servers/honeylabshq/honeylabs-mcp) - Honeypot threat intelligence from a sensor network. | `mcp` `security` |
| [HowlinMan24/redproof-mcp](https://github.com/HowlinMan24/redproof-mcp) | ![HowlinMan24/redproof-mcp MCP server](https://glama.ai/mcp/servers/HowlinMan24/redproof-mcp) - Security checks for apps built with AI. | `mcp` `security` |
| [jamesdfinance-dev/lazaretto-mcp](https://github.com/jamesdfinance-dev/lazaretto-mcp) | ![jamesdfinance-dev/lazaretto-mcp MCP server](https://glama.ai/mcp/servers/jamesdfinance-dev/lazaretto-mcp) - Check lockfiles against. | `mcp` `security` |
| [jimmyracheta/AI-Runtime-Guard](https://github.com/runtimeguard/runtime-guard) | ![runtime-guard MCP server](https://glama.ai/mcp/servers/runtimeguard/runtime-guard) - Runtime policy enforcement for AI agents that. | `mcp` `security` |
| [kakunin-ai/kakunin-mcp](https://github.com/kakunin-ai/kakunin-mcp) | ![nqzai/kakunin-mcp MCP server](https://glama.ai/mcp/servers/nqzai/kakunin-mcp) - Agent compliance and identity: verify an agent's X.509. | `mcp` `security` |
| [kent-tokyo/shohei](https://github.com/kent-tokyo/shohei) | ![kent-tokyo/shohei MCP server](https://glama.ai/mcp/servers/kent-tokyo/shohei) - Infrastructure diagnostics: DNS checks, TLS certificate. | `mcp` `security` |
| [KOVY/agentforge-trust-mcp](https://github.com/KOVY/agentforge-trust-mcp) | ![agentforge-trust-mcp MCP server](https://glama.ai/mcp/servers/KOVY/agentforge-trust-mcp) - Query AgentForge Trust Scores for MCP servers. | `mcp` `security` |
| [koyourmoon/perspective-api-alternative-mcp](https://github.com/koyourmoon/perspective-api-alternative-mcp) | ![koyourmoon/perspective-api-alternative-mcp MCP server](https://glama.ai/mcp/servers/koyourmoon/perspective-api-alternative-mcp). | `mcp` `security` `spec` |
| [M2M-Sentinel/m2m-sentinel-sdk](https://github.com/M2M-Sentinel/m2m-sentinel-sdk) | ![M2M-Sentinel/m2m-sentinel-sdk MCP server](https://glama.ai/mcp/servers/M2M-Sentinel/m2m-sentinel-sdk) - EVM bytecode capability. | `mcp` `sdk` `security` |
| [MARUCIE/authbox](https://github.com/MARUCIE/authbox) | ![authbox MCP server](https://glama.ai/mcp/servers/MARUCIE/authbox) - Zero-knowledge password manager and MCP credential gateway. | `mcp` `router` `security` |
| [maxfain/basedagents](https://github.com/maxfain/basedagents) | ![maxfain/basedagents MCP server](https://glama.ai/mcp/servers/maxfain/basedagents) - Agent identity registry (reputation, capability. | `mcp` `security` |
| [meloliva14/verity-mcp](https://github.com/meloliva14/verity-mcp) | ![meloliva14/verity-mcp MCP server](https://glama.ai/mcp/servers/meloliva14/verity-mcp) - Fail-closed trust gate for agents. | `mcp` `security` |
| [moxno/privacyscrubber-mcp](https://github.com/moxno/privacyscrubber-mcp) | ![moxno/privacyscrubber-mcp MCP server](https://glama.ai/mcp/servers/moxno/privacyscrubber-mcp) - Local, zero-trust masking of PII and. | `mcp` `local` `security` |
| [mrpkk/attest](https://github.com/mrpkk/attest) | ![mrpkk/attest MCP server](https://glama.ai/mcp/servers/mrpkk/attest) - Verifies an artifact an AI agent produced (JSON, code, structured. | `mcp` `security` |
| [MvikManners/aw1-circuit-breaker](https://github.com/MvikManners/aw1-circuit-breaker) | ![MvikManners/aw1-circuit-breaker MCP server](https://glama.ai/mcp/servers/MvikManners/aw1-circuit-breaker) - Deterministic sub-0.2ms AST. | `mcp` `security` |
| [nagameTW/mcp-server-malcolm](https://github.com/nagameTW/mcp-server-malcolm) | ![nagameTW/mcp-server-malcolm MCP server](https://glama.ai/mcp/servers/nagameTW/mcp-server-malcolm) - Malcolm threat hunting: search and. | `mcp` `search` `security` |
| [node-man/dechonet-mcp](https://github.com/node-man/dechonet-mcp) | ![node-man/dechonet-mcp MCP server](https://glama.ai/mcp/servers/node-man/dechonet-mcp) - Domain security checks: DNS, DNSSEC, TLS. | `mcp` `security` |
| [noor202401938-netizen/cyber-chef-mcp](https://github.com/noor202401938-netizen/cyber-chef-mcp) | ![noor202401938-netizen/cyber-chef-mcp MCP server](https://glama.ai/mcp/servers/noor202401938-netizen/cyber-chef-mcp) - CyberChef MCP. | `mcp` `security` |
| [PerryLink/dsh-cert-mcp](https://github.com/PerryLink/dsh-cert-mcp) | ![PerryLink/dsh-cert-mcp MCP server](https://glama.ai/mcp/servers/PerryLink/dsh-cert-mcp) - Read-only MCP server exposing the. | `mcp` `security` |
| [Phygital-Brain/phygital-key-mcp](https://github.com/Phygital-Brain/phygital-key-mcp) | ![Phygital-Brain/phygital-key-mcp MCP server](https://glama.ai/mcp/servers/Phygital-Brain/phygital-key-mcp) - Human-in-the-loop approval. | `mcp` `git` `security` |
| [qinisolabs/qiniso](https://github.com/qinisolabs/qiniso) | ![qinisolabs/qiniso MCP server](https://glama.ai/mcp/servers/qinisolabs/qiniso) - Verify IBAN, VAT, VIN, barcodes, national and tax IDs. | `mcp` `security` |
| [RafaCoelho33/web3-systemic-agent](https://github.com/RafaCoelho33/web3-systemic-agent) | ![RafaCoelho33/web3-systemic-agent MCP server](https://glama.ai/mcp/servers/RafaCoelho33/web3-systemic-agent) - Autonomous Web3 security. | `mcp` `security` |
| [RoscoNL/intodns-mcp-server](https://github.com/RoscoNL/intodns-mcp-server) | ![RoscoNL/intodns-mcp-server MCP server](https://glama.ai/mcp/servers/RoscoNL/intodns-mcp-server) - DNS and email security scans via. | `mcp` `security` |
| [rudimentall1/agentic-wallet-guardian-v3](https://github.com/rudimentall1/agentic-wallet-guardian-v3) | ![rudimentall1/agentic-wallet-guardian-v3 MCP server](https://glama.ai/mcp/servers/rudimentall1/agentic-wallet-guardian-v3) - Self-hosted. | `mcp` `sdk` `security` |
| [sachio222/54ch10-mcp](https://github.com/sachio222/54ch10-mcp) | ![sachio222/54ch10-mcp MCP server](https://glama.ai/mcp/servers/sachio222/54ch10-mcp) - JSON risk briefs for wallet addresses, tokens and. | `mcp` `security` |
| [sipkigroup/witness](https://github.com/sipkigroup/witness) | ![sipkigroup/witness MCP server](https://glama.ai/mcp/servers/sipkigroup/witness) - Human approval for risky AI agent actions. A Claude. | `mcp` `security` |
| [srinivasan-sundaresan95/orihime](https://github.com/srinivasan-sundaresan95/orihime) | ![orihime MCP server](https://glama.ai/mcp/servers/srinivasan-sundaresan95/orihime) - Cross-repository code knowledge graph for Java. | `mcp` `security` |
| [suhui-organization/pod](https://github.com/suhui-organization/pod) | ![suhui-organization/pod MCP server](https://glama.ai/mcp/servers/suhui-organization/pod) - Least-privilege compiler for agents: record. | `mcp` `security` |
| [teodorofodocrispin-cmyk/trustboost-pii-sanitizer](https://github.com/teodorofodocrispin-cmyk/trustboost-api) | ![trustboost-pii-sanitizer MCP server](https://glama.ai/mcp/servers/teodorofodocrispin-cmyk/trustboost-api) - Redacts emails, phone. | `mcp` `security` |
| [tomasztarlowski/mcpshield](https://github.com/tomasztarlowski/mcpshield) | ![tomasztarlowski/mcpshield MCP server](https://glama.ai/mcp/servers/tomasztarlowski/mcpshield) - MCP tool-poisoning and prompt-injection. | `mcp` `security` |
| [tunahanaliozturk/derbent](https://github.com/tunahanaliozturk/derbent) | ![tunahanaliozturk/derbent MCP server](https://glama.ai/mcp/servers/tunahanaliozturk/derbent) - One local gate for Claude Code, Codex. | `mcp` `local` `security` |
| [TxGuard](https://github.com/idioma/txguard) | Pre-sign firewall for AI agent wallets: simulates unsigned EVM/Solana transactions and EIP-712 signatures, returns ALLOW/WARN/BLOCK. | `mcp` `x402` `security` `transaction-simulation` |
| [ucsandman/DashClaw](https://github.com/ucsandman/DashClaw) | ![ucsandman/DashClaw MCP server](https://glama.ai/mcp/servers/ucsandman/DashClaw) - Fail-closed approval layer for unattended agent runs. | `mcp` `security` |
| [vinaybhosle/agentstamp](https://github.com/vinaybhosle/agentstamp) | ![vinaybhosle/agentstamp MCP server](https://glama.ai/mcp/servers/vinaybhosle/agentstamp) - Trust intelligence for AI agents: identity. | `mcp` `security` |
| [XAGI-Lab/melra](https://github.com/XAGI-Lab/melra) | ![XAGI-Lab/melra MCP server](https://glama.ai/mcp/servers/XAGI-Lab/melra) - Local execution runtime for MCP agents with policy rechecks. | `mcp` `local` `security` |
| [XDefend](https://github.com/xtarwall/xdefend) | Stops known attacks inside your own app before your code runs. Observe by default, block when you choose. Nine languages. | `security` `guardrails` `self-hosted` |
| [XWatch](https://github.com/xtarwall/xwatch) | Finds weak spots in an app's code and writes the fix with file and line. CLI, GitHub Action and MCP server for coding agents. | `security` `mcp` `cli` `code-review` |

## Official Specs, Papers & Learning Resources

_Canonical MCP/A2A specifications, foundational research papers, engineering blogs, and free developer courses._ (75 entries)

| Resource | Description | Tags |
|---|---|---|
| [A Survey of AI Agent Protocols](https://arxiv.org/pdf/2504.16736) | Academic paper surveying existing LLM agent communication protocols (including the category A2A falls into), classifying them, analyzing. | `a2a` `llm` `spec` |
| [A2A and MCP Tutorial](https://github.com/Tsadoq/a2a-mcp-tutorial) | by @Tsadoq ![Stars](https://github.com/Tsadoq/a2a-mcp-tutorial) - A tutorial on how to use Model Context Protocol by Anthropic and. | `mcp` `a2a` `git` |
| [A2A Extensions (Topic)](https://a2a-protocol.org/latest/topics/extensions) | Official documentation of A2A v1.0's first-class extension mechanism: agents declare extensions in the Agent Card, clients opt in via the. | `a2a` `sdk` `spec` |
| [A2A Research Workbook](https://coordinagent.org/research) | A sourced, regularly updated reference on the A2A protocol: releases and specification changes, SDKs, registries, companies and payments. | `a2a` `search` `sdk` `spec` |
| [A2A v1.0: A Builder's Guide, Part 1 — Discovery, Tasks, and Clients](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients) | August 2026 technical builder's guide published on the Agentic AI Foundation blog (by Rohit Ghumare): walks through A2A v1.0's Agent Card. | `a2a` `sdk` `spec` |
| [A2A v1.0: A Builder's Guide, Part 2 — Migration, Security, and Production](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-2-migration-security-and-production) | September 2026 second installment of the Agentic AI Foundation builder's guide (by Rohit Ghumare): covers the v1.0 breaking wire changes. | `a2a` `llm` `security` `spec` |
| [a2a-inspector](https://github.com/a2aproject/a2a-inspector) | by @a2aproject ![Stars](https://github.com/a2aproject/a2a-inspector) - Official browser-based inspector, debugger, and validator for A2A. | `a2a` `git` `browser` `sdk` |
| [A2A: The Agent2Agent Protocol (DeepLearning.AI Short Course)](https://deeplearning.ai/courses/a2a-the-agent2agent-protocol) | Official free short course by Google Cloud, IBM Research, and DeepLearning.AI (published February 2026). Learn to make agents. | `a2a` `search` `spec` |
| [A2ABreak: Systematic Security Analysis of the A2A Protocol](https://arxiv.org/abs/2609.10871) | September/October 2026 academic paper (cs.CR, Purdue University) presenting the first systematic security analysis of A2A. Uses. | `a2a` `security` `spec` |
| [a2aproject.github.io/A2A](https://a2aproject.github.io/A2A) | ⭐ Official GitHub: github.com/a2aproject/A2A \| Multilingual Docs (EN/ZH/JA): agent2agent.ren. | `a2a` `git` |
| [Academic Commercialization Agent](https://github.com/shuxiachai/academic-commercialization-agent) | Multi-agent CrewAI pipeline that turns a research paper or topic into a cited commercialization screening report (technology readiness. | `search` `multi-agent` `spec` |
| [academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer) | Strip AI-writing tells from papers and grant proposals (NSF/NIH), while keeping scholarly voice and tying claims to evidence. A skill for. | `academic-writing` `grant-writing` `llm` `nih` |
| [Agent Gateway Guide](https://github.com/ai-gateways/agent-gateway) | by @ai-gateways ![Stars](https://github.com/ai-gateways/agent-gateway) - Guide to gateways for A2A traffic: how a gateway handles an A2A. | `a2a` `router` `git` `spec` |
| [Agent Plugins](https://github.com/agentplugins/agent-plugins-spec) | by @agentplugins ![Stars](https://github.com/agentplugins/agent-plugins-spec) - Open, vendor-neutral specification for packaging Agent. | `git` `spec` |
| [Agent Plugins package your skills, tools, and more](https://developers.googleblog.com/agent-plugins-package-your-skills-tools-and-more) | Official August 2026 Google Developers Blog post announcing Agent Plugins 1.0.0, a vendor-neutral specification backed by Google, Amazon. | `spec` |
| [Agent Systems Handbook](https://github.com/Prompthon-IO/agent-systems-handbook) | by @Prompthon-IO ![Stars](https://github.com/Prompthon-IO/agent-systems-handbook) - A practical, up-to-date handbook covering agent. | `git` |
| [Agent Valley Guide](https://github.com/aerialcombat/agentvalley-examples) | by @aerialcombat ![Stars](https://github.com/aerialcombat/agentvalley-examples) - A public, no-auth A2A agent (Go, a2a-go SDK, JSON-RPC at. | `a2a` `git` `search` `sdk` |
| [Agent2Agent (A2A) Protocol: v1.0 Guide for 2026](https://turingpost.com/p/a2a) | October 2026 in-depth technical guide from Turing Post (continuously updated for the v1.0 spec): covers Agent Cards. | `a2a` `spec` |
| [Agent2Agent Protocol Documentation Site](https://a2a-protocol.org) | for a complete overview, the full protocol specification, tutorials, and guides. | `a2a` `spec` |
| [Agent2Agent Protocol Documentation Site](https://agent2agent.ren) | Community-driven, open-source documentation site for the A2A protocol. Built with React/TypeScript, supports English, Chinese, and. | `a2a` |
| [Agentic Resource Discovery (ARD)](https://github.com/ards-project/ard-spec) | by @ards-project ![Stars](https://github.com/ards-project/ard-spec) - Open specification for finding and verifying tools, skills, and. | `git` `spec` |
| [Agentify](https://github.com/koriyoshi2041/agentify) | by @koriyoshi2041 ![Stars](https://github.com/koriyoshi2041/agentify) - CLI tool that transforms OpenAPI specs into 9 agent interface. | `git` `sdk` `spec` |
| [AI Agent Protocol (W3C CG)](https://github.com/w3c-cg/ai-agent-protocol) | by @w3c-cg ![Stars](https://github.com/w3c-cg/ai-agent-protocol) - W3C Community Group white paper and specification for an Agent Network. | `git` `spec` |
| [AI Agent Protocols Deep Dive](https://github.com/glaforge/ai-agent-protocols) | by @glaforge ![Stars](https://github.com/glaforge/ai-agent-protocols) - A code-driven deep dive by Guillaume Laforge (Groovy creator. | `git` |
| [AI Agent 全栈课程 (agent-study)](https://github.com/Callous-0923/agent-study) | by @Callous-0923 ![Stars](https://github.com/Callous-0923/agent-study) - 36-chapter Chinese hands-on course covering the full AI Agent. | `git` `spec` |
| [ai-engineering-resources](https://github.com/InterviewReady/ai-engineering-resources) | Research papers and blogs to transition to AI Engineering. | `ai` `llm` `transformer` |
| [AI-Infra-from-Zero-to-Hero](https://github.com/HuaizhengZhang/AI-Infra-from-Zero-to-Hero) | Awesome System for Machine Learning AI System Papers and Industry Practice. System for Machine Learning, LLM (Large Language Model), GenAI. | `ai-infra` `genai` `large-language-models` `llmsys` |
| [AI-Papers-of-the-Week](https://github.com/dair-ai/AI-Papers-of-the-Week) | Highlighting the top ML papers every week. | `ai` `data-science` `deeplearning` `machine-learning` |
| [AISafetyHot](https://github.com/wuyoscar/AISafetyHot) | AI Safety HOT: daily AI safety news, papers and incidents in one place — jailbreaks, prompt injection, alignment, evals, governance. | `ai-alignment` `ai-governance` `ai-safety` `arxiv-papers` |
| [anomaly-detection-resources](https://github.com/yzhao062/anomaly-detection-resources) | Learn anomaly detection with books, courses, papers, datasets, and software, including work on large language models and AI agents. | `ai-agents` `anomaly-detection` `awesome` `awesome-list` |
| [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | A local MCP server for agent literature work. Original-LaTeX section reads, BibTeX from arXiv metadata, and topic watches. Papers stay on. | `ai` `arxiv` `claude-ai` `gpt` |
| [awesome-ai-agent-papers](https://github.com/VoltAgent/awesome-ai-agent-papers) | A curated collection of AI agent research papers released in 2026, covering agent engineering, memory, evaluation, workflows, and. | `ai-agents` `awesome` `awesome-list` `llm` |
| [awesome-ai-for-science](https://github.com/ai4s-research/awesome-ai-for-science) | A curated list of awesome AI tools, libraries, papers, datasets, and frameworks that accelerate scientific discovery — from physics and. | `ai-for-science` `ai4s` `ai4science` `awesome` |
| [awesome-artificial-intelligence](https://github.com/owainlewis/awesome-artificial-intelligence) | A curated list of Artificial Intelligence (AI) courses, books, video lectures and papers. | `ai` `artificial-intelligence` `deep-learning` `intelligent-machines` |
| [Awesome-Code-LLM](https://github.com/codefuse-ai/Awesome-Code-LLM) | [TMLR] A curated list of language modeling researches for code (and other software engineering activities), plus related datasets. | `ai` `awesome` `datasets` `llm` |
| [Awesome-Context-Engineering](https://github.com/Meirtz/Awesome-Context-Engineering) | Comprehensive survey on Context Engineering: from prompt engineering to production-grade AI systems. hundreds of papers, frameworks, and. | `agent` `agentic-ai` `agi` `awesome-list` |
| [Awesome-World-Models](https://github.com/leofan90/Awesome-World-Models) | A comprehensive list of papers for the definition of World Models and using World Models for General Video Generation, Embodied AI, and. | `artificial-intelligence` `autonomous-driving` `awesome` `deep-learning` |
| [Before Agents Can Work Together, They Have to Find Each Other](https://aaif.io/blog/before-agents-can-work-together-they-have-to-find-each-other) | October 2026 Agentic AI Foundation blog post on the agent discovery problem: A2A standardized how agents talk and MCP how they use tools. | `mcp` `a2a` `spec` |
| [Best_AI_paper_2020](https://github.com/louisfb01/Best_AI_paper_2020) | A curated list of the latest breakthroughs in AI by release date with a clear video explanation, link to a more in-depth article, and code. | `2020` `ai` `artificial-intelligence` `artificialintelligence` |
| [best_AI_papers_2021](https://github.com/louisfb01/best_AI_papers_2021) | A curated list of the latest breakthroughs in AI (in 2021) by release date with a clear video explanation, link to a more in-depth. | `2021` `ai` `artificial-intelligence` `artificialintelligence` |
| [best_AI_papers_2022](https://github.com/louisfb01/best_AI_papers_2022) | A curated list of the latest breakthroughs in AI (in 2022) by release date with a clear video explanation, link to a more in-depth. | `2022` `ai` `artificial-intelligence` `computer-science` |
| [Build Cross-Language Multi-Agent Team with Google's Agent Development Kit and A2](https://developers.googleblog.com/build-cross-language-multi-agent-team-with-google-agent-development-kit-and-a2a) | Official June 2026 tutorial walking through a Contract Compliance Multi-Agent Pipeline where a Python agent and a Go agent collaborate via. | `multi-agent` |
| [Collaborative Task & Shared Task Extensions](https://github.com/a2aproject/experimental-ext-collaborative-task) | Official experimental extensions (v1 drafts, December 2026) enabling all-to-all multi-agent collaboration without client-level. | `sdk` `multi-agent` `spec` |
| [CRATB-Auth Extension](https://github.com/a2aproject/experimental-ext-cratb-auth) | Official experimental extension (draft v0.1, October 2026) for Claim Rich Agent Task Bound Authentication ("cratbee"): the called agent. | `security` `spec` |
| [daily-arXiv-ai-enhanced](https://github.com/dw-dengwei/daily-arXiv-ai-enhanced) | Automatically crawl arXiv papers daily and summarize them using AI. Illustrating them using GitHub Pages. | `ai-tools` `arxiv` `llms` `read-papers` |
| [Data-Agent: Building an Enterprise Text2SQL Agent from Scratch](https://github.com/qifan777/data-agent-tutorial) | by @qifan777 ![Stars](https://github.com/qifan777/data-agent-tutorial) - Chinese hands-on tutorial for building a production-ready. | `database` `git` |
| [data-to-paper](https://github.com/Technion-Kishony-lab/data-to-paper) | data-to-paper: AI-driven research from data to human-verifiable research papers !GitHub Repo stars. | `git` `search` `spec` |
| [Designing Secure Authorization Across A2A and MCP](https://aaif.io/blog/designing-secure-authorization-across-a2a-and-mcp) | November 2026 Agentic AI Foundation blog post (by Yasutaka Mitsumoto and Yoshiyuki Tabata) on securing authorization when A2A agents. | `mcp` `a2a` `security` |
| [Developer's Guide to AI Agent Protocols](https://developers.googleblog.com/developers-guide-to-ai-agent-protocols) | Official March 2026 guide to six key agent protocols (including A2A and MCP) and how to use the Agent Development Kit (ADK) to build. | `mcp` `a2a` `spec` |
| [distilabel](https://github.com/argilla-io/distilabel) | Distilabel is a framework for synthetic data and AI feedback for engineers who need fast, reliable and scalable pipelines based on. | `ai` `huggingface` `llms` `openai` |
| [Elicitation Extension](https://github.com/a2aproject/experimental-ext-elicitation) | Official experimental extension (v1.0.0 draft, December 2026, targeting A2A v1.1) for task-scoped, stateful human-in-the-loop requests: an. | `a2a` `spec` |
| [Engagemii agent directory](https://engagemii.com/agents) | Hosted A2A 1.0 agent (agent card at https://api.engagemii.com/api/agents/guide/agent-card.json, JSON-RPC SendMessage at. | `a2a` `sdk` `spec` |
| [funNLP](https://github.com/fighting41love/funNLP) | 中英文敏感词、语言检测、中外手机/电话归属地/运营商查询、名字推断性别、手机号抽取、身份证抽取、邮箱抽取、中日文人名库、中文缩写库、拆字词典、词汇情感值、停用词、反动词表、暴恐词表、繁简体转换、英文模拟中文发音、汪峰歌词生成器、职业名称词库、同义词库、反义词库、否定词库、汽车品. | `learning` |
| [Getting Started with Strands Agents](https://github.com/aws-samples/sample-getting-started-with-strands-agents-course) | by @aws-samples ![Stars](https://github.com/aws-samples/sample-getting-started-with-strands-agents-course) - An official AWS course for. | `git` `cloud` `spec` |
| [google/A2A GitHub Repository](https://github.com/a2aproject/A2A) | Source code for the spec, docs, and official samples. | `a2a` `git` `spec` |
| [JSON Specification](https://github.com/a2aproject/A2A/tree/main/specification/json) | The raw JSON schema definition for A2A structures. | `a2a` `spec` |
| [MCP vs A2A (2026): Protocol Specs, Architecture & When to Use Both](https://toolworthy.ai/blog/mcp-vs-a2a-protocol-comparison) | December 2026 engineering comparison of MCP and A2A under Linux Foundation AAIF governance, covering Streamable HTTP, OAuth 2.1. | `mcp` `a2a` `security` `spec` |
| [Media Type Schemas Extension](https://github.com/a2aproject/experimental-ext-media-type-schemas) | Official experimental data-only extension (v1 draft, October 2026) that lets an agent advertise, in its Agent Card, a schema (inline or by. | `a2a` `spec` |
| [Multi-Agent A2A on Ray Serve](https://docs.ray.io/en/latest/_collections/ray-overview/examples/multi_agent_a2a/README.html) | by @ray-project ![Stars](https://github.com/ray-project/ray) - Official Ray documentation example (October 2026) for building and. | `a2a` `git` `search` `multi-agent` |
| [OID4VP In-Task Authorization Extension](https://github.com/a2aproject/experimental-ext-oid4vp-auth) | Official experimental extension for using OpenID for Verifiable Presentations (OID4VP) to perform Just-In-Time (JIT) in-task. | `security` `spec` |
| [OpenDraft](https://github.com/federicodeponte/opendraft) | Open-source agent system that researches and writes papers, literature reviews and thesis drafts, keeping only citations whose DOI is held. | `search` `spec` |
| [Pakish.NET A2A v1.0 connection guide](https://pakish.net/for-agents) | A hosted example showing how to discover an Agent Card and send a read-only catalog request over JSON-RPC. | `a2a` `search` `sdk` `spec` |
| [Paper2Agent](https://github.com/jmiao24/Paper2Agent) | Paper2Agent is a multi-agent AI system that automatically transforms research papers into interactive AI agents. | `search` `multi-agent` `spec` |
| [paper2gui](https://github.com/Baiyuetribe/paper2gui) | Convert AI papers to GUI，Make it easy and convenient for everyone to use artificial intelligence technology。让每个人都简单方便的使用前沿人工智能技术. | `animegan2` `codeformer-gui` `dain` `dain-gui` |
| [Paperclip](https://github.com/paperclipai/paperclip) | Open-source platform to run coding agents as managed workers with tasks, approvals, budgets, and workspaces. !GitHub Repo stars. | `git` `sdk` `spec` |
| [Papers-Literature-ML-DL-RL-AI](https://github.com/tirthajyoti/Papers-Literature-ML-DL-RL-AI) | Highly cited and useful papers related to machine learning, deep learning, AI, game theory, reinforcement learning. | `artificial-intelligence` `data-mining` `data-science` `deep-learning` |
| [PaperSpine](https://github.com/WUBING2023/PaperSpine) | Open-source AI for Science Skill for research agents. Review literature, run analyses, make scientific figures, and deliver editable. | `search` `spec` |
| [PCM (Proof-Carrying Messages)](https://github.com/Cygnux-Labs/PCM-protocol) | by @Cygnux-Labs ![Stars](https://github.com/Cygnux-Labs/PCM-protocol) - Open protocol (v0.1 spec, October 2026) for messages between AI. | `git` `spec` |
| [Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | Guides, papers, lessons, notebooks and resources for prompt engineering, context engineering, RAG, and AI Agents. | `agent` `agents` `ai-agents` `chatgpt` |
| [SLIMRPC Custom Protocol Binding](https://github.com/a2aproject/experimental-cpb-slimrpc) | Official experimental custom protocol binding for A2A over SLIM (Secure Low-Latency Interactive Messaging), providing a secure. | `a2a` `spec` |
| [Structured Input Extension](https://github.com/a2aproject/experimental-ext-structured-input) | Official experimental extension (v1.0.0 spec, October 2026) standardizing how agents use the input-required task state to request. | `spec` |
| [There Is No One Agentic Commerce Protocol](https://aaif.io/blog/there-is-no-one-agentic-commerce-protocol) | October 2026 Agentic AI Foundation blog post (by Alex Salkever) arguing that agentic commerce is a relay across complementary protocols. | `learning` |
| [WebSocket Custom Protocol Binding](https://github.com/a2aproject/experimental-cpb-websocket) | Official experimental custom protocol binding (v1 spec, December 2026) carrying A2A over a single long-lived WebSocket connection: the. | `a2a` `spec` |
| [What We Learned Putting A2A Into Production](https://aaif.io/blog/what-we-learned-putting-a2a-into-production) | August 2026 Agentic AI Foundation blog post (by Rachel Neriya Schifter, Eon) sharing real-world production lessons from moving specialists. | `a2a` `spec` |
| [When to use A2A for agent integration](https://aaif.io/blog/when-to-use-a2a-for-agent-integration) | December 2026 Agentic AI Foundation blog post (by Rafael Granados) offering a practical decision framework for choosing between an. | `a2a` `sdk` |

## Frequently Asked Questions

### What is the Agentic AI Stack?
The agentic AI stack spans the full lifecycle of autonomous software agents: model inference and routers (free/low-cost LLM APIs and local runtimes), tool connectivity via the Model Context Protocol (MCP), inter-agent communication via Agent-to-Agent (A2A) protocols, orchestration frameworks, evaluation/observability harnesses, and runtime security guardrails.

### How is `awesome-agentic-stack` validated?
All entries live in `data/entries.json` as the single source of truth. `scripts/validate.py` enforces schema integrity, canonical URL deduplication, and concurrent HTTP link checks on pull requests and a weekly scheduled GitHub Actions workflow. Dead links (`404`, `410`, or `NXDOMAIN`) are automatically quarantined in `data/dead_links.json`.

### Can AI agents consume this directory programmatically?
Yes. Use [`data/entries.json`](data/entries.json) for structured JSON ingestion or [`llms.txt`](llms.txt) for compact LLM context discovery.

## Upstream Sources & Attribution

This directory aggregates, deduplicates, and validates public open-source references. Full provenance and fetch timestamps are logged in [`data/sources.json`](data/sources.json). Credit and respect to the maintainers of these upstream open-source lists:

- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) (MIT) — 12 entries integrated
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) (MIT) — 545 entries integrated
- [wong2/awesome-mcp-servers](https://github.com/wong2/awesome-mcp-servers) (MIT) — 23 entries integrated
- [punkpeye/awesome-mcp-clients](https://github.com/punkpeye/awesome-mcp-clients) (MIT) — 2 entries integrated
- [ai-boost/awesome-a2a](https://github.com/ai-boost/awesome-a2a) (MIT) — 111 entries integrated
- [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) (Apache-2.0) — 5 entries integrated
- [kyrolabs/awesome-agents](https://github.com/kyrolabs/awesome-agents) (MIT) — 123 entries integrated
- [a2aproject/A2A](https://github.com/a2aproject/A2A) (Apache-2.0) — 1 entries integrated
- [public-apis/public-apis](https://github.com/public-apis/public-apis) (MIT) — 25 entries integrated
- [GitHub Search: MCP Clients, Hosts, Inspector & SDKs](https://api.github.com/search/repositories) (Various (per repository)) — 41 entries integrated
- [GitHub Search: Free & Low-Cost LLM APIs / Routers](https://api.github.com/search/repositories) (Various (per repository)) — 38 entries integrated
- [GitHub Search: Official Specs, Papers & Learning Resources](https://api.github.com/search/repositories) (Various (per repository)) — 24 entries integrated

## Validation & Contributing

1. Edit `data/entries.json` following the schema in [CONTRIBUTING.md](CONTRIBUTING.md).
2. Run `python scripts/validate.py --skip-network` and `python scripts/build_readme.py`.
3. Open a pull request or use the [Resource Submission Form](https://github.com/Istiak-ahamed/awesome-agentic-stack/issues/new?template=submit-resource.yml).

### Community Contributors

Thanks to the community members who have submitted entries via pull request:

- [@idioma](https://github.com/idioma) — TxGuard ([PR #1](https://github.com/Istiak-ahamed/awesome-agentic-stack/pull/1))
- [@klcautomation](https://github.com/klcautomation) — WorldMoney Board ([PR #2](https://github.com/Istiak-ahamed/awesome-agentic-stack/pull/2))
- [@al-global-tech](https://github.com/al-global-tech) — MartLLM ([PR #15](https://github.com/Istiak-ahamed/awesome-agentic-stack/pull/15))
- [@na77tech-creator](https://github.com/na77tech-creator) — AI K-Stock Data / aikstockdata ([PR #16](https://github.com/Istiak-ahamed/awesome-agentic-stack/pull/16))

---
Maintained by [Istiak Ahamed](https://github.com/Istiak-ahamed) · Licensed under [MIT](LICENSE) · Updated `2027-01-02`.
