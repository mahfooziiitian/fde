# Forward Deployed Engineer foundations

This learning path complements the [customer-engagement roadmap](fde-ai-architect-agent-roadmap.md).
It develops the technical and customer skills needed to take a client problem
from discovery to adoption. Use a guided engagement to practice first, then
repeat the process independently for the capstone.

## Who is a Forward Deployed Engineer?

A Forward Deployed Engineer (FDE) works closely with a customer's team to
understand a problem, integrate and deliver a solution, and support its use.
An AI product engineer may focus on a shared product; an FDE adapts and
deploys it within a particular customer's systems and feeds lessons back to
the product team. In practice, responsibilities often overlap.
Depending on the organization, similar work appears under solutions engineer,
solutions architect, applied AI engineer, or technical consultant. The
balance of sales, implementation, and ongoing ownership varies by role.

An FDE succeeds when the customer achieves a measurable outcome, not merely
when a demo works. That requires technical judgment, discovery, communication,
security awareness, and a plan for handoff and adoption.
Think of the role as engineer, problem finder, and trust builder: write and
ship code, define the real problem, and demonstrate results with evidence while
explaining risks and tradeoffs.

For a fuller discussion of responsibilities, AI deployments, and career
tradeoffs, see [What is a Forward Deployed Engineer?](../explanation/forward-deployed-engineer-role.md).

## The FDE engagement lifecycle

1. **Discover:** interview users, sponsors, and technical owners; observe the
   existing workflow and establish a baseline.
2. **Qualify and scope:** define a problem, measurable outcome, constraints,
   decision owners, exclusions, and a pilot; seek technical sign-off.
3. **Design and build:** choose the simplest suitable approach; integrate with
   approved systems and test a narrow vertical slice.
4. **Evaluate and secure:** measure task success against a baseline and test
   permissions, failure cases, privacy, and safety.
5. **Deploy and adopt:** agree on ownership, release gradually, train users,
   measure usage and outcomes, and prepare rollback.
6. **Handoff and learn:** present an executive readout, transfer operational
   knowledge, and feed customer findings back to the product team.

Return to discovery or scoping when the evidence changes. A pilot that fails
its acceptance criteria is a learning outcome, not a production release.

| Engagement activity | Learning steps |
| --- | --- |
| Discover and define success | Step 0 |
| Learn the toolbox | Steps 1–3 |
| Prototype with approved customer or synthetic data | Steps 4–7 |
| Prove value | Step 8 |
| Harden for safety, cost, and operational needs | Steps 9–11 |
| Design and deploy the system | Step 12 |
| Apply the lifecycle to a voice use case | Step 13 |
| Communicate the work in interviews | Step 14 |

## How to use this roadmap

Start with the must-know skills and follow the sections in order. Apply every
topic to one customer problem rather than treating the list as a set of
independent tools. The guided engagement and independent capstone remain the
main deliverables.

No prior AI background is required. Hands-on engineering exercises assume
basic Python, Git, HTTP APIs, and command-line familiarity; if those are new,
learn them alongside the concepts before attempting the exercises. The
duration depends on prior experience and access to a customer or simulated
stakeholder; no fixed schedule is assumed.

Each section identifies an **outcome**, a **practice task**, and **evidence**.
Review each artifact with a stakeholder or peer before progressing. Use
synthetic or explicitly approved data and do not publish customer information.
Study the principle first, implement the applicable exercise on Claude, then
consider how it transfers to another stack.

The ordered study topics below are a syllabus, not a claim that every topic
already has a linked blog or video here. Follow the links provided for existing
material. After each step, ask: “Could I explain this to a customer and make
an informed decision?” Revisit the topic or ask a mentor if not.

## Step 0: Must know

Start with six concepts used in customer conversations:

- **LLM:** a language model that predicts and generates tokens.
- **RAG:** retrieval-augmented generation, which supplies relevant external
  information to a model for a particular request.
- **MCP:** the Model Context Protocol, a way to connect applications to
  external tools and context; it does not itself grant authorization.
- **Agent:** an application that uses a model to help choose actions and
  tools within an execution loop.
- **Fine-tuning:** adapting model parameters using additional training data.
- **Quantization:** representing model values with lower precision to reduce
  resource use, with possible effects on quality.

For example, RAG can supply current approved documentation; fine-tuning may
help with a repeatable behavior if supported and justified by evaluations.
They solve different problems and can be combined.

Before building the customer solution, be able to:

- Explain the user's problem, the current baseline, stakeholders, and a
  measurable outcome.
