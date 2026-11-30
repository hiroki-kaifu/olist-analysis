# Memo: Late Deliveries and Low Review Scores

**To:** Operations Manager
**From:** Hiroki Kaifu, Data Analysis
**Re:** Whether to prioritize faster delivery (Plan A) or more conservative delivery estimates (Plan B)
**Data:** Olist delivered orders with a review, 2016–2018 (n = 95,824)

---

## Recommendation

**Consider prioritizing a targeted version of Plan A: reducing delays among the slowest deliveries, rather than speeding up all deliveries or extending estimated dates.**
Our estimates suggest Plan B would reduce the low-score rate (share of 1–2 star reviews, currently 12.8%) by only about 0.4 percentage points (pp). Eliminating late deliveries could reduce it by up to about 3.4 pp.

## Key findings

1. **Lateness, more than delivery time itself, is associated with low scores.**
   Among orders delivered in 8–16 days, late orders had a low-score rate of 37% versus 9% for on-time orders (+28 pp), with nearly identical average delivery times (12.4 vs. 11.3 days). Among on-time orders, a longer delivery time (about 5 to 22 days) was associated with only about +6 pp.

2. **Estimated dates are already conservative.**
   The median order arrives 12 days before its estimated date. Only 6.7% of orders arrive late.

3. **Most late orders are too late for Plan B to help.**
   71% of late orders arrived 4 or more days after the estimate; their low-score rate is 68–80%. Extending estimates by about 3 days would convert only the 29% of late orders that were 1–3 days late, which is roughly 410 fewer low scores (−0.4 pp).

4. **Late orders are concentrated among slow deliveries.**
   92% of late orders took 17 or more days to arrive. This suggests the problem is concentrated in a subset of deliveries, not spread across all of them.

## Limitations

- **Association, not causation.** This is observational data. We cannot confirm that changing estimates or delivery speed would change reviews by the amounts above.
- **Impact estimates are rough upper bounds.** They assume that orders converted to "on time" would receive scores similar to orders that are already on time (about 10–12% low-score rate).
- **Purchase behavior is not measured.** Longer estimated dates may reduce conversion at checkout; this dataset cannot measure that cost.
- **Comparisons for very slow deliveries are less clean.** In the 17+ day group, late orders took longer on average (36 vs. 22 days), so lateness and delivery time cannot be fully separated there.

## Suggested next steps

1. **Locate the slow tail.** Identify which regions, sellers, or product categories account for most deliveries that take 17+ days, to size and target Plan A.
2. **Test before rolling out.** If Plan B is still of interest, a small A/B test of estimated dates could measure its effect on both reviews and conversion.
