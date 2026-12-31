# Process brief: Purchase order acknowledgment

Status: draft, 2026-12-30. Not approved. Generic: contains no company data.

Catalog #20 · End-to-end process: procure-to-pay

This brief stands alone. It names another business process only in section 2, and only a direct parent or child.

## 1. What the work is
A supplier replies to a purchase order with the price, quantity and date it will actually honor. A buyer reads the reply, compares it line by line with the purchase order, and records the supplier's commitment on the order or disputes it.

## 2. Parent and child processes
| Relation | Process |
|---|---|
| Parent | Purchase order entry (#19). It creates the purchase order this work acts on. |
| Children | None. |

## 3. Trigger and input
A supplier's confirmation arrives after a purchase order has been sent. It usually comes as a PDF attached to an email, sent to the buyer's own mailbox or to a shared purchasing mailbox. The PDF is the supplier's sales order confirmation printed from the supplier's system, so it carries the supplier's order number, part numbers, line numbering and layout, not the buyer's.

Other forms are common:
- A reply in the email body, from "confirmed" with no detail to a typed list of dates.
- The buyer's own purchase order sent back signed or stamped, sometimes with handwritten changes.
- A spreadsheet covering many open orders at once.
- A status change on a supplier portal.
- An EDI acknowledgment. This is already structured data and is outside this brief.

A purchase order that gets no confirmation at all is also outside this brief. The work here starts only when a confirmation arrives.

## 4. Manual steps today
1. Open the email and the attachment.
2. Find the purchase order number on the confirmation and open that purchase order in the ERP.
3. Check that the confirmation is from the supplier on the order and refers to the current purchase order revision.
4. Pair each confirmation line with a purchase order line, using the supplier's part number, the description and the quantity.
5. Compare quantity and unit of measure on each line.
6. Compare unit price, currency and any added charges such as freight, tooling, setup or a minimum order charge.
7. Read the date on each line, work out whether it is a ship date or a delivery date, and compare it with the need-by date.
8. Read the header for payment terms, delivery terms and anything the supplier has added or struck out.
9. If everything agrees, key the confirmed date on each line and mark the order acknowledged.
10. If a date is later, look up what the material is for and decide whether the delay can be absorbed.
11. If price, quantity or terms differ, decide whether to accept the difference or reply to the supplier disputing it.
12. For an accepted difference, change the purchase order line and get approval where the change needs it.
13. File the confirmation against the purchase order.
14. Tell the planner or requester about any date that moved.

## 5. Records
| Role | Record |
|---|---|
| System of record | ERP |
| Checked against | Purchase order header and lines, purchase order revision, supplier, supplier part cross-reference, supplier price list or contract price, need-by date, the job or sales order the material is for |
| Entry made | Confirmed date and acknowledged status on each purchase order line. For an accepted difference, also the changed price or quantity, or a split of one line into several deliveries. The confirmation is attached to the purchase order. |

## 6. Stages
| # | Stage | Input | Output | Stops when |
|---|---|---|---|---|
| 1 | Capture | Purchasing mailbox or portal | The supplier's message with its body and attachments, read without changing the mailbox | |
| 2 | Document identification | Message | Confirmation, or something else: a supplier quote, an invoice, a shipping notice, a question | It is not a confirmation, or it says "confirmed" with no price, quantity or date |
| 3 | Reading | Confirmation document | Structured confirmation: supplier, purchase order number, supplier order number, terms, and lines with part, quantity, unit of measure, unit price, date and date type | A line value cannot be read, or handwritten changes are present |
| 4 | Purchase order matching | Purchase order number and supplier | The one open purchase order and revision this confirmation answers | No order is found, the supplier differs, the order is closed or cancelled, or the revision is not the current one |
| 5 | Line pairing | Confirmation lines, purchase order lines, supplier part cross-reference | Each confirmation line paired with one purchase order line, with splits and missing lines stated | A line cannot be paired, an order line is missing from the confirmation, or the confirmation has a line the order does not |
| 6 | Line comparison | Paired lines | For each line, agreed or a stated difference in quantity, unit of measure, unit price, currency or date | |
| 7 | Tolerance decision | Differences, acknowledgment tolerance | Each difference marked as inside tolerance or outside it | A difference is outside tolerance, or terms or charges were added |
| 8 | Demand impact check | Confirmed date, the job or sales order the material is for | Statement of whether the confirmed date still meets the demand | The confirmed date is later than the demand can absorb |
| 9 | Difference handling | Any stop above | One draft message to one owner, stating the exact difference: to the supplier for a dispute, or to the planner for a date that hurts | |
| 10 | Order update | Agreed lines and accepted differences | Confirmed date and acknowledged status saved, confirmation attached, then read back and compared with what was intended | The purchase order changed between matching and update |

The order update starts as a proposal: the values that would be saved are shown beside the current ones and nothing is written.

A later confirmation for the same purchase order replaces the earlier one. Stage 4 must notice that a line is already acknowledged and treat the new document as a revised commitment, not as a duplicate to discard.

## 7. Where judgment is needed
- **Whether a later date matters.** A week's delay on stock material may cost nothing, and a day's delay on material for a job that is already late may stop a shipment. The answer sits in the demand, not in the purchase order.
- **Ship date or delivery date.** Suppliers print one date and often do not say which it is. The delivery terms and transit time decide what the date means.
- **Accepting a price increase.** The supplier may be correcting an out-of-date price or trying a new one. Someone has to decide whether to pay, push back or buy elsewhere.
- **Partial confirmation.** When a supplier confirms part of the quantity now and the rest later or not at all, someone decides whether to split the line, wait or cancel the balance.
- **Changed terms.** A confirmation can carry the supplier's own conditions of sale, new payment terms or a different delivery term. These change the contract and should be read by a person.
- **Substitutions.** A different part number, revision or manufacturer on the confirmation may be a harmless supersession or the wrong material.
- **Vague replies.** "Will ship as soon as possible" or "confirmed" with no date is not a commitment that can be recorded.

## 8. Candidate success metrics
| Metric | Meaning |
|---|---|
| Proposal agreement | The share of proposed order updates that match, field by field, what the buyer actually entered. |
| Acknowledgment coverage | The share of open purchase order lines that carry a confirmed date. |
| Acknowledgment cycle time | The time from a confirmation arriving to the purchase order being updated or the difference being sent back. |
| Clean confirmation rate | The share of confirmations that agree with the purchase order on every line and need no person. |
| Difference rate by type | The share of confirmation lines that differ, counted separately for date, price, quantity and terms. |
| Confirmed date accuracy | The share of lines later received on or before the confirmed date that was recorded. |
| Price difference caught | The count of price differences found at confirmation instead of when the supplier's invoice arrives. |

## 9. Risks
| Risk | Effect |
|---|---|
| A later date is filed but not keyed | Planning runs on the need-by date, the material arrives late, and production and the customer learn of it on the day it was due. |
| A ship date is keyed as a delivery date | The schedule is short by the transit time on every such line. |
| A higher price is accepted by silence | The supplier's invoice arrives at the new price, it fails to match the order, payment is delayed and the cost increase was never decided by anyone. |
| A confirmation is matched to the wrong order or line | A good order shows a false date and the order that actually slipped shows nothing. |
| A reduced quantity is missed | The shortage is found on the dock, too late to buy elsewhere. |
| Added supplier terms go unread | The purchase is governed by conditions nobody agreed to, such as non-cancellable or no-return terms. |
| A confirmation for an old revision is applied | The supplier is building to a superseded price, quantity or drawing revision. |
| An earlier confirmation overwrites a later one | The order shows a date the supplier has already withdrawn. |

## 10. New glossary terms
| Term | Meaning | Not to be confused with |
|---|---|---|
| Purchase order acknowledgment | The supplier's confirmation of the price, quantity and date it will honor for a purchase order. | A receipt, which records that goods arrived. |
| Need-by date | The date the buyer asked for on a purchase order line. | Confirmed date. |
| Confirmed date | The date the supplier commits to on a purchase order line. | Need-by date. |
| Date type | Whether a date means the day goods leave the supplier or the day they arrive. | Delivery terms. |
| Delivery terms | The agreed point where cost and risk pass from supplier to buyer. | Payment terms. |
| Supplier part cross-reference | The table linking a supplier's part number to the internal one. | Customer part cross-reference. |
| Acknowledgment tolerance | The written limit within which a difference in price, quantity or date is accepted without review. | Receipt tolerance. |
| Purchase order revision | A numbered version of a purchase order, raised each time the buyer changes it after sending. | Part revision. |
| Split delivery | One purchase order line confirmed as several deliveries on different dates. | A partial receipt. |

## 11. Questions for the owner
1. Is the first scope limited to PDF confirmations that state a purchase order number? Recommended: yes, because without the number there is no reliable record to match against, and body-text replies vary too much to read by rule.
2. May an earlier date or a date equal to the need-by date be saved with no person involved? Recommended: yes for an equal date, and treat an earlier date as a difference at first, because early material takes space and cash.
3. Is any price difference a stop, or only one above a tolerance? Recommended: every price difference stops at first, in either direction, so the baseline shows how often suppliers change price before a tolerance is set.
4. When a supplier prints one date without saying what it is, is it taken as a ship date or a delivery date? Recommended: decide per supplier and record it on the supplier, because guessing per document puts transit time errors into the schedule.
5. Who owns a late date: the buyer or the planner? Recommended: the buyer receives every stop at first, and decides whether to involve the planner, so one role sees all differences.
6. Are replies to suppliers drafted or sent? Recommended: drafted for the buyer to send, because a dispute is a commercial message to an outside party.
7. Does an accepted price or quantity difference raise a new purchase order revision that is sent back to the supplier? Recommended: yes, so the order on file always equals what both sides agreed.

## 12. Verdict
Fixed pipeline. The work starts with one supplier document, every line has a purchase order line to be compared with, the result is one update to that order, and agreement or difference on price, quantity and date can be decided by a written rule, with only the consequence of a difference left to a person.