- Use Python, Git, HTTP/JSON, SQL basics, tests, and an API client.
- Read a system diagram and identify data ownership, identities, permissions,
  failure paths, and operating costs.
- Distinguish a deterministic workflow, retrieval, model inference, and an
  agent with tools.
- Explain uncertainty and escalation to both technical and business audiences.

**Checkpoint:** Present a one-page problem brief and a small tested API client.
Do not proceed until a stakeholder or peer can explain the intended outcome
and its measurement.

## Step 1: AI and machine learning essentials

**Outcome:** Explain supervised learning, inference, training data, generalization,
overfitting, and why test data must be separated from development data. Distinguish
generative models, embeddings, classification, and search.

**Study in order:** machine learning; supervised and unsupervised learning;
features, feature engineering, and one-hot encoding; training, validation, and
test splits; bias and variance; epochs, batches, batch size, and iterations;
confusion matrices, precision, and recall; neural networks and activation
functions (sigmoid, tanh, ReLU, and softmax); logits; gradient descent; and
reinforcement learning. Focus on the intuition before the mathematics.

**Practice:** Compare a rule-based baseline with a model-assisted classification
approach on a small synthetic support-ticket set. Record mistakes and decide
whether the added complexity is justified.

**Evidence:** A confusion summary, examples of failure, and a recommendation
against agreed acceptance criteria. Move on when you can explain what the
evaluation does and does not prove.

**In this repository:** Compare against the labelled cases in `evaluations/` and run them with the [evaluation harness tutorial](build-ai-evaluation-harness.md).

## Step 2: How LLMs work

**Outcome:** Describe tokens, context windows, transformer-based next-token
prediction, model sampling, and why fluent responses may still be incorrect.
Distinguish model knowledge from context supplied at inference time.

**Study in order:** generative AI and autoregressive prediction; pretraining;
tokenization and byte-pair encoding; embeddings, vectors, and cosine
similarity; transformer architecture, self-attention, and its evolution;
decoding with greedy search and beam search; temperature, top-k and top-p
sampling, stop tokens, and log probabilities; streaming; context window
limits and lost-in-the-middle behavior; and why hallucinations occur.

**Practice:** Run the same synthetic request with different context and output
constraints. Inspect how context length and ambiguity affect results.

**Evidence:** A short analysis of token use, observed failures, and cases where
the system should abstain or request clarification.

**In this repository:** Use [local inference and open models](local-inference-and-open-models.md) to inspect tokens, context length and sampling on a model you control.

## Step 3: Choosing the right model for the customer

**Outcome:** Select a model based on the task, evaluation results, latency,
cost, privacy, deployment constraints, and required capabilities—not a
leaderboard alone.

**Study in order:** open-weight versus closed models and their licenses; small
language models; reasoning models and test-time compute; mixture of experts;
multimodal AI, vision-language models, and CLIP; and routing requests between
models. Consider local, hosted, and customer-controlled deployments.

**Practice:** Compare at least two available Claude model configurations on
the same representative, versioned dataset. Include structured-output and
tool-use cases if the customer workflow needs them. Verify current model
availability, pricing, and data-handling terms for the chosen environment.

**Evidence:** A decision record with quality, latency distribution, estimated
cost, limitations, and a fallback. Agree with the customer on the minimum
acceptable result before selecting the model.

**In this repository:** Follow [local inference and open models](local-inference-and-open-models.md) for a local option, and record the choice in the decision-record format from the [architecture review checklist](../reference/architecture-review-checklist.md).

## Step 4: Prompt engineering and context engineering

**Outcome:** Design clear task instructions, input boundaries, output schemas,
examples, and relevant context while treating external content as untrusted.
Understand that better instructions cannot replace authorization or validation.

**Study in order:** instructions and system prompts; in-context learning;
chain-of-thought and self-consistency as reasoning approaches; prompt chaining
and tree-of-thought search; prompt versus context engineering; context
compaction; and prompt caching. Measure whether added complexity improves the
task; do not assume hidden reasoning or caching is available for every model.

**Practice:** Create a baseline prompt for the engagement and revise one
variable at a time. Include missing information, conflicting sources, and
instruction-like text inside retrieved data.

**Evidence:** Versioned prompts, an evaluation comparison, and examples
showing where the system asks for clarification or declines an unsupported
answer.

**In this repository:** Version prompts beside the cases in `evaluations/` and compare revisions with the [evaluation harness tutorial](build-ai-evaluation-harness.md).

## Step 5: RAG on customer data

**Outcome:** Explain ingestion, chunking, embeddings, retrieval, reranking,
generation, citations, freshness, and access filtering. Know when a direct
database query or a deterministic lookup is more appropriate.

