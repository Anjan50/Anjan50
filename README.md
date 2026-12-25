<img src="assets/banner.svg" width="100%" alt="Anjan Diyora, software engineer. An animated map of skills in four clusters: retrieval, agents, inference and platform. A search query lands and the nearest skills light up.">

<div align="center">

### 👋 Software Engineer building AI that people rely on at work

🔎 **RAG that cites its sources** &nbsp; 🤖 **Agents that know when to ask** &nbsp; ⚙️ **Platforms that stay up**

📍 Plano, Texas &nbsp; 💼 **Open to software engineering and AI platform roles**

<a href="https://linkedin.com/in/anjandiyora"><img src="assets/social/linkedin.svg" height="46" alt="LinkedIn"></a> <a href="mailto:diyoraanjan%2Bcareers@gmail.com"><img src="assets/social/email-me.svg" height="46" alt="Email me"></a> <a href="https://leetcode.com/u/an_diyora/"><img src="assets/social/leetcode.svg" height="46" alt="LeetCode"></a> <a href="https://x.com/DiyoraAnjan"><img src="assets/social/x.svg" height="46" alt="X"></a>

</div>

## <img src="assets/icons/chart-no-axes-combined.svg" width="32" height="32" alt=""> &nbsp;Measured results

<img src="assets/results.svg" width="100%" alt="Reduced: document lookup time 60%, manual failure triage 40%, LLM spend 35%, regression test cycle 30%, p50 inference latency 2.6x faster. Raised: grounded-answer accuracy from 71% to 89%, recall@5 by 22%, training throughput 1.8x, pod network throughput up to 24%.">

## <img src="assets/icons/rocket.svg" width="32" height="32" alt=""> &nbsp;Shipped in production

<img src="assets/trace.svg" width="100%" alt="One question passes through the gateway, dense and keyword search, reranking and cited generation, with human review if unsure. p95 latency is under 2.5 seconds.">

<table>
<tr>
<td width="50%" valign="top">

<img src="assets/icons/search.svg" width="44" height="44" alt="">

### Cited answers on the factory floor

Hybrid search over work instructions, standards and defect history. **Lookup time fell 60%**, and every change passes an evaluation gate before release. ✅

</td>
<td width="50%" valign="top">

<img src="assets/icons/bot.svg" width="44" height="44" alt="">

### Agents that triage failures

LangGraph workflows query databases and ERP APIs, then draft a root cause. **Manual triage fell 40%**, and unsure cases go to a person. 🙋

</td>
</tr>
<tr>
<td width="50%" valign="top">

<img src="assets/icons/file-check-2.svg" width="44" height="44" alt="">

### Documents into clean data

Test logs, supplier PDFs, claims and clinical forms become validated JSON. **15,000+ records a month**, with mismatches flagged for review. 📄

</td>
<td width="50%" valign="top">

<img src="assets/icons/plug.svg" width="44" height="44" alt="">

### Business systems opened to agents

ERP, inventory and quality queries run as **MCP servers**, so non-engineers get reports without custom code. 🔌

</td>
</tr>
<tr>
<td width="50%" valign="top">

<img src="assets/icons/activity.svg" width="44" height="44" alt="">

### LLM operations that save money

Tracing, cost dashboards, semantic caching and model fallbacks. **LLM spend fell 35%**, with p95 latency under 2.5 seconds. 💸

</td>
<td width="50%" valign="top">

<img src="assets/icons/users.svg" width="44" height="44" alt="">

### Tools people actually use

I sit with production, inventory and quality teams and turn their workflows into tested tools. **50+ people use them daily.** 🤝

</td>
</tr>
</table>

## <img src="assets/icons/lock.svg" width="32" height="32" alt=""> &nbsp;Private projects, open for a walkthrough

> 🔐 The code for these four is private and still in progress. The diagrams show how each one is built, and the screens are mockups.

### 🎼 Conductor: multi-agent workflow platform

A planner splits the job and routes each part to a **specialist agent**. Runs survive a crash, and **a person steps in** when confidence drops.

<img src="assets/conductor.svg" width="100%" alt="Conductor architecture: planner, tool, research and code agents, shared memory and durable runs, beside a mockup of the human review console.">

