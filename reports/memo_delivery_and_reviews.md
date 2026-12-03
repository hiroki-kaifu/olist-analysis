# Memo: What Drives Negative Reviews — Slow Delivery or Missed Delivery Dates?

**To:** Operations leadership
**From:** Hiroki Kaifu
**Data:** Olist delivered orders with a review, 2016–2018 (n = 95,824)
**Metric:** Low-score rate = share of orders with a 1–2 star review (currently 12.8%)

---

## Summary

Missing the estimated delivery date appears to matter much more than delivery time itself. Extending estimated dates across the board is likely to help only a little, because estimates are already conservative. The data suggest focusing on **reducing late deliveries, starting with Rio de Janeiro (RJ)**, and **testing later estimates only in the Northeast states** where lateness is most common.

## Key findings

1. **Lateness matters more than delivery time.**
   Among orders delivered in 8–16 days, late orders had a low-score rate of 37% vs. 9% for on-time orders (+28 percentage points, pp), with nearly identical average delivery times. The pattern holds at every delivery time from 8 to 40 days (Figure 1). Among on-time orders, longer delivery is also associated with more low scores, but the effect is smaller.

2. **Estimates are already conservative, so extending them has limited room.**
   The median order arrives 12 days before its estimated date, and only 6.7% of orders are late. Most late orders (71%) are 4+ days late. Pushing all estimates back by 3 days would reduce the low-score rate by an estimated **0.4–1.1 pp**.

3. **Removing lateness has more potential.**
   If late orders received scores like on-time orders, the low-score rate would fall by up to **3.5 pp**.

4. **Lateness is concentrated by region, in two different ways.**

   | Group | Late rate | Share of all late orders | Implication |
   |---|---|---|---|
   | SP and RJ | 4.4% and 11.9% | 51% | Most late orders by volume; RJ combines high volume with a high late rate |
   | Northeast (AL, MA, SE, PI, CE) | 14–21% | 8% | Highest late rates, but few orders |

## Recommendations

1. **Prioritize reducing late deliveries in RJ.** It has about 12,000 orders and a late rate nearly three times that of SP, so improvements there would affect the largest number of late orders.
2. **Consider testing later estimated dates only in the Northeast states.** Late rates there are highest, and limiting the change to a small share of orders keeps the risk to sales low.
3. **Avoid extending estimates for all orders.** The expected benefit is small, and longer displayed estimates may discourage purchases.

## Limitations

- **Association, not causation.** This is observational data; the estimates above assume that orders moved from "late" to "on time" would be rated like on-time orders.
- **Effect on purchases is unknown.** This data cannot measure how longer estimated dates would affect conversion.
- **Regional differences have many possible causes** (distance from sellers, product mix, carrier networks), which this analysis does not separate.

## Suggested next steps

- Identify which sellers, routes, or product categories account for most late deliveries in RJ.
- Measure how distance between seller and customer relates to lateness.
- Design a small A/B test of later estimates in one or two Northeast states, tracking both review scores and conversion.

---

*Figure 1:* `figures/fig1_low_score_rate_by_delivery_days.png` · *Analysis:* `notebooks/02_delivery_delay_vs_reviews.ipynb`