**Study in order:**

1. RAG, embedding models, vector versus relational databases, and semantic
   search.
2. Approximate nearest neighbors and HNSW; inverted indexes and BM25; sparse
   versus dense embeddings; hybrid search and reranking.
3. OCR, document chunking, contextual retrieval, query rewriting, multi-query
   retrieval, and hypothetical document embeddings (HyDE).
4. ColBERT late interaction, image embeddings, embedding caches, and semantic
   caching; assess whether caching changes freshness or access guarantees.
5. Cache-augmented generation (CAG) versus RAG, agentic RAG, GraphRAG,
   vectorless and multimodal retrieval, and text-to-SQL.

Treat advanced retrieval techniques as optional experiments, not requirements.
Evaluate access control and accuracy independently of the technique.

**Practice:** Build a small retrieval-augmented generation (RAG) prototype over
synthetic or authorized documents. Include source identifiers and verify that
the caller can access every retrieved document.

**Evidence:** A retrieval test set with relevant and irrelevant results, a
grounded answer with citations, and tests for missing, stale, and
unauthorized data. Review retrieval quality separately from answer quality.

**In this repository:** Build it with [Build a RAG pipeline](build-rag-pipeline.md) and [Scoped vector retrieval](scoped-vector-retrieval.md). The baseline lives in `examples/rag/` and its cases in `evaluations/rag-cases.json`.

## Step 6: AI agents and tool integration

**Outcome:** Understand the model/tool loop, tool schemas, validation,
permission enforcement, bounded execution, approval, and failure handling.
Choose an agent only when adaptive tool use is needed.

**Study in order:** agents versus chatbots, generative AI, and deterministic
workflows; function calling, structured outputs, and constrained decoding; the
agent loop, ReAct, plan-and-execute, reflection, and human approval; agent
memory and how products may retain context; MCP servers versus APIs and
command-line interfaces; agent skills versus MCP; Open Knowledge Format (OKF)
as a separate format to research and validate for the intended ecosystem.

Then explore multi-agent systems, subagents, orchestration, agent
communication, A2A versus MCP, computer use, browser agents, and deep research
agents. These patterns add risk and coordination cost; use them only when
they meet a demonstrated need.

**Practice:** Implement a small loop without a framework, then compare it with
a Claude Agent SDK approach. Expose one read-only tool via MCP, validate inputs
server-side, and test denied access and tool failures.

**Evidence:** A trace of model and tool steps, tests for invalid arguments and
timeouts, and a short decision record explaining the selected architecture.
Continue with [Claude Agent SDK and Deep Agents](claude-agent-sdk-and-deep-agents.md)
and [LangGraph and enterprise context](langgraph-enterprise-context.md).

**In this repository:** A minimal read-only tool server and client are in `examples/mcp-server/`. The support desk in `lab/` is a worked example of scoped, authorized lookups.

## Step 7: Agentic engineering and building fast with coding agents

**Outcome:** Use coding agents to accelerate bounded engineering tasks while
retaining responsibility for the design, code, tests, and security.

**Study in order:** harness, loop, and graph engineering; specification-driven
development; LangChain, LangGraph, and LangSmith and their different roles;
durable execution; and how tools such as Claude Code and Cursor support coding
workflows. Verify each product's current behavior and permission settings.

**Practice:** Give a coding agent a narrow issue in a synthetic repository:
specify the desired behavior and constraints, review its diff, run relevant
tests, and investigate one unexpected result. Do not provide production
secrets or unrestricted access to customer data.

**Evidence:** The issue, reviewed change, test results, and a brief note
explaining what was accepted, changed, or rejected. Require human review before
merging or deploying agent-produced changes.

**In this repository:** Use the portable skills in `.agents/skills/` (see [Agent skills](../reference/agent-skills.md)) and the repository's own gate, `make ci`, as the test a coding agent's diff must pass.

## Step 8: Evaluation and observability: proving value to the customer

**Outcome:** Measure business outcomes as well as model and system behavior.
Distinguish offline regression tests, human review, model-graded evaluations,
and production telemetry.

**Study in order:** LLM evaluation and baselines; model-as-judge and human
calibration; retrieval and answer evaluation for RAG; agent tool and
end-to-end evaluation; traces, spans, and metrics; and data versus concept
drift.

**Practice:** Build a versioned set of representative cases from approved or
synthetic examples. Define human labels, calibrate a model judge against those
labels, and record task success, groundedness, tool errors, latency, and cost.
Add sanitized traces to investigate at least one failure.

