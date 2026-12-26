# aws-bedrock-pricing

AWS Bedrock on-demand token pricing for all foundation models, including
[Project Mantle](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-mantle.html)
(Amazon Bedrock's OpenAI-compatible endpoint supporting Chat Completions and Responses APIs).

The pricing table below is automatically updated by the
[Update AWS Bedrock Pricing](.github/workflows/update-pricing.yml) workflow,
which can be triggered on demand via the GitHub Actions tab.
No AWS credentials are required — pricing data is fetched from the
[AWS public bulk pricing endpoint](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrock/current/us-east-1/index.json).

<!-- PRICING_TABLE_START -->
<!-- Last updated: 2026-12-26 04:33 UTC | Regions: us-east-1, us-west-2, eu-west-1, ap-northeast-1, ap-southeast-2 -->

## AWS Bedrock On-Demand Token Pricing

> **Project Mantle** is Amazon Bedrock's OpenAI-compatible endpoint, enabling the Chat Completions and Responses APIs with models such as `openai.gpt-oss-20b` and `openai.gpt-oss-120b`. See the [bedrock-mantle docs](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-mantle.html) for details. Prices reflect **Global Standard** on-demand rates where available (falling back to Regional Standard).

| Provider | Model | Input ($/1M tokens) | Output ($/1M tokens) |
|----------|-------|--------------------:|---------------------:|
| Amazon | Amazon Ergo 1.0 | $1.0000 | $3.0000 |
| Amazon | Nova 2.0 Lite | $0.3000 | $2.5000 |
| Amazon | Nova 2.0 Omni | $0.3000 | $2.5000 |
| Amazon | Nova 2.0 Pro | $1.2500 | $10.0000 |
| Amazon | Nova 2.5 Sonic | $0.3300 | $2.7500 |
| Amazon | Nova Lite | $0.0600 | $0.2400 |
| Amazon | Nova Micro | $0.0350 | $0.1400 |
| Amazon | Nova MME | $0.1350 | — |
| Amazon | Nova Premier | $2.5000 | $12.5000 |
| Amazon | Nova Pro | $0.8000 | $3.2000 |
| Amazon | Nova Pro Latency Optimized | $1.0000 | $4.0000 |
| Amazon | Nova Sonic | $0.0600 | $0.2400 |
| Amazon | Nova Sonic 2.0 | $0.3300 | $2.7500 |
| Amazon | Titan Embeddings G1 Image | $0.8000 | — |
| Amazon | Titan Embeddings G1 Text | $0.1000 | — |
| Amazon | Titan Text G1 Express | $0.2000 | $0.6000 |
| Amazon | Titan Text G1 Lite | $0.1500 | $0.2000 |
| Amazon | Titan Text G1 Premier | $0.5000 | $1.5000 |
| Amazon | TitanEmbeddingsV2-Text-input | $0.0200 | — |
| AI21 Labs | Jamba 1.5 Large | $2.0000 | $8.0000 |
| AI21 Labs | Jamba 1.5 Mini | $0.2000 | $0.4000 |
| AI21 Labs | Jamba-Instruct | $0.5000 | $0.7000 |
| AI21 Labs | Jurassic-2 Mid | $12.5000 | $12.5000 |
| AI21 Labs | Jurassic-2 Ultra | $18.8000 | $18.8000 |
| Anthropic | Claude Fable 5 | $10.0000 | $50.0000 |
| Anthropic | Claude Fable 5.1 | $10.0000 | $50.0000 |
| Anthropic | Claude Fable 5.2 | $8.0000 | $40.0000 |
| Anthropic | Claude Haiku 4.5 | $1.0000 | $5.0000 |
| Anthropic | Claude Haiku 5.5 | $0.1000 | $0.5000 |
| Anthropic | Claude Mythos 5 | $11.0000 | $55.0000 |
| Anthropic | Claude Mythos 5.1 | $10.0000 | $50.0000 |
| Anthropic | Claude Mythos 5.2 | $8.0000 | $40.0000 |
| Anthropic | Claude Opus 4.1 | $15.0000 | $75.0000 |
| Anthropic | Claude Opus 4.5 | $5.0000 | $25.0000 |
| Anthropic | Claude Opus 4.6 | $5.0000 | $25.0000 |
| Anthropic | Claude Opus 4.7 | $5.0000 | $25.0000 |
| Anthropic | Claude Opus 4.8 | $5.0000 | $25.0000 |
| Anthropic | Claude Opus 5 | $5.0000 | $25.0000 |
| Anthropic | Claude Opus 5.5 | $4.0000 | $20.0000 |
| Anthropic | Claude Opus 5.6 | $4.0000 | $20.0000 |
| Anthropic | Claude Sonnet 4.5 | $3.0000 | $15.0000 |
| Anthropic | Claude Sonnet 4.6 | $3.0000 | $15.0000 |
| Anthropic | Claude Sonnet 5 | $2.0000 | $10.0000 |
| Anthropic | Claude Sonnet 5.5 | $2.0000 | $10.0000 |
| Anthropic | Claude Sonnet 5.6 | $2.0000 | $10.0000 |
| Cohere | Cohere Command R | $0.5000 | $1.5000 |
| Cohere | Cohere Command R+ | $3.0000 | $15.0000 |
| Cohere | Cohere Embed 3 Model - English | $0.1000 | — |
| Cohere | Cohere Embed 4 Model | $0.1200 | — |
| Cohere | Cohere Embed Model 3 - Multilingual | $0.1000 | — |
| Cohere | Cohere Generate Model - Command | $1.0000 | $2.0000 |
| Cohere | Cohere Generate Model - Command-Light | $0.3000 | $0.6000 |
| DeepSeek | DeepSeek V3.1 | $0.5800 | $1.6800 |
| DeepSeek | DeepSeek v3.2 | $0.6200 | $1.8500 |
| DeepSeek | R1 | $1.3500 | $5.4000 |
| Google | Gemma 3 12B | $0.0900 | $0.2900 |
| Google | Gemma 3 27B | $0.2300 | $0.3800 |
| Google | Gemma 3 4B | $0.0400 | $0.0800 |
| Google | google.gemma-4-26b-a4b | $0.1300 | $0.4000 |
| Google | google.gemma-4-31b | $0.1400 | $0.4000 |
| Google | google.gemma-4-e2b | $0.0400 | $0.0800 |
| Meta | Llama 3 70B | $2.6500 | $3.5000 |
| Meta | Llama 3 8B | $0.3000 | $0.6000 |
| Meta | Llama 3.1 405B | $2.4000 | $2.4000 |
| Meta | Llama 3.1 70B | $0.7200 | $0.7200 |
| Meta | Llama 3.1 70B Latency Optimized | $0.9000 | $0.9000 |
| Meta | Llama 3.1 8B | $0.2200 | $0.2200 |
| Meta | Llama 3.2 11B | $0.1600 | $0.1600 |
| Meta | Llama 3.2 1B | $0.1000 | $0.1000 |
| Meta | Llama 3.2 3B | $0.1500 | $0.1500 |
| Meta | Llama 3.2 90B | $0.7200 | $0.7200 |
| Meta | Llama 3.3 70B | $0.7200 | $0.7200 |
| Meta | Llama 4 Maverick 17B | $0.2400 | $0.9700 |
| Meta | Llama 4 Scout 17B | $0.1700 | $0.6600 |
| Meta | Meta Llama 2 Chat 13B | $0.7500 | $1.0000 |
| Meta | Meta Llama 2 Chat 70B | $1.9500 | $2.5600 |
| Minimax AI | Minimax M2 | $0.3000 | $1.2000 |
| Minimax AI | Minimax M2.1 | $0.3000 | $1.2000 |
| Minimax AI | MiniMax M2.5 | $0.3000 | $1.2000 |
| Mistral | Magistral Small 1.2 | $0.5000 | $1.5000 |
| Mistral | Ministral 14B 3.0 | $0.2000 | $0.2000 |
| Mistral | Ministral 3B 3.0 | $0.1000 | $0.1000 |
| Mistral | Ministral 8B 3.0 | $0.1500 | $0.1500 |
| Mistral | Mistral 7B | $0.1500 | $0.2000 |
| Mistral | Mistral Large | $4.0000 | $12.0000 |
| Mistral | Mistral Large 2407 | $2.0000 | $6.0000 |
| Mistral | Mistral Large 3 | $0.5000 | $1.5000 |
| Mistral | Mistral Small | $1.0000 | $3.0000 |
| Mistral | Mixtral 8x7B | $0.4500 | $0.7000 |
| Mistral | Pixtral Large 25.02 | $2.0000 | $6.0000 |
| Mistral | Voxtral Mini 1.0 | $0.0400 | $0.0400 |
| Mistral | Voxtral Small 1.0 | $0.1000 | $0.3000 |
| Mistral AI | Devstral | $0.4000 | $2.0000 |
| Moonshot AI | Kimi K2 Thinking | $0.6000 | $2.5000 |
| Moonshot AI | Kimi K2.5 | $0.6000 | $3.0000 |
| Moonshot AI | Kimi K3 | $3.0000 | $15.0000 |
| Nvidia | Nemotron Nano 3 30B | $0.0600 | $0.2400 |
| Nvidia | NVIDIA Nemotron 3 Super 120B A12B | $0.1500 | $0.6500 |
| Nvidia | NVIDIA Nemotron Nano 2 | $0.0600 | $0.2300 |
| Nvidia | NVIDIA Nemotron Nano 2 VL | $0.2000 | $0.6000 |
| OpenAI | GPT OSS Safeguard 120B | $0.1500 | $0.6000 |
| OpenAI | GPT OSS Safeguard 20B | $0.0700 | $0.2000 |
| OpenAI | gpt-oss-120b | $0.1500 | $0.6000 |
| OpenAI | gpt-oss-20b | $0.0700 | $0.3000 |
| OpenAI | OpenAI Daybreak Blue: GPT-5.6 Sol | $5.0000 | $30.0000 |
| OpenAI | OpenAI Daybreak Blue: GPT-6 Luna | $0.1000 | $0.5000 |
| OpenAI | OpenAI Daybreak Blue: GPT-6 Sol | $2.0000 | $10.0000 |
| OpenAI | OpenAI Daybreak Red: GPT-5.6 Cyber | $12.5000 | $75.0000 |
| OpenAI | OpenAI Daybreak Red: GPT-6 Cyber | $20.0000 | $100.0000 |
| OpenAI | OpenAI Daybreak Red: GPT-6.2 Cyber | $40.0000 | $200.0000 |
| OpenAI | OpenAI GPT-5.4 | $2.7500 | $16.5000 |
| OpenAI | OpenAI GPT-5.5 | $5.5000 | $33.0000 |
| OpenAI | OpenAI GPT-5.6 Luna | $0.2000 | $1.2000 |
| OpenAI | OpenAI GPT-5.6 Sol | $5.0000 | $30.0000 |
| OpenAI | OpenAI GPT-5.6 Terra | $2.0000 | $12.0000 |
| OpenAI | OpenAI GPT-6 Astra | $10.0000 | $50.0000 |
| OpenAI | OpenAI GPT-6 Luna | $0.1000 | $0.5000 |
| OpenAI | OpenAI GPT-6 Sol | $2.0000 | $10.0000 |
| OpenAI | OpenAI GPT-6.1 Sol | $2.0000 | $10.0000 |
| OpenAI | OpenAI GPT-6.1 Terra | $1.0000 | $5.0000 |
| OpenAI | OpenAI GPT-6.2 Astra | $8.0000 | $40.0000 |
| OpenAI | OpenAI GPT-6.2 Sol | $2.0000 | $10.0000 |
| OpenAI | OpenAI GPT-6.3 Astra | $8.0000 | $40.0000 |
| Qwen | Qwen3 235B A22B 2507 | $0.2200 | $0.8800 |
| Qwen | Qwen3 32B | $0.1500 | $0.6000 |
| Qwen | Qwen3 Coder 30B A3B | $0.1500 | $0.6000 |
| Qwen | Qwen3 Coder 480B A35B | $0.4500 | $1.8000 |
| Qwen | Qwen3 Coder Next | $0.5000 | $1.2000 |
| Qwen | Qwen3 Next 80B A3B | $0.1400 | $1.2000 |
| Qwen | Qwen3 VL 235B A22B | $0.5300 | $2.6600 |
| TwelveLabs | TwelveLabs Pegasus 1.2 | — | $7.5000 |
| TwelveLabs | TwelveLabs Pegasus 1.5 | — | $7.5000 |
| Writer | Palmyra X4 | $2.5000 | $10.0000 |
| Writer | Palmyra X5 | $0.6000 | $6.0000 |
| Writer | Writer Palmyra Vision 7B | $0.1500 | $0.6000 |
| xAI | Grok 4.7 | $2.0000 | $6.0000 |
| xAI | xai.grok-4.3 | $1.2500 | $2.5000 |
| xAI | xai.grok-4.6 | $2.0000 | $6.0000 |
| Z AI | GLM 4.7 | $0.6000 | $2.2000 |
| Z AI | GLM 4.7 Flash | $0.0700 | $0.4000 |
| Z AI | GLM 5 | $1.0000 | $3.2000 |

<!-- PRICING_TABLE_END -->
