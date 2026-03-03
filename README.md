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
<!-- Last updated: 2026-03-03 17:48 UTC | Region: us-east-1 -->

## AWS Bedrock On-Demand Token Pricing

> **Project Mantle** is Amazon Bedrock's OpenAI-compatible endpoint, enabling the Chat Completions and Responses APIs with models such as `openai.gpt-oss-20b` and `openai.gpt-oss-120b`. See the [bedrock-mantle docs](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-mantle.html) for details.

| Provider | Model | Input ($/1K tokens) | Output ($/1K tokens) | Input ($/1M tokens) | Output ($/1M tokens) |
|----------|-------|--------------------:|---------------------:|--------------------:|---------------------:|
| Anthropic | Claude 2.0 | $0.008000 | — | $8.0000 | — |
| Anthropic | Claude 2.1 | $0.008000 | — | $8.0000 | — |
| Anthropic | Claude 3 Haiku | $0.000250 | — | $0.2500 | — |
| Anthropic | Claude 3 Sonnet | $0.003000 | — | $3.0000 | — |
| Anthropic | Claude Instant | $0.000800 | — | $0.8000 | — |
| DeepSeek | DeepSeek v3.2 | $0.000620 | $0.003237 | $0.6200 | $3.2375 |
| DeepSeek | R1 | $0.001350 | $0.005400 | $1.3500 | $5.4000 |
| Google | Gemma 3 12B | $0.000050 | $0.000290 | $0.0500 | $0.2900 |
| Google | Gemma 3 27B | $0.000230 | $0.000190 | $0.2300 | $0.1900 |
| Google | Gemma 3 4B | $0.000020 | $0.000140 | $0.0200 | $0.1400 |
| Kimi AI | Kimi K2 Thinking | $0.000300 | $0.004380 | $0.3000 | $4.3800 |
| Meta | Llama 3 70B | $0.002650 | $0.003500 | $2.6500 | $3.5000 |
| Meta | Llama 3 8B | $0.000300 | $0.000600 | $0.3000 | $0.6000 |
| Meta | Llama 3.1 70B | $0.000720 | $0.000720 | $0.7200 | $0.7200 |
| Meta | Llama 3.1 70B Latency Optimized | $0.000900 | $0.000900 | $0.9000 | $0.9000 |
| Meta | Llama 3.1 8B | $0.000220 | $0.000220 | $0.2200 | $0.2200 |
| Meta | Llama 3.2 11B | $0.000160 | $0.000160 | $0.1600 | $0.1600 |
| Meta | Llama 3.2 1B | $0.000100 | $0.000100 | $0.1000 | $0.1000 |
| Meta | Llama 3.2 3B | $0.000150 | $0.000150 | $0.1500 | $0.1500 |
| Meta | Llama 3.2 90B | $0.000720 | $0.000720 | $0.7200 | $0.7200 |
| Meta | Llama 3.3 70B | $0.000720 | $0.000720 | $0.7200 | $0.7200 |
| Meta | Llama 4 Maverick 17B | $0.000240 | $0.000970 | $0.2400 | $0.9700 |
| Meta | Llama 4 Scout 17B | $0.000170 | $0.000660 | $0.1700 | $0.6600 |
| Minimax AI | Minimax M2 | $0.000520 | $0.000600 | $0.5200 | $0.6000 |
| Minimax AI | Minimax M2.1 | $0.000150 | $0.000600 | $0.1500 | $0.6000 |
| Mistral | Magistral Small 1.2 | $0.000880 | $0.000750 | $0.8800 | $0.7500 |
| Mistral | Ministral 14B 3.0 | $0.000200 | $0.000100 | $0.2000 | $0.1000 |
| Mistral | Ministral 3B 3.0 | $0.000100 | $0.000100 | $0.1000 | $0.1000 |
| Mistral | Ministral 8B 3.0 | $0.000070 | $0.000260 | $0.0700 | $0.2600 |
| Mistral | Mistral 7B | $0.000150 | $0.000200 | $0.1500 | $0.2000 |
| Mistral | Mistral Large | $0.004000 | $0.012000 | $4.0000 | $12.0000 |
| Mistral | Mistral Large 3 | $0.000500 | $0.001500 | $0.5000 | $1.5000 |
| Mistral | Mistral Small | $0.001000 | $0.003000 | $1.0000 | $3.0000 |
| Mistral | Mixtral 8x7B | $0.000450 | $0.000700 | $0.4500 | $0.7000 |
| Mistral | Pixtral Large 25.02 | $0.002000 | $0.006000 | $2.0000 | $6.0000 |
| Mistral | Voxtral Mini 1.0 | $0.000040 | $0.000070 | $0.0400 | $0.0700 |
| Mistral | Voxtral Small 1.0 | $0.000100 | $0.000300 | $0.1000 | $0.3000 |
| Mistral AI | Devstral | $0.000200 | $0.001000 | $0.2000 | $1.0000 |
| Moonshot AI | Kimi K2.5 | $0.000300 | $0.005250 | $0.3000 | $5.2500 |
| Nvidia | Nemotron Nano 3 30B | $0.000030 | $0.000420 | $0.0300 | $0.4200 |
| Nvidia | NVIDIA Nemotron Nano 2 | $0.000110 | $0.000120 | $0.1100 | $0.1200 |
| Nvidia | NVIDIA Nemotron Nano 2 VL | $0.000200 | $0.001050 | $0.2000 | $1.0500 |
| OpenAI | GPT OSS Safeguard 120B | $0.000150 | $0.000300 | $0.1500 | $0.3000 |
| OpenAI | GPT OSS Safeguard 20B | $0.000070 | $0.000350 | $0.0700 | $0.3500 |
| OpenAI | gpt-oss-120b | $0.000262 | $0.000300 | $0.2625 | $0.3000 |
| OpenAI | gpt-oss-20b | $0.000035 | $0.000300 | $0.0350 | $0.3000 |
| Qwen | Qwen3 32B | $0.000075 | $0.000300 | $0.0750 | $0.3000 |
| Qwen | Qwen3 Coder 30B A3B | $0.000075 | $0.000300 | $0.0750 | $0.3000 |
| Qwen | Qwen3 Coder Next | $0.000875 | $0.001200 | $0.8750 | $1.2000 |
| Qwen | Qwen3 Next 80B A3B | $0.000260 | $0.002100 | $0.2600 | $2.1000 |
| Qwen | Qwen3 VL 235B A22B | $0.000260 | $0.004660 | $0.2600 | $4.6600 |
| Unknown | Nova 2.0 Lite | $0.000577 | $0.002750 | $0.5775 | $2.7500 |
| Unknown | Nova 2.0 Omni | $0.000600 | $0.022000 | $0.6000 | $22.0000 |
| Unknown | Nova 2.0 Pro | $0.000687 | $0.019250 | $0.6875 | $19.2500 |
| Unknown | Nova Lite | $0.000060 | $0.000240 | $0.0600 | $0.2400 |
| Unknown | Nova Micro | $0.000035 | $0.000140 | $0.0350 | $0.1400 |
| Unknown | Nova Premier | $0.004375 | $0.012500 | $4.3750 | $12.5000 |
| Unknown | Nova Pro | $0.000800 | $0.005600 | $0.8000 | $5.6000 |
| Unknown | Nova Pro Latency Optimized | $0.001000 | $0.004000 | $1.0000 | $4.0000 |
| Unknown | Nova Sonic | $0.003400 | $0.000240 | $3.4000 | $0.2400 |
| Unknown | Nova Sonic 2.0 | $0.003000 | $0.002750 | $3.0000 | $2.7500 |
| Unknown | Titan Embeddings G1 Image | $0.000800 | — | $0.8000 | — |
| Unknown | Titan Embeddings G1 Text | $0.000100 | — | $0.1000 | — |
| Unknown | Titan Text G1 Express | $0.000200 | $0.000600 | $0.2000 | $0.6000 |
| Unknown | Titan Text G1 Lite | $0.000150 | $0.000200 | $0.1500 | $0.2000 |
| Unknown | Titan Text G1 Premier | $0.000500 | $0.001500 | $0.5000 | $1.5000 |
| Unknown | TitanEmbeddingsV2-Text-input | $0.000020 | — | $0.0200 | — |
| Z AI | GLM 4.7 | $0.001050 | $0.001100 | $1.0500 | $1.1000 |
| Z AI | GLM 4.7 Flash | $0.000122 | $0.000400 | $0.1225 | $0.4000 |

<!-- PRICING_TABLE_END -->