**Evidence:** A baseline-versus-candidate report, a judge disagreement
analysis, and an executive-readable explanation of value and remaining risks.
See [responsible agent engineering](../how-to-guides/responsible-agent-engineering.md).

**In this repository:** Run the offline benchmark described in [Build an AI evaluation harness](build-ai-evaluation-harness.md), then use [Investigate production regressions](../how-to-guides/investigate-production-regressions.md) to practice reading a regression.

## Step 9: AI safety, security, and trust

**Outcome:** Identify direct and indirect prompt injection, excessive tool
permissions, unauthorized retrieval, sensitive-data leakage, unsafe output,
and operational misuse. Separate model guardrails from deterministic access
controls.

**Study in order:** guardrails; direct and indirect prompt injection;
jailbreaking; tool poisoning, sandboxing, and least privilege; training-data
poisoning; and the limitations of watermarking as a provenance or detection
signal. No single guardrail makes a system secure.

**Practice:** Draw trust boundaries and test cross-tenant access, a malicious
document, missing authorization, a tool timeout, and a request requiring human
approval. Document data retention and escalation paths.

**Evidence:** A threat model, authorization tests, a risk register, and a
customer review of remaining limitations. Do not expose real users or
consequential actions until the agreed controls pass.

**In this repository:** Use the [architecture review checklist](../reference/architecture-review-checklist.md), the [compliance guide](../explanation/compliance-and-data-privacy.md) and the lab's denied-lookup and outage tests in `tests/`.

## Step 10: Latency and cost in production

**Outcome:** Explain end-to-end latency contributors: client/network time,
retrieval, model processing, tool calls, retries, and response delivery.
Estimate model and infrastructure cost per successful task, not just per
request.

**Study in order:** inference optimization; prefill versus decode and
time-to-first-token; GPU memory and estimating model memory; key-value (KV)
cache, paged attention, continuous batching, speculative decoding, and
prefill/decode disaggregation; quantization and GGUF; tradeoffs among Q4, Q5,
and Q8 formats; and serving with llama.cpp, Ollama, vLLM, SGLang, and
TensorRT-LLM. Investigate capacity and out-of-memory failures against a
specific model, hardware configuration, workload, and software version rather
than assuming a universal number of users per GPU.

**Practice:** Measure a representative workload, including p50 and p95
latency, tokens, failed requests, and tool calls. Compare a baseline with one
bounded optimization, such as a smaller prompt or fewer retrievals, without
changing the evaluation set.

**Evidence:** A cost model stating volume and pricing assumptions, a latency
breakdown, and a quality-versus-cost comparison. Validate prices and quotas
for the actual provider and region.

**In this repository:** Pair this with [Production observability and SRE](production-observability-and-sre.md); the lab exposes `/metrics` and `/ready` so you can measure a real service.

## Step 11: Fine-tuning and customizing models

**Outcome:** Compare prompt/context changes, retrieval, and model customization.
Fine-tuning is not a substitute for authorization, current factual sources,
or a representative evaluation set.

**Study in order:** fine-tuning versus RAG; instruction tuning; LoRA and QLoRA;
prefix tuning; knowledge distillation; synthetic training data; continual
learning and catastrophic forgetting; reinforcement learning from human
feedback (RLHF); and direct preference optimization (DPO). These are optional
depth unless customer requirements and provider support justify them.

**Practice:** Identify a repeated failure pattern and propose a customization
experiment only after testing simpler alternatives. Define data rights,
training and held-out evaluation splits, cost, rollback, and success criteria.
Verify which customization options are actually supported by the selected
provider and model; do not assume Claude supports a particular tuning method.

**Evidence:** A decision record showing why to customize or not, the proposed
experiment, and how to detect regressions.

**In this repository:** Use the [FDE principles](../explanation/fde-principles.md) (measure, do not assume) as the gate: customize only after the evaluation harness shows a repeatable failure that prompts and retrieval do not fix.

## Step 12: AI system design and infrastructure

**Outcome:** Design an end-to-end system with identity, network boundaries,
data sources, model access, state, observability, deployment, and recovery.
Distinguish workflow checkpoints from cross-session memory.

**Study in order:** model serving, AI gateways, production deployment, and
self-hosting versus API economics; GPUs, CUDA kernels, TPUs, LPUs, and NPUs at
a conceptual level; cloud versus on-device deployment; shadow deployments;
and LLMOps versus MLOps. Keep hardware internals optional unless the
engagement requires them.

**Practice:** Draw a data-flow and trust-boundary diagram for the engagement.
Write architecture decision records for model selection, integration,
state, and deployment. Specify CI, container delivery, alerts, ownership,
and rollback.

