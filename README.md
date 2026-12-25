<img src="assets/banner.svg" width="100%" alt="Anjan Diyora, AI engineer. An animated map of skills in four clusters: retrieval, agents, inference and platform. A search query lands and the nearest skills light up.">

I build LLM systems that people rely on at work: assistants that cite their sources, agents that know when to ask a human, and the gateways, evaluations and GPU serving underneath. My usual stack is Python, FastAPI, PostgreSQL, LangGraph and Kubernetes.

**Open to AI engineering, backend platform and forward-deployed roles.** Based in Plano, Texas.

[LinkedIn](https://linkedin.com/in/anjandiyora) | [Email](mailto:diyoraanjan%2Bcareers@gmail.com) | [LeetCode](https://leetcode.com/u/an_diyora/) | [X](https://x.com/DiyoraAnjan)

## Measured results

<img src="assets/results.svg" width="100%" alt="Reduced: document lookup time 60%, manual failure triage 40%, LLM spend 35%, regression test cycle 30%, p50 inference latency 2.6x faster. Raised: grounded-answer accuracy from 71% to 89%, recall@5 by 22%, training throughput 1.8x, pod network throughput up to 24%.">

These come from production systems and from the projects below.

## What I have shipped in production

<img src="assets/trace.svg" width="100%" alt="One question passes through the gateway, dense and keyword search, reranking and cited generation, with human review if unsure. p95 latency is under 2.5 seconds.">

- **Cited answers for engineers on a factory floor.** Hybrid search over work instructions, standards and defect history, with cross-encoder reranking. Every prompt or retriever change has to pass an evaluation gate in CI before release.
- **Agents that triage test failures.** LangGraph workflows query databases and ERP APIs, draft a root-cause summary, and pass low-confidence cases to a reviewer.
- **Documents turned into validated data.** Test logs, supplier PDFs, claims and clinical forms become schema-checked JSON. Fields that disagree with source records go to a person.
- **Business systems opened to agents.** ERP, inventory and quality queries run as Model Context Protocol servers, so non-engineers can request reports without custom code.
- **LLM operations.** Tracing, token and latency dashboards, semantic caching and model fallbacks.

## Projects in private development

The code for these four is private. The diagrams show how each one is built, and the screens are mockups. I'm happy to walk through the design and code on a call.

### Conductor: multi-agent workflow platform

A planner splits the job and routes each part to a specialist agent. Runs survive a crash, and a person steps in when confidence drops.

<img src="assets/conductor.svg" width="100%" alt="Conductor architecture: planner, tool, research and code agents, shared memory and durable runs, beside a mockup of the human review console.">

`LangGraph` `MCP` `PostgreSQL` `Chroma` `Redis` `Celery` `React`

### Groundwork: hybrid search RAG engine

Answers questions over internal documents and shows the passage behind each claim. Combining dense and keyword search, then reranking, improved recall@5 by 22% over dense search alone.

<img src="assets/groundwork.svg" width="100%" alt="Groundwork pipeline: parse, chunk, dense and keyword search, reciprocal rank fusion, rerank, answer. Below it, a mockup of a cited answer with its sources.">

`Unstructured` `pgvector` `Qdrant` `BM25` `Ragas` `Kubernetes Jobs`

### Switchboard: LLM gateway and inference platform

Every model call goes through one endpoint with budgets, rate limits and tracing. If a provider is down or throttled, requests move to another.

<img src="assets/switchboard.svg" width="100%" alt="Switchboard: apps, agents and batch jobs call one gateway, which fails over from a throttled provider to a healthy one across OpenAI, Anthropic, Ollama and self-hosted vLLM.">

`LiteLLM` `vLLM` `GKE` `Helm` `Terraform` `OpenTelemetry` `Prometheus` `Grafana`

### Tensorforge: distributed training and inference optimization

Profiled a multi-GPU fine-tuning job to find where time was lost, then compressed the models to run faster on CPUs.

<img src="assets/tensorforge.svg" width="100%" alt="Tensorforge: 1.8x training throughput across GPUs with DDP and FSDP, and 2.6x faster p50 latency after ONNX export, operator fusion and INT8 quantization.">

`PyTorch` `DDP` `FSDP` `ONNX` `torch.compile` `OpenVINO`

## Code you can read now

| Project | What it does | Built with |
| :-- | :-- | :-- |
| [CoverAI](https://github.com/Anjan50/coverai) | Writes tailored cover letters through OpenAI, Gemini or Claude, behind one provider layer | React, TypeScript, Vite |
| [Kubernetes overlay acceleration](https://github.com/Anjan50/accel-overlay-nw) | Team research on kernel packet steering in VXLAN networks, with up to 24% more throughput | Linux kernel, Calico, Helm |
| [Collaborative document editor](https://github.com/Anjan50/Docs-Style-Collaboration-Service) | Live multi-user editing over WebSockets | Python, React, DynamoDB |
| [Product reviews pipeline](https://github.com/Anjan50/Product-Reviews-ETL---Analytics) | Batch ETL and analytics on Amazon reviews | Spark, Airflow, HDFS |
| [GenAI book recommender](https://github.com/Anjan50/Distributed-Book-Recommender) | Finds books from a plain-language description | LLMs, vector search, Gradio |
| [Game AI agents](https://github.com/Anjan50/Intelligent-Agent-Pathfinding-Using-Behavior-Trees-and-Machine-Learning) | Pathfinding, behavior trees and learned decision trees | C++, Python, SFML |
| [TCP Cubic vs DCTCP](https://github.com/Anjan50/tcp-dctcp-network-analysis) | Simulates congestion control under contention | C++, ns-3 |

## Tools I work with

| Area | Tools |
| :-- | :-- |
| LLM systems | LangGraph, LangChain, MCP, Ragas, LiteLLM, n8n, OpenAI, Claude, Gemini |
| Models and serving | PyTorch, TensorFlow, Hugging Face, vLLM, ONNX Runtime, OpenVINO |
| Data | PostgreSQL, pgvector, Qdrant, Chroma, Redis, BigQuery, DynamoDB, Spark, Airflow |
| Platform | Kubernetes, Helm, Docker, Terraform, GCP, AWS, GitHub Actions, OpenTelemetry, Grafana |
| Languages and web | Python, C++, TypeScript, JavaScript, SQL, Bash, FastAPI, Node.js, React, Next.js |

## Background

- Master of Science in Computer Science, North Carolina State University
- Published paper: *Blockchain: Universal Medical Datacare with Personal Healthcare Identity*
- LeetCode contest rating of 1782, with 500+ problems solved
- ICC Global Hackathon finalist (team lead)

If you're hiring for this kind of work, [send me an email](mailto:diyoraanjan%2Bcareers@gmail.com).
