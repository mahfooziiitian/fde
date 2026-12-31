# Local inference and open models

Run a model on a developer machine or an organization-controlled host, then
measure whether it meets the task's quality, speed, and operating constraints.
“Open weights” and “free” are not synonyms: review the specific model license,
hardware needs, and any restrictions on commercial use.

## What this tutorial demonstrates

The example uses [Ollama's local chat API](https://docs.ollama.com/api/chat)
to classify a synthetic support request. It demonstrates local inference, not
a production agent. A local model does not automatically make the whole
workflow private: connected tools, telemetry, plugins, and upstream gateways
may still transmit data.

## Steps

1. Install a local inference runtime using its official instructions.
2. Select a model that fits available memory and the task. Review its model
   card and license; verify quantization and context-window tradeoffs.
3. Start the model using the runtime's documented command. For Ollama, the
   command pattern is `ollama run <model-name>`.
4. Send a synthetic request to the local API:

```bash
curl http://localhost:11434/api/chat \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemma4",
    "messages": [
      {
        "role": "user",
        "content": "Classify this synthetic ticket as billing, access, or other: The demo account cannot sign in."
      }
    ],
    "stream": false
  }'
```

Replace the example model with one available in the local runtime and allowed
by its license. Ollama's API response includes timing and token-count fields
that can help compare runs.

## Compare local and hosted inference

Use the same small, versioned dataset and prompt for both model paths. Include
representative, ambiguous, and out-of-scope requests. Record:

- Task success and factual accuracy
- Structured-output validity and tool-call behavior, if applicable
- Latency and throughput on the target hardware
- Memory and power use
- Per-request hosted cost versus local infrastructure and operations cost
- Privacy, retention, license, and update requirements

Choose an acceptance threshold based on the risk of the task. A local model
that is suitable for drafting may not be suitable for making access or
financial decisions.

## Connect a local model to an agent

Keep model selection behind a narrow adapter. The harness should depend on a
chat/model interface rather than on runtime-specific HTTP details. Test
timeouts, malformed output, unavailable model servers, context limits, and
tool-call correctness before using the local model in a workflow.

Do not assume the Claude Agent SDK can target an arbitrary local model: use
only provider paths documented for that SDK. Other harnesses may support local
providers through their own adapters. See the [harness comparison
tutorial](claude-agent-sdk-and-deep-agents.md).

## Further reading

- [Ollama chat API](https://docs.ollama.com/api/chat)
- [Agent system map](../explanation/ai-engineering-frontier.md)
