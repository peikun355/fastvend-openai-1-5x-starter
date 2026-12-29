# FastVend OpenAI & Codex CLI Starter (1/5 Official Pricing)

Drop-in templates and cost benchmarks for running **Cursor, Cline, Roo Code, Codex CLI, n8n, and Python OpenAI SDK** at **1/5 of standard GPT-4o / flagship rates** (from **$0.51 / $2.04 per 1M tokens** effective).

- **Instant Prepaid Key Checkout**: [fastvend.tavonilo.com](https://fastvend.tavonilo.com/)
- **Interactive 1/5 Savings Calculator**: [bench.tavonilo.com](https://bench.tavonilo.com/)
- **Engineering Cost Breakdown**: [blog.tavonilo.com](https://blog.tavonilo.com/post/cut-openai-cursor-codex-api-costs-by-80pct-prepaid-1-5)

## Quick Price Math

| Tier | Pay | Prepaid Balance | Effective `gpt-6-luna` Rate | Savings vs $2.50/$10.00 |
|---|---|---|---|---|
| Starter | $9.90 | $25.00 | $0.73 / $2.93 per 1M | ~71% Off |
| Pro | $29.00 | $90.00 | $0.60 / $2.38 per 1M | ~76% Off |
| Scale | $69.00 | $250.00 | **$0.51 / $2.04 per 1M** | **~80% Off (1/5 Official)** |

## 1. Codex CLI (`~/.codex/config.toml`)

```toml
model_provider = "fastvend"
model = "gpt-6-luna"

[model_providers.fastvend]
name = "FastVend"
base_url = "https://fastvend.tavonilo.com/v1"
env_key = "FASTVEND_API_KEY"
wire_api = "responses"
```

## 2. Python OpenAI SDK (`python_quickstart.py`)

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://fastvend.tavonilo.com/v1",
    api_key=os.environ["FASTVEND_API_KEY"],
)

resp = client.chat.completions.create(
    model="gpt-6-luna",
    messages=[{"role": "user", "content": "Write a rate-limited async httpx fetcher in Python."}],
)
print(resp.choices[0].message.content)
```

## Related Open-Source Tools
- [B2B Contact Scraper 55-Site Blind Benchmark](https://github.com/peikun355/b2b-contact-scraper-benchmark-2026) · [Live Free Checker](https://leads.tavonilo.com/)
- [Google Maps -> Clean MX Cold Email Pipeline](https://github.com/peikun355/google-maps-to-cold-email-pipeline)
