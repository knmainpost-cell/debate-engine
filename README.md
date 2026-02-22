# Multi-Model Debate Engine

> Structured AI debates for complex decisions. 5 expert agents debate in parallel, Gemini synthesizes.

## What it does

Instead of asking one AI for advice, this engine asks 5 AI agents playing different expert roles (CFO, CMO, CTO, Investor, Devil's Advocate) to debate your question. A synthesis model then weighs their arguments and gives you a structured decision brief.

## Why

Single AI responses suffer from sycophancy and confirmation bias. Structured debate surfaces contradictions and edge cases that one-model prompting misses.

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env  # add your API keys
python debate_engine.py --question 'Should we raise prices by 20%?'
```

## Example output

```
============================================================
DEBATE: Should we raise prices by 20%?
Experts: 5 agents via deepseek/deepseek-chat
Synthesis: google/gemini-2.0-flash
============================================================

Running expert analyses in parallel...
  → CFO... done
  → CMO... done
  → CTO... done
  → Investor... done
  → Devil's Advocate... done

Synthesizing...

============================================================
SYNTHESIS:
============================================================
## Decision Brief: Price Increase by 20%

**SUMMARY — Key Points of Agreement/Disagreement**
- Agreement: Customer segmentation matters; premium positioning must be supported by value delivery
- Disagreement: CFO sees margin expansion, CMO warns of churn risk
- Divergence: Investor bullish on NRR impact; Devil's Advocate questions timing

**KEY RISKS**
1. Customer churn in price-sensitive segments (estimated 8-15%)
2. Competitive response — lower-cost alternatives gain share
3. Sales cycle lengthening during transition period

**KEY OPPORTUNITIES**
1. Revenue uplift of ~12-18% net of churn
2. Brand repositioning as premium provider
3. Margin expansion enabling R&D investment

**DECISION: Proceed with phased implementation — MEDIUM confidence**
Recommend 10% immediate + 10% in 6 months, grandfathering top 20% of accounts.

**CONDITIONS that would change this:**
- If churn in pilot exceeds 12% → pause and revert
- If competitor cuts prices → delay second tranche
```

## CLI Options

```bash
python debate_engine.py --question "..." [OPTIONS]

Options:
  --expert-provider   deepseek | openai | google | groq  (default: deepseek)
  --expert-model      override model name
  --synthesis-provider deepseek | openai | google | groq (default: google)
  --synthesis-model   override model name
  --output FILE       save result as markdown
```

## Models used (configurable)

| Role | Default Provider | Default Model |
|------|-----------------|---------------|
| Expert agents (parallel) | deepseek | deepseek-chat |
| Synthesis | google | gemini-2.0-flash |

You can swap to any supported provider via CLI flags or env vars.

## API Keys

Get keys from:
- **DeepSeek**: platform.deepseek.com (cheapest, ~$0.001/debate)
- **Google Gemini**: aistudio.google.com (free tier available)
- **OpenAI**: platform.openai.com
- **Groq**: console.groq.com (free tier available)

## Use as a library

```python
import asyncio
from debate_engine import run_debate

result = asyncio.run(run_debate(
    question="Should we enter the European market?",
    expert_provider="deepseek",
    synthesis_provider="google",
    output_file="debate_output.md",
))

print(result["synthesis"])
```

## Built by

Neal Khis, CEO of AC Solutions — used internally for every major company decision.
https://nealkhis.com

## License

MIT