**Evidence:** A reviewed architecture, threat model, deployment plan, and
runbook. Use [AgentCore Runtime](agentcore-runtime.md) as an optional cloud
deployment comparison, not a requirement for every customer.

**In this repository:** See [Deploy a production agent](deploy-production-agent.md), the [support desk architecture](../explanation/support-desk-architecture.md) and the templates in `infrastructure/`.

## Step 13: Customer use case: real-time voice AI agent

**Outcome:** Apply discovery and architecture skills to an interactive voice
workflow while accounting for latency, interruption, privacy, and escalation.

**Scenario:** A support team wants to reduce time spent routing routine calls.
Before building, interview the support manager, an agent, and a security
owner. Establish call volume, current routing accuracy, user consent,
accessibility needs, and how callers reach a human.

**Study in order:**

1. Compare cascaded speech-to-text → language model → text-to-speech systems
   with speech-to-speech systems; compare half-duplex and full-duplex
   interactions and WebRTC versus WebSocket transport.
2. Study turn-taking, silence- and model-based endpointing, dynamic endpointing,
   long pauses, unfinished phone numbers or email addresses, and premature
   cutoffs.
3. Design barge-in: distinguish interruptions from coughs, noise, and
   backchannels; stop audio, preserve what the caller actually heard, and
   recover from false interruption.
4. Build a voice-to-voice latency budget including time to first audio; assess
   sentence chunking, streaming text-to-speech, speculative generation,
   filler phrases, and ways to handle slow tools without misleading users.
5. Adapt prompts for speech, function calling, structured dates, numbers and
   addresses, confirmation and correction, long-call state, agent handoffs,
   call termination, pronunciation dictionaries, speech-recognition keyword
   boosting, accents, noise, and language switching.
6. Understand telephony interfaces including SIP, RTP, and DTMF; voicemail and
   answering-machine detection; outbound calls; and transfer to a human with
   appropriate context and consent.
7. Evaluate with simulated callers and production metrics; diagnose using
   authorized traces and recordings; plan guardrails, concurrency, scaling,
   and cost per minute.

**Practice:** Prototype a synthetic call flow: audio input → speech-to-text →
Claude-based dialogue and approved tools → text-to-speech → audio output.
Use providers and integrations that support the required features; do not
assume a model offers native real-time audio. Handle interruptions, failed
transcription, tool timeouts, silence, and handoff to a human. Obtain
appropriate consent and use synthetic recordings for development.

**In this repository:** there is no voice lab. Reuse the support desk's escalation and outage behaviour from [Release and roll back the lab](../how-to-guides/operate-the-lab.md) as the human-handoff pattern.

**Latency budget template:** fill in measured values; the figures below are
placeholders to replace, not benchmarks.

| Stage | Budget (ms) | Measured p50 / p95 |
| --- | ---: | --- |
| Endpointing (caller stops speaking to transcript final) | _set_ | |
| Language model time to first token | _set_ | |
| Tool call, if any | _set_ | |
| Text-to-speech time to first audio | _set_ | |
| **Voice-to-voice total** | _set_ | |

Agree the total with the support manager before building, and test it on the
slowest realistic path, not only the average.

**Evidence:** A diagram and runnable or simulated flow, a test set covering
accent/noise and interruption cases, end-to-end latency measurements, a
privacy and consent plan, and a pilot recommendation. Compare task completion,
handoff rate, and user experience to the existing process; measure fairness
across relevant groups where data collection is appropriate and consented.

## Step 14: Prepare for Forward Deployed Engineer interviews

**Outcome:** Explain customer impact and technical tradeoffs with evidence,
including what did not work.

**Prepare for three common formats:** coding with AI agents to build and debug
a feature; AI system design with quality, latency, cost, and security
tradeoffs; and customer scenarios requiring discovery, measurable success
criteria, and a clear recommendation. Interview formats vary by employer.

**Practice:** Deliver a discovery role-play, a scoped technical proposal, an
architecture walkthrough, a short demo, and an executive readout. Use the
independent capstone to explain design decisions, evaluation, security,
rollout, adoption, and a failure or post-mortem. Practice answering questions
about ambiguous stakeholder requests and when not to use an agent.

**Evidence:** A public project using cleared or synthetic material, a handoff
pack, a five-minute demo, and peer feedback on both technical reasoning and
customer communication. See the [skills and portfolio reference](../reference/fde-ai-architect-skills.md).

**In this repository:** Score yourself with the [interview practice rubric](../reference/fde-interview-rubric.md), the [competency matrix](../reference/fde-competency-matrix.md) and the [engagement lifecycle](../explanation/fde-engagement-lifecycle.md).
