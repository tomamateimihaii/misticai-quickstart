# MisticAI Quickstart — Zero-Data-Retention AI API & Dedicated GPU Cloud

[![Website](https://img.shields.io/badge/Website-misticai.dev-7fee64?style=flat-square)](https://misticai.dev)
[![API](https://img.shields.io/badge/API-api.misticai.dev%2Fv1-7fee64?style=flat-square)](https://api.misticai.dev)
[![ZDR Proof](https://img.shields.io/badge/Privacy-Zero%20Data%20Retention-7fee64?style=flat-square)](https://misticai.dev/zdr-proof.html)

Drop-in **OpenAI** (`/v1/chat/completions`, `/v1/responses`) and **Anthropic** (`/v1/messages`) compatible AI inference API, 1-click dedicated **Hugging Face GPU deployments** (with unlimited tokens), and **Zero-KYC Solana & Base USDC billing** — engineered with strict **Zero Data Retention (0 bytes stored)**.

- **Website:** https://misticai.dev
- **Base URL:** `https://api.misticai.dev/v1`
- **Platform Overview:** https://misticai.dev/platform-overview.html
- **ZDR Technical Proof:** https://misticai.dev/zdr-proof.html
- **Comparison:** https://misticai.dev/compare.html
- **LLMs.txt:** https://misticai.dev/llms.txt

---

## Live Serverless Models

| Model ID | Context Window | Capabilities | Best For |
| --- | --- | --- | --- |
| `mistic-1-mini` | 262,144 (256K) | Tool calling, `reasoning_effort`, streaming | Flagship agentic coding, long-context analysis, uncensored chat |
| `mistic-swift` | 131,072 (128K) | Tool calling, low-latency SSE | Fast coding loops, IDE autocomplete, CLI agents |
| `qwen2.5-coder-7b-instruct` | 131,072 (128K) | Code generation, tool calling | Dedicated code edits, refactoring, lightweight agents |

New accounts start with **150,000 free tokens** (no credit card or KYC required).

---

## 1. Quickstart (cURL — OpenAI Format)

```bash
curl https://api.misticai.dev/v1/chat/completions \
  -H "Authorization: Bearer sk-ms-YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistic-1-mini",
    "messages": [{"role": "user", "content": "Write a TypeScript binary search."}],
    "stream": true
  }'
```

## 2. Anthropic `/v1/messages` Format (Claude Code / Anthropic SDKs)

```bash
export ANTHROPIC_BASE_URL="https://api.misticai.dev"
export ANTHROPIC_API_KEY="sk-ms-YOUR_API_KEY"
```

## 3. OpenCode (`~/.config/opencode/opencode.json`)

See [`configs/opencode.json`](./configs/opencode.json) for a full 128K–256K tool-calling setup.

## 4. Python (Official OpenAI SDK)

See [`examples/python_openai.py`](./examples/python_openai.py).

## 5. Dedicated Hugging Face GPUs (Unlimited Tokens)

Deploy any public or private Hugging Face GGUF or Safetensors model from single **RTX 3090 / 4090 / 5090 / L40S / A100 / H100** GPUs up to **8× H100 (640 GB)** clusters at https://misticai.dev/#/compute — billed per GPU minute with **unlimited tokens** and automatic multi-stream `hf-transfer` weight pulls.

---

## License

MIT
