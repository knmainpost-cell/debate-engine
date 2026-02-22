#!/usr/bin/env python3
"""
Multi-Model Debate Engine
=========================
Structured AI debates for complex decisions.

Instead of asking one AI, this engine sends your question to multiple AI agents
playing different expert roles (CFO, CMO, CTO, Investor, Devil's Advocate) in parallel,
then synthesizes their arguments into a structured decision brief.

Usage:
    python debate_engine.py --question "Should we raise prices by 20%?"
    python debate_engine.py --question "..." --roles CFO CMO CTO --synthesis gemini

Requirements:
    pip install -r requirements.txt
    cp .env.example .env  # add your API keys
"""

import asyncio
import argparse
import os
import json
import sys
from datetime import datetime
from typing import Optional

try:
    import httpx
except ImportError:
    print("Missing dependency: pip install httpx")
    sys.exit(1)

# ── Config ────────────────────────────────────────────────────────────────────

DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
GOOGLE_API_KEY   = os.environ.get("GOOGLE_API_KEY", "")
OPENAI_API_KEY   = os.environ.get("OPENAI_API_KEY", "")
GROQ_API_KEY     = os.environ.get("GROQ_API_KEY", "")

DEFAULT_EXPERT_MODEL   = os.environ.get("DEFAULT_EXPERT_MODEL", "deepseek-chat")
DEFAULT_SYNTHESIS_MODEL = os.environ.get("DEFAULT_SYNTHESIS_MODEL", "gemini-2.0-flash")

DEFAULT_ROLES = [
    ("CFO",              "You are a Chief Financial Officer. Focus on unit economics, cash flow, payback period, and financial risk. Be conservative and data-driven."),
    ("CMO",              "You are a Chief Marketing Officer. Focus on customer perception, market positioning, competitive response, and demand elasticity."),
    ("CTO",              "You are a Chief Technology Officer. Focus on technical feasibility, implementation risk, scalability, and product implications."),
    ("Investor",         "You are a growth-stage VC investor. Focus on ARR impact, NRR, churn risk, and whether this move increases or decreases company valuation."),
    ("Devil's Advocate", "You are a Devil's Advocate. Your job is to find every flaw, risk, and counterargument. Be critical and contrarian."),
]

# ── Provider clients ──────────────────────────────────────────────────────────

async def call_deepseek(prompt: str, model: str = "deepseek-chat") -> str:
    if not DEEPSEEK_API_KEY:
        return "[SKIP: DEEPSEEK_API_KEY not set]"
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post(
            "https://api.deepseek.com/chat/completions",
            headers={"Authorization": f"Bearer {DEEPSEEK_API_KEY}", "Content-Type": "application/json"},
            json={"model": model, "messages": [{"role": "user", "content": prompt}], "max_tokens": 1200},
        )
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"].strip()


async def call_google(prompt: str, model: str = "gemini-2.0-flash") -> str:
    if not GOOGLE_API_KEY:
        return "[SKIP: GOOGLE_API_KEY not set]"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={GOOGLE_API_KEY}"
    async with httpx.AsyncClient(timeout=90) as client:
        r = await client.post(
            url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
        )
        r.raise_for_status()
        return r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()


async def call_openai(prompt: str, model: str = "gpt-4o-mini") -> str:
    if not OPENAI_API_KEY:
        return "[SKIP: OPENAI_API_KEY not set]"
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"},
            json={"model": model, "messages": [{"role": "user", "content": prompt}], "max_tokens": 1200},
        )
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"].strip()


async def call_groq(prompt: str, model: str = "llama-3.3-70b-versatile") -> str:
    if not GROQ_API_KEY:
        return "[SKIP: GROQ_API_KEY not set]"
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"},
            json={"model": model, "messages": [{"role": "user", "content": prompt}], "max_tokens": 1200},
        )
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"].strip()


async def call_model(prompt: str, provider: str = "deepseek", model: Optional[str] = None) -> str:
    """Route to the correct provider."""
    if provider == "deepseek":
        return await call_deepseek(prompt, model or "deepseek-chat")
    elif provider == "google":
        return await call_google(prompt, model or "gemini-2.0-flash")
    elif provider == "openai":
        return await call_openai(prompt, model or "gpt-4o-mini")
    elif provider == "groq":
        return await call_groq(prompt, model or "llama-3.3-70b-versatile")
    else:
        raise ValueError(f"Unknown provider: {provider}")


# ── Core logic ────────────────────────────────────────────────────────────────