<img src="assets/chips/langgraph.svg" height="34" alt="LangGraph"> <img src="assets/chips/mcp.svg" height="34" alt="MCP"> <img src="assets/chips/postgresql.svg" height="34" alt="PostgreSQL"> <img src="assets/chips/chroma.svg" height="34" alt="Chroma"> <img src="assets/chips/redis.svg" height="34" alt="Redis"> <img src="assets/chips/celery.svg" height="34" alt="Celery"> <img src="assets/chips/react.svg" height="34" alt="React">

### 🔍 Groundwork: hybrid search RAG engine

Answers questions over internal documents and **shows the passage behind each claim**. Hybrid search with reranking improved **recall@5 by 22%** over dense search alone.

<img src="assets/groundwork.svg" width="100%" alt="Groundwork pipeline: parse, chunk, dense and keyword search, reciprocal rank fusion, rerank, answer. Below it, a mockup of a cited answer with its sources.">

<img src="assets/chips/unstructured.svg" height="34" alt="Unstructured"> <img src="assets/chips/pgvector.svg" height="34" alt="pgvector"> <img src="assets/chips/qdrant.svg" height="34" alt="Qdrant"> <img src="assets/chips/bm25.svg" height="34" alt="BM25"> <img src="assets/chips/ragas.svg" height="34" alt="Ragas"> <img src="assets/chips/kubernetes.svg" height="34" alt="Kubernetes">

### 🔀 Switchboard: LLM gateway and inference platform

Every model call goes through **one endpoint** with budgets, rate limits and tracing. If a provider goes down, **requests move to another**.

<img src="assets/switchboard.svg" width="100%" alt="Switchboard: apps, agents and batch jobs call one gateway, which fails over from a throttled provider to a healthy one across OpenAI, Anthropic, Ollama and self-hosted vLLM.">

<img src="assets/chips/litellm.svg" height="34" alt="LiteLLM"> <img src="assets/chips/vllm.svg" height="34" alt="vLLM"> <img src="assets/chips/google-cloud.svg" height="34" alt="Google Cloud"> <img src="assets/chips/helm.svg" height="34" alt="Helm"> <img src="assets/chips/terraform.svg" height="34" alt="Terraform"> <img src="assets/chips/opentelemetry.svg" height="34" alt="OpenTelemetry"> <img src="assets/chips/prometheus.svg" height="34" alt="Prometheus"> <img src="assets/chips/grafana.svg" height="34" alt="Grafana">

### 🔥 Tensorforge: distributed training and inference

Found where a multi-GPU training job lost time and made it **1.8x faster**, then compressed models to answer **2.6x faster** on CPUs.

<img src="assets/tensorforge.svg" width="100%" alt="Tensorforge: 1.8x training throughput across GPUs with DDP and FSDP, and 2.6x faster p50 latency after ONNX export, operator fusion and INT8 quantization.">

<img src="assets/chips/pytorch.svg" height="34" alt="PyTorch"> <img src="assets/chips/fsdp.svg" height="34" alt="FSDP"> <img src="assets/chips/onnx.svg" height="34" alt="ONNX"> <img src="assets/chips/openvino.svg" height="34" alt="OpenVINO">

## <img src="assets/icons/code-xml.svg" width="32" height="32" alt=""> &nbsp;Code you can read now

<table>
<tr>
<td width="50%" valign="top">

### ✉️ [CoverAI](https://github.com/Anjan50/coverai)

Writes tailored cover letters through OpenAI, Gemini or Claude, behind **one provider layer**.

<img src="assets/chips/react.svg" height="34" alt="React"> <img src="assets/chips/typescript.svg" height="34" alt="TypeScript"> <img src="assets/chips/vite.svg" height="34" alt="Vite">

</td>
<td width="50%" valign="top">

### ⚡ [Kubernetes overlay acceleration](https://github.com/Anjan50/accel-overlay-nw)

Team research on kernel packet steering in VXLAN networks. **Up to 24% more throughput.**

