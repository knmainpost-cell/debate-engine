# Example: Price Increase Debate

## Command

```bash
python debate_engine.py \
  --question "Should we raise SaaS prices by 20% for all new customers starting Q2?" \
  --output examples/price_increase_debate.md
```

## Sample Output

---

# Debate: Should we raise SaaS prices by 20% for all new customers starting Q2?

*2026-01-15T09:42:11.000000*

## CFO

A 20% price increase for new customers carries a favorable risk/reward profile from a financial standpoint. Our current gross margins sit at 72%, and even accounting for a 10-15% reduction in new customer acquisition rates, the net revenue impact is positive.

**Key numbers to consider:**
- Current ACV: $12,000 → New ACV: $14,400
- Break-even churn threshold: 17% increase in lost deals
- Payback period improvement: from 14 months to 11.6 months
- CAC remains unchanged; LTV increases by $4,800 average

The move strengthens unit economics and signals premium positioning. Cash flow improves in Month 1 of each new deal. I'd recommend a 90-day grandfather clause for pipeline deals already in negotiation.

**RECOMMENDATION:** Implement the 20% increase for new customers, with a 90-day freeze on deals already in active negotiation.

---

## CMO

A blanket 20% price hike risks two market-perception problems: (1) sticker shock at the top of funnel, and (2) resentment from prospects who discover existing customers pay less.

Our NPS of 47 suggests moderate loyalty — not strong enough to absorb a steep price jump without messaging work. Competitors Vendor A and Vendor B have been undercutting us by 15-25% in enterprise deals; a 20% increase widens that gap.

**What I'd do instead:**
- Repackage with new features/tier to justify the increase
- Lead with value story, not price change
- Consider 10% now + 10% after a value milestone

Demand elasticity in our segment is -0.8 (per our Q3 survey), meaning a 20% price increase → ~16% fewer conversions.

**RECOMMENDATION:** Proceed only if paired with a new feature tier or value messaging campaign; otherwise reduce to 10%.

---

## CTO

From a technical standpoint, this pricing change has minimal direct implications — no engineering work required to update pricing in Stripe. However, there are indirect technical considerations.

A higher price point raises customer expectations for reliability (99.9% SLA vs current 99.7%), support response time, and feature velocity. If we raise prices without shipping meaningful new capabilities, we risk a credibility gap.

My concern is that our current infrastructure cost per customer is trending up 8% YoY due to AI feature usage. At current trajectory, our gross margin will compress to 67% by Q4 regardless of the price increase. The 20% increase partially offsets this.

**RECOMMENDATION:** Support the price increase, but commit to shipping 2 significant features in Q1 to justify the new price tier before it goes live.

---

## Investor

This is a straightforward NRR play. A 20% increase on new customers — assuming no change to existing contracts — improves forward ARR without touching churn metrics for the existing base.

If your current new ARR run-rate is $2M/year and you lose 15% in conversion rate, net new ARR still grows from $2M to ~$2.04M. Not dramatic, but the compounding effect on NRR over 24 months is meaningful.

More importantly, this positions the company for a higher revenue multiple at Series B. Investors will want to see pricing power — raising prices and keeping churn flat is strong evidence of product-market fit.

**RECOMMENDATION:** Do it. Price increases that stick are the clearest signal of PMF. Monitor carefully for 60 days post-launch.

---

## Devil's Advocate

Everyone in this room is rationalizing a decision that's already been made. Let me stress-test it.

1. **You don't know your elasticity.** That -0.8 figure from the Q3 survey was self-reported intent-to-pay, not actual behavior. Real elasticity could be -1.5.

2. **Timing is wrong.** Q2 is your strongest sales quarter historically. Why risk it? If the experiment fails, you lose your best quarter.

3. **Sales team will crater.** Your reps will use the price increase as an excuse for every lost deal. Pipeline accuracy will tank for 2 quarters.

4. **Existing customers will find out.** Someone will post the new pricing on G2 or Reddit. "We charge new customers 20% more" becomes a trust issue.

5. **No rollback plan.** Once you raise prices, you can't quietly lower them without signaling desperation.

**RECOMMENDATION:** Do NOT raise prices in Q2. Run a 30-day A/B test on 20% of inbound leads first to get real elasticity data.

---

## Synthesis

### Decision Brief: 20% Price Increase for New Customers (Q2)

**SUMMARY**

*Points of Agreement:*
- The math supports a price increase at current margins
- Value messaging and feature packaging must accompany any increase
- Monitoring and rollback triggers are essential

*Points of Disagreement:*
- CFO and Investor are bullish; CMO and Devil's Advocate urge caution
- Timing (Q2 = best sales quarter) is contested
- Real demand elasticity is unknown

**KEY RISKS**
1. Conversion rate drop exceeding 15%, offsetting margin gains
2. Sales team using price as excuse for lost deals (pipeline opacity)
3. Existing customers discovering pricing disparity → trust damage

**KEY OPPORTUNITIES**
1. Direct LTV improvement of ~$4,800 per new customer
2. Stronger unit economics → better Series B positioning
3. Premium brand signal if paired with feature launch

**DECISION: Phased test recommended — MEDIUM confidence**

Run a 60-day A/B test: offer new pricing to 50% of inbound leads while holding existing pricing for the other 50%. If conversion delta is <12%, roll out universally in Q3 (not Q2). This preserves your strongest sales quarter while gathering real elasticity data.

**CONDITIONS that would change this:**
- If A/B shows <8% conversion drop → accelerate to full rollout
- If competitor raises prices → fast-follow immediately
- If Q1 ARR misses plan by >10% → cancel the increase entirely
