# Supply chain and operations

Read when the task is about carriers, freight problems, customs, stock levels, production schedules, returns, quality defects or energy buying.

Use the company's own contracts and data first. Rates, legal deadlines and tariff rules change by country and year: check the current official source, and send legal, customs and safety decisions to the qualified person. Contacting a carrier, filing or buying needs the user's yes.

## Carriers

- Vet authority, insurance, safety record and references, and guard against double brokering. Start small.
- Compare lane by lane: line haul, fuel table, extra charges, minimums. Ask for fuel as a formula.
- Score on-time pickup and delivery separately, tender acceptance, claims and invoice accuracy. Falling acceptance is the early warning.
- Keep a named backup per lane; do not let one carrier hold too much.

## Shipment problems

Sort by type (late, damaged, short, lost, refused), by who carries the risk, and by customer impact. Write damage on the delivery receipt, take photos and keep packaging. Reduce loss first, argue liability second. Note the claim deadline on day one; it depends on mode and contract. Tell the customer what is known, what happens next and when you will write again.

## Customs

- Classify by the heading text and notes before the general rules; keep the reasoning. A broker's word is not enough, since the importer is responsible.
- Origin, value and classification are three separate questions. Trade-deal savings need proof of origin on file.
- Screen every party, bank and destination. A possible match stops the shipment until resolved.
- Found an old error? Get advice on voluntary disclosure before correcting it quietly.

## Stock and demand

- Group by value (A, B, C) and by steadiness (X, Y, Z), then choose the method. Simple smoothing often wins; compare with last year's same week.
- Track weighted error and bias. Bias matters more, as it piles up.
- Safety stock covers variation in demand and in lead time: `Z * sqrt(L * sd_demand^2 + demand^2 * sd_lead^2)`. Not for rare, lumpy demand.
- Clean past stockouts and promotions out of the base. Plan the dip after a promotion and the exit before a launch.

## Production

- Find the true constraint (what limits output, not where work piles up) and schedule around it. Protect it with a time buffer; release work at its pace.
- Group changeovers only until due dates suffer. Move setup steps outside the stop.
- Freeze the near window. After a breakdown, re-plan only what is not started, and say who will be late.

## Returns

Check the reason, grade the item, then choose restock, refurbish, supplier return, sell on, recycle or scrap by what is recovered after cost. Inspect safety items before resale. For abuse, look at patterns with evidence, and never accuse a customer from a score.

## Quality

- Contain first: quarantine, check other lots and shipped goods. Then find the cause.
- "Use as is" needs an engineering reason and often customer approval. Rework is checked again to the original spec; repair is a lasting deviation.
- Prove each "why" with data. "Operator error" is not a root cause. Fix why it happened and why it was missed.
- A process can meet the spec and still be drifting: act on control-chart signals. Close an action only after checking it worked over time.

## Energy

Start with interval data and the bill: energy, demand, capacity, delivery, riders. Cut the peak before chasing the unit price. Compare fixed, index and block offers on total cost and risk. Buy in steps rather than on one day. For power purchase agreements, test price at your location, shape and length. This is analysis, not financial advice.