<img src="assets/chips/linux.svg" height="34" alt="Linux"> <img src="assets/chips/kubernetes.svg" height="34" alt="Kubernetes"> <img src="assets/chips/helm.svg" height="34" alt="Helm">

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📝 [Collaborative editor](https://github.com/Anjan50/Docs-Style-Collaboration-Service)

**Live multi-user editing** over WebSockets, like a small Google Docs.

<img src="assets/chips/python.svg" height="34" alt="Python"> <img src="assets/chips/react.svg" height="34" alt="React"> <img src="assets/chips/dynamodb.svg" height="34" alt="DynamoDB">

</td>
<td width="50%" valign="top">

### 🛒 [Product reviews pipeline](https://github.com/Anjan50/Product-Reviews-ETL---Analytics)

**Distributed batch ETL** and analytics on Amazon reviews.

<img src="assets/chips/spark.svg" height="34" alt="Spark"> <img src="assets/chips/airflow.svg" height="34" alt="Airflow"> <img src="assets/chips/hadoop.svg" height="34" alt="Hadoop">

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📚 [GenAI book recommender](https://github.com/Anjan50/Distributed-Book-Recommender)

Describe a book in plain words and **vector search** finds it.

<img src="assets/chips/llms.svg" height="34" alt="LLMs"> <img src="assets/chips/python.svg" height="34" alt="Python"> <img src="assets/chips/gradio.svg" height="34" alt="Gradio">

</td>
<td width="50%" valign="top">

### 🎮 [Game AI agents](https://github.com/Anjan50/Intelligent-Agent-Pathfinding-Using-Behavior-Trees-and-Machine-Learning)

Pathfinding, behavior trees and **learned decision trees**.

<img src="assets/chips/cpp.svg" height="34" alt="C++"> <img src="assets/chips/python.svg" height="34" alt="Python">

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📡 [TCP Cubic vs DCTCP](https://github.com/Anjan50/tcp-dctcp-network-analysis)

Simulates **congestion control** when flows compete for a link.

<img src="assets/chips/cpp.svg" height="34" alt="C++"> <img src="assets/chips/ns-3.svg" height="34" alt="ns-3">

</td>
<td width="50%" valign="top">

### 🔒 More in private

Four larger systems are shown above. **Ask me for a walkthrough** of the design and code.

<img src="assets/chips/langgraph.svg" height="34" alt="LangGraph"> <img src="assets/chips/vllm.svg" height="34" alt="vLLM"> <img src="assets/chips/pytorch.svg" height="34" alt="PyTorch">

</td>
</tr>
</table>

## <img src="assets/icons/wrench.svg" width="32" height="32" alt=""> &nbsp;Tech stack

**🧠 AI and LLM systems**

<p>
<img src="assets/tech/langgraph.svg" height="88" alt="LangGraph">
<img src="assets/tech/langchain.svg" height="88" alt="LangChain">
<img src="assets/tech/mcp.svg" height="88" alt="MCP">
<img src="assets/tech/openai.svg" height="88" alt="OpenAI">
<img src="assets/tech/claude.svg" height="88" alt="Claude">
<img src="assets/tech/gemini.svg" height="88" alt="Gemini">
<img src="assets/tech/n8n.svg" height="88" alt="n8n">
</p>

**🔥 Models and serving**

<p>
<img src="assets/tech/pytorch.svg" height="88" alt="PyTorch">
<img src="assets/tech/tensorflow.svg" height="88" alt="TensorFlow">
<img src="assets/tech/hugging-face.svg" height="88" alt="Hugging Face">
<img src="assets/tech/vllm.svg" height="88" alt="vLLM">
<img src="assets/tech/onnx.svg" height="88" alt="ONNX">
<img src="assets/tech/openvino.svg" height="88" alt="OpenVINO">
</p>

**🗄️ Data**

<p>
<img src="assets/tech/postgresql.svg" height="88" alt="PostgreSQL">
<img src="assets/tech/redis.svg" height="88" alt="Redis">
<img src="assets/tech/qdrant.svg" height="88" alt="Qdrant">
<img src="assets/tech/bigquery.svg" height="88" alt="BigQuery">
<img src="assets/tech/dynamodb.svg" height="88" alt="DynamoDB">
<img src="assets/tech/spark.svg" height="88" alt="Spark">
<img src="assets/tech/airflow.svg" height="88" alt="Airflow">
</p>

**☁️ Cloud and platform**

<p>
<img src="assets/tech/kubernetes.svg" height="88" alt="Kubernetes">
<img src="assets/tech/docker.svg" height="88" alt="Docker">
<img src="assets/tech/helm.svg" height="88" alt="Helm">
<img src="assets/tech/terraform.svg" height="88" alt="Terraform">
<img src="assets/tech/aws.svg" height="88" alt="AWS">
<img src="assets/tech/google-cloud.svg" height="88" alt="Google Cloud">
</p>

**📈 CI and observability**

<p>
<img src="assets/tech/github-ci.svg" height="88" alt="GitHub CI">
<img src="assets/tech/telemetry.svg" height="88" alt="Telemetry">
<img src="assets/tech/prometheus.svg" height="88" alt="Prometheus">
<img src="assets/tech/grafana.svg" height="88" alt="Grafana">
</p>

**💻 Languages**

<p>
<img src="assets/tech/python.svg" height="88" alt="Python">
<img src="assets/tech/cpp.svg" height="88" alt="C++">
<img src="assets/tech/typescript.svg" height="88" alt="TypeScript">
<img src="assets/tech/javascript.svg" height="88" alt="JavaScript">
<img src="assets/tech/bash.svg" height="88" alt="Bash">
</p>

**🌐 Web and APIs**

<p>
<img src="assets/tech/fastapi.svg" height="88" alt="FastAPI">
<img src="assets/tech/node-js.svg" height="88" alt="Node.js">
<img src="assets/tech/react.svg" height="88" alt="React">
<img src="assets/tech/next-js.svg" height="88" alt="Next.js">
</p>

## <img src="assets/icons/shield-check.svg" width="32" height="32" alt=""> &nbsp;How this profile is built

[![Profile checks](https://github.com/Anjan50/Anjan50/actions/workflows/profile.yml/badge.svg)](https://github.com/Anjan50/Anjan50/actions/workflows/profile.yml) [![CodeQL](https://github.com/Anjan50/Anjan50/actions/workflows/codeql.yml/badge.svg)](https://github.com/Anjan50/Anjan50/actions/workflows/codeql.yml)

I run this page like a small production repo. **Click any item to see it working.**

<table>
<tr>
<td width="50%" valign="top">

### 🔏 [Signed artwork](https://github.com/Anjan50/Anjan50/attestations)

**Artifact attestations** prove each image came from this repo, with no stored signing keys.

</td>
<td width="50%" valign="top">

### 🛡️ [Least-privilege workflows](https://github.com/Anjan50/Anjan50/blob/main/.github/workflows/profile.yml)

Actions are **pinned to commit SHAs**, and each job gets only the permissions it needs.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🤖 [Agent-ready repo](https://github.com/Anjan50/Anjan50/blob/main/AGENTS.md)

**AGENTS.md** sets the rules for coding agents, plus a [custom review agent](https://github.com/Anjan50/Anjan50/blob/main/.github/agents/profile-reviewer.agent.md).

</td>
<td width="50%" valign="top">

### 🔎 [Automated quality gate](https://github.com/Anjan50/Anjan50/blob/main/scripts/check_profile.py)

Every push checks **links, alt text and reduced-motion support**. A weekly run catches dead links.

</td>
</tr>
</table>

```mermaid
flowchart LR
  A[Push] --> B[Check images,<br/>alt text and links]
  A --> C[CodeQL scan]
  B --> D[Sign with a<br/>short-lived identity]
  D --> E[Public attestation]
  F[Dependabot] -->|monthly updates| A
  G[Review agent] -->|reads AGENTS.md| A
```

<details>
<summary><b>🔏 Verify the signature yourself</b></summary>

```bash
gh repo clone Anjan50/Anjan50 && cd Anjan50
gh attestation verify assets/banner.svg --repo Anjan50/Anjan50
```

</details>

## <img src="assets/icons/graduation-cap.svg" width="32" height="32" alt=""> &nbsp;Background

- 🎓 **Master of Science in Computer Science**, North Carolina State University
- 📄 **Published paper:** *Blockchain: Universal Medical Datacare with Personal Healthcare Identity*
- 🧩 **LeetCode contest rating of 1782**, with 500+ problems solved
- 🏆 **ICC Global Hackathon finalist**, as team lead

<div align="center">

### 💬 Hiring for this kind of work? Let's talk.

<a href="https://linkedin.com/in/anjandiyora"><img src="assets/social/linkedin.svg" height="46" alt="LinkedIn"></a> <a href="mailto:diyoraanjan%2Bcareers@gmail.com"><img src="assets/social/email-me.svg" height="46" alt="Email me"></a> <a href="https://leetcode.com/u/an_diyora/"><img src="assets/social/leetcode.svg" height="46" alt="LeetCode"></a> <a href="https://x.com/DiyoraAnjan"><img src="assets/social/x.svg" height="46" alt="X"></a>

</div>