async def run_expert(question: str, role_name: str, role_system: str,
                     provider: str = "deepseek", model: Optional[str] = None) -> dict:
    """Run a single expert agent."""
    prompt = f"""{role_system}

QUESTION FOR DEBATE:
{question}

Give your expert analysis in 200-350 words. Be specific, use numbers where possible.
State your RECOMMENDATION clearly at the end (one sentence starting with 'RECOMMENDATION:').
"""
    print(f"  → {role_name}...", end=" ", flush=True)
    try:
        response = await call_model(prompt, provider, model)
        print("done")
        return {"role": role_name, "analysis": response, "error": None}
    except Exception as e:
        print(f"ERROR: {e}")
        return {"role": role_name, "analysis": "", "error": str(e)}


async def synthesize(question: str, expert_outputs: list[dict],
                     provider: str = "google", model: Optional[str] = None) -> str:
    """Synthesize expert arguments into a decision brief."""
    debate_text = "\n\n".join(
        f"## {e['role']}\n{e['analysis']}" for e in expert_outputs if e['analysis']
    )
    prompt = f"""You are a strategic synthesis model. You have received analyses from {len(expert_outputs)} expert AI agents on the following question:

QUESTION: {question}

EXPERT ANALYSES:
{debate_text}

Your task:
1. SUMMARY: Identify the 3 most important points of agreement and disagreement
2. KEY RISKS: Top 3 risks mentioned across experts
3. KEY OPPORTUNITIES: Top 3 opportunities mentioned
4. DECISION: Give a clear RECOMMENDATION with confidence level (High/Medium/Low)
5. CONDITIONS: What conditions would change this recommendation?

Format as a structured decision brief. Be decisive, not wishy-washy.
"""
    return await call_model(prompt, provider, model)


async def run_debate(
    question: str,
    roles: Optional[list] = None,
    expert_provider: str = "deepseek",
    expert_model: Optional[str] = None,
    synthesis_provider: str = "google",
    synthesis_model: Optional[str] = None,
    output_file: Optional[str] = None,
) -> dict:
    """
    Run a full debate: parallel expert analysis → synthesis.

    Returns dict with keys: question, expert_outputs, synthesis, timestamp
    """
    roles = roles or DEFAULT_ROLES
    expert_model = expert_model or DEFAULT_EXPERT_MODEL
    synthesis_model = synthesis_model or DEFAULT_SYNTHESIS_MODEL

    print(f"\n{'='*60}")
    print(f"DEBATE: {question[:80]}...")
    print(f"Experts: {len(roles)} agents via {expert_provider}/{expert_model}")
    print(f"Synthesis: {synthesis_provider}/{synthesis_model}")
    print(f"{'='*60}\n")

    print("Running expert analyses in parallel...")
    tasks = [
        run_expert(question, role_name, role_system, expert_provider, expert_model)
        for role_name, role_system in roles
    ]
    expert_outputs = await asyncio.gather(*tasks)

    print("\nSynthesizing...")
    synthesis = await synthesize(question, list(expert_outputs), synthesis_provider, synthesis_model)

    result = {
        "question": question,
        "timestamp": datetime.utcnow().isoformat(),
        "expert_outputs": list(expert_outputs),
        "synthesis": synthesis,
    }

    # Print synthesis
    print(f"\n{'='*60}")
    print("SYNTHESIS:")
    print(f"{'='*60}")
    print(synthesis)

    # Save to file if requested
    if output_file:
        with open(output_file, "w", encoding="utf-8") as f:
            md = f"# Debate: {question}\n\n"
            md += f"*{result['timestamp']}*\n\n"
            for e in expert_outputs:
                md += f"## {e['role']}\n\n{e['analysis']}\n\n"
            md += f"## Synthesis\n\n{synthesis}\n"
            f.write(md)
        print(f"\nSaved to: {output_file}")

    return result


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Multi-Model Debate Engine — structured AI debates for complex decisions"
    )
    parser.add_argument("--question", "-q", required=True, help="The question or decision to debate")
    parser.add_argument("--output", "-o", help="Save output to this markdown file")
    parser.add_argument("--expert-provider", default="deepseek", choices=["deepseek", "openai", "google", "groq"])
    parser.add_argument("--expert-model", default=None)
    parser.add_argument("--synthesis-provider", default="google", choices=["deepseek", "openai", "google", "groq"])
    parser.add_argument("--synthesis-model", default=None)
    args = parser.parse_args()

    asyncio.run(run_debate(
        question=args.question,
        expert_provider=args.expert_provider,
        expert_model=args.expert_model,
        synthesis_provider=args.synthesis_provider,
        synthesis_model=args.synthesis_model,
        output_file=args.output,
    ))


if __name__ == "__main__":
    main()
