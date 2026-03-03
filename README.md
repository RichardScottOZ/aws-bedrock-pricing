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
<!-- Last updated: 2026-03-03 21:33 UTC | Regions: us-east-1, us-west-2, eu-west-1, ap-northeast-1, ap-southeast-2 -->

## AWS Bedrock On-Demand Token Pricing

> **Project Mantle** is Amazon Bedrock's OpenAI-compatible endpoint, enabling the Chat Completions and Responses APIs with models such as `openai.gpt-oss-20b` and `openai.gpt-oss-120b`. See the [bedrock-mantle docs](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-mantle.html) for details.

| Provider | Model | Input ($/1M tokens) | Output ($/1M tokens) |
|----------|-------|--------------------:|---------------------:|
| Amazon | Nova 2.0 Lite | $0.3300 | $1.3750 |
| Amazon | Nova 2.0 Omni | $0.6000 | $1.4000 |
| Amazon | Nova 2.0 Pro | $0.6875 | $5.5000 |
| Amazon | Nova Lite | $0.0600 | $0.2400 |
| Amazon | Nova Micro | $0.0350 | $0.1400 |
| Amazon | Nova Premier | $1.2500 | $6.2500 |
| Amazon | Nova Pro | $0.4000 | $3.2000 |
| Amazon | Nova Pro Latency Optimized | $1.0000 | $4.0000 |
| Amazon | Nova Sonic | $0.0600 | $13.6000 |
| Amazon | Nova Sonic 2.0 | $0.3300 | $12.0000 |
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
| Anthropic | Claude | $8.0000 | $24.0000 |
| Anthropic | Claude (100K) | $22.0400 | $65.3600 |
| Anthropic | Claude 3 Haiku | $0.2500 | $1.2500 |
| Anthropic | Claude 3 Opus | $15.0000 | $75.0000 |
| Anthropic | Claude 3 Sonnet | $3.0000 | $15.0000 |
| Anthropic | Claude 3.5 Haiku | $0.8000 | $4.0000 |
| Anthropic | Claude 3.5 Sonnet | $3.0000 | $15.0000 |
| Anthropic | Claude 3.5 Sonnet v2 | $3.0000 | $15.0000 |
| Anthropic | Claude 3.7 Sonnet | $3.0000 | $15.0000 |
| Anthropic | Claude Haiku 4.5 | $1.1000 | $5.5000 |
| Anthropic | Claude Instant | $0.8000 | $2.4000 |
| Anthropic | Claude Instant (100K) | $3.2600 | $11.0200 |
| Anthropic | Claude Opus 4 | $15.0000 | $75.0000 |
| Anthropic | Claude Opus 4.1 | $15.0000 | $75.0000 |
| Anthropic | Claude Opus 4.5 | $5.5000 | $27.5000 |
| Anthropic | Claude Opus 4.6 | $5.5000 | $27.5000 |
| Anthropic | Claude Sonnet 4 | $3.0000 | $15.0000 |
| Anthropic | Claude Sonnet 4.5 | $3.3000 | $16.5000 |
| Anthropic | Claude Sonnet 4.6 | $3.3000 | $16.5000 |
| Cohere | Cohere Command R | $0.5000 | $1.5000 |
| Cohere | Cohere Command R+ | $3.0000 | $15.0000 |
| Cohere | Cohere Embed 3 Model - English | $0.1000 | — |
| Cohere | Cohere Embed 4 Model | $0.1200 | — |
| Cohere | Cohere Embed Model 3 - Multilingual | $0.1000 | — |
| Cohere | Cohere Generate Model - Command | $1.0000 | $2.0000 |
| Cohere | Cohere Generate Model - Command-Light | $0.3000 | $0.6000 |
| DeepSeek | DeepSeek V3.1 | $1.0150 | $0.8400 |
| DeepSeek | DeepSeek v3.2 | $0.3100 | $0.9250 |
| DeepSeek | R1 | $1.3500 | $5.4000 |
| Google | Gemma 3 12B | $0.1600 | $0.1500 |
| Google | Gemma 3 27B | $0.1200 | $0.3800 |
| Google | Gemma 3 4B | $0.0400 | $0.0400 |
| Kimi AI | Kimi K2 Thinking | $1.0500 | $1.2500 |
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
| Meta | Llama 3.3 70B Custom | $0.7200 | $0.7200 |
| Meta | Llama 4 Maverick 17B | $0.2400 | $0.9700 |
| Meta | Llama 4 Scout 17B | $0.1700 | $0.6600 |
| Meta | Meta Llama 2 Chat 13B | $0.7500 | $1.0000 |
| Meta | Meta Llama 2 Chat 70B | $1.9500 | $2.5600 |
| Minimax AI | Minimax M2 | $0.3000 | $1.2000 |
| Minimax AI | Minimax M2.1 | $0.1500 | $0.6000 |
| Mistral | Magistral Small 1.2 | $0.2500 | $2.6300 |
| Mistral | Ministral 14B 3.0 | $0.1000 | $0.3500 |
| Mistral | Ministral 3B 3.0 | $0.0500 | $0.1700 |
| Mistral | Ministral 8B 3.0 | $0.1500 | $0.0700 |
| Mistral | Mistral 7B | $0.1500 | $0.2000 |
| Mistral | Mistral Large | $4.0000 | $12.0000 |
| Mistral | Mistral Large 2407 | $2.0000 | $6.0000 |
| Mistral | Mistral Large 3 | $0.2500 | $0.7500 |
| Mistral | Mistral Small | $1.0000 | $3.0000 |
| Mistral | Mixtral 8x7B | $0.4500 | $0.7000 |
| Mistral | Pixtral Large 25.02 | $2.0000 | $6.0000 |
| Mistral | Voxtral Mini 1.0 | $0.0200 | $0.0400 |
| Mistral | Voxtral Small 1.0 | $0.0500 | $0.5200 |
| Mistral AI | Devstral | $0.7000 | $2.0000 |
| Moonshot AI | Kimi K2.5 | $0.6000 | $1.5000 |
| Nvidia | Nemotron Nano 3 30B | $0.0600 | $0.2400 |
| Nvidia | NVIDIA Nemotron Nano 2 | $0.0600 | $0.2300 |
| Nvidia | NVIDIA Nemotron Nano 2 VL | $0.3500 | $0.3000 |
| OpenAI | GPT OSS Safeguard 120B | $0.0700 | $0.6000 |
| OpenAI | GPT OSS Safeguard 20B | $0.0300 | $0.2000 |
| OpenAI | gpt-oss-120b | $0.1500 | $0.6000 |
| OpenAI | gpt-oss-20b | $0.1225 | $0.1500 |
| Qwen | Qwen3 235B A22B 2507 | $0.1100 | $1.5400 |
| Qwen | Qwen3 32B | $0.2625 | $1.0500 |
| Qwen | Qwen3 Coder 30B A3B | $0.2625 | $1.0500 |
| Qwen | Qwen3 Coder 480B A35B | $0.7875 | $0.9000 |
| Qwen | Qwen3 Coder Next | $0.2500 | $2.1000 |
| Qwen | Qwen3 Next 80B A3B | $0.0700 | $0.6000 |
| Qwen | Qwen3 VL 235B A22B | $0.5300 | $1.3300 |
| TwelveLabs | TwelveLabs Pegasus 1.2 | — | $7.5000 |
| Writer | Palmyra X4 | $2.5000 | $10.0000 |
| Writer | Palmyra X5 | $0.6000 | $6.0000 |
| Z AI | GLM 4.7 | $0.3000 | $2.2000 |
| Z AI | GLM 4.7 Flash | $0.0700 | $0.7000 |

<!-- PRICING_TABLE_END -->
