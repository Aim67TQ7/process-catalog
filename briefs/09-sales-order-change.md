# Process brief: Sales order change

Status: draft, 2027-01-01. Not approved. Generic: contains no company data.

Catalog #9 · End-to-end process: quote-to-cash

This brief stands alone. It names another business process only in section 2, and only a direct parent or child.

## 1. What the work is
A customer asks to change a sales order that is already in the ERP: a different date, a different quantity, a cancelled line or order, a different price, ship-to or part revision. A person finds out how far the order has progressed, decides whether the change can be accepted and at what cost, and updates the sales order.

## 2. Parent and child processes
| Relation | Process |
|---|---|
| Parent | Sales order entry (#7). It creates the sales order this work changes. |
| Children | None. |

## 3. Trigger and input
A change request arrives from the customer. The usual forms are:

- A revised purchase order, as a PDF attached to an email, with a higher revision number and often no mark showing what changed.
- A short email or phone call: "push line 2 out three weeks", "cancel the balance", "add 50 more".
- A changed line in a customer portal or a supplier schedule the customer publishes.
- An EDI change message. EDI changes are already structured data and are outside this brief.

The request names the customer purchase order number more often than the sales order number. It can cover one line, several lines or the whole order. Changes the seller starts itself, such as moving a promise date because production is late, are outside this brief.

## 4. Manual steps today
1. Read the request and work out which sales order and which lines it means, usually from the customer purchase order number.
2. If a revised purchase order was sent, compare it line by line with the sales order to find what actually changed.
3. Name the change for each line: pull-in, push-out, quantity increase, quantity decrease, line cancellation, order cancellation, price change, ship-to change, revision change, or several at once.
4. Look up how far each affected line has progressed: nothing started, material bought, job in production, finished and in stock, picked, or shipped.
5. For a pull-in or an increase, ask the planner or the buyer whether material and capacity allow it, and on what date.
6. For a decrease, cancellation or revision change on work already started, find out what has been spent: material bought for the order, hours already worked, finished pieces that cannot be sold to anyone else.
7. For a price change, find the quote, contract or price list that supports the new price, and find who may approve it if nothing does.
8. For a ship-to change, check the new address is on the customer record and whether tax, freight terms or export rules change with it.
9. Get a decision from whoever holds the authority: accept as asked, accept with a different date or a charge, or refuse.
10. Key the change on the sales order lines and record the reason and the customer's reference.
11. Tell the people whose work depends on the order: the planner for the job, the buyer for material already on order, the warehouse for anything picked or staged.
12. Send the customer a confirmation of the changed order, or the counter-offer or refusal with its reason.
13. File the customer's request with the sales order.

## 5. Records
| Role | Record |
|---|---|
| System of record | ERP |
| Checked against | Sales order and its change history, job, purchase order for material bought for the order, stock on hand and allocation, shipment, invoice, quote or contract, price list, customer and ship-to, part and part revision |
| Entry made | Changed sales order lines or header, with a reason and a new change level; a cancellation charge line where one applies |

## 6. Stages
| # | Stage | Input | Output | Stops when |
|---|---|---|---|---|
| 1 | Change request intake | Email, revised purchase order, portal notice or call note | One logged request with its source document | The message is not a request to change an existing order |
| 2 | Order and line match | Customer, customer purchase order number, line references | The sales order and the exact lines the request is about | No open sales order is found, or more than one could be meant |
| 3 | Change identification | Request and current sales order lines | A list of differences: field, current value, requested value, per line | The request is unclear, or a revised purchase order differs in ways the customer did not mention |
| 4 | Order progress check | Affected lines, job, purchase order, stock, shipment, invoice | The progress status of each line at this moment | The line has already shipped or been invoiced |
| 5 | Impact assessment | Differences and progress status | Whether the change is possible, the earliest date, and the cost already committed | A pull-in or increase cannot be met, or cost has already been committed to the old order |
| 6 | Change decision | Impact assessment | Accept, accept with a new date or a charge, or refuse, with the name of who decided | The decision is outside the authority of the person handling it |
| 7 | Sales order revision | Decision and differences | Updated lines with reason, customer reference and new change level | The order is on credit hold and the change raises its value |
| 8 | Supply alignment | Revised sales order | The job, the purchase order for bought material and any pick brought in line with the new order | Work is physically past the point where it can be changed |
| 9 | Change confirmation | Revised sales order or the refusal | A confirmation, counter-offer or refusal sent to the customer | The customer does not accept a counter-offer, which reopens stage 6 |

What a change usually meets at each point of progress:

| Progress of the line | Push-out | Pull-in or increase | Decrease or cancellation | Price or ship-to | Revision |
|---|---|---|---|---|---|
| Not started | Key it | Check lead time, then key it | Key it | Check support for the price or address, then key it | Key it if the new revision is released |
| Material bought | Key it; material sits in stock longer | Needs a date from the buyer | Material may be left with no order behind it; a charge may apply | As above | Bought material may not suit the new revision |
| Job in production | Job may be paused or finished early and stored | Needs a date from the planner | Hours and material are spent; a charge usually applies | As above | Rework or scrap; a person decides |
| Finished, in stock | Stock waits; storage cost only | Ship early if the customer accepts | Standard items return to free stock; custom items are a loss | As above | Finished pieces are the old revision; a person decides |
| Picked or staged | Pick is undone | Ship now | Pick is undone, then as finished stock | Ship-to change means new paperwork and labels | Not possible without rework |
| Shipped | Not possible | Not possible | Becomes a return of goods, not an order change | Price becomes an invoice correction; ship-to becomes a reroute with the carrier | Not possible |

## 7. Where judgment is needed
- **What the customer actually wants.** A revised purchase order rarely says what changed, and a short email can be read two ways ("cancel the balance" of a line or of the order).
- **Whether a pull-in can be promised.** It depends on material, capacity and what other orders would be moved aside, and a wrong yes is a broken commitment.
- **Whether to charge for a cancellation or decrease.** The contract may allow it, but the commercial relationship often decides whether it is asked for.
- **What spent cost is recoverable.** Standard material and standard parts can serve another order; custom work cannot, and someone must judge which is which.
- **Revision changes on started work.** Whether pieces can be reworked, must be scrapped, or may ship at the old revision with the customer's written consent.
- **Unsupported price changes.** A new price with no quote or contract behind it is a negotiation, not a correction.
- **Silent extra changes.** A revised purchase order sent to move a date may also carry a lower price or new terms that nobody announced.

## 8. Candidate success metrics
| Metric | Meaning |
|---|---|
| Change cycle time | The time from the change request arriving to the sales order being updated or the request refused. |
| Change confirmation time | The time from the change request arriving to the customer being told the outcome. |
| Change accuracy | The share of changed sales orders that need no further correction to match what was agreed. |
| Late change share | The share of change requests that arrive after material is bought or work has started. |
| Rule-decided share | The share of change requests settled by a written rule with no person deciding. |
| Supply alignment rate | The share of accepted changes where the job, the bought material and any pick were brought in line before the old plan was acted on. |
| Recovered change cost | The share of cost committed to the old order that was charged to the customer or reused on another order. |
| Changes per order | The average number of changes made to a sales order between its creation and its shipment. |

## 9. Risks
| Risk | Effect |
|---|---|
| A change is keyed on the sales order but the shop floor is not told | The old quantity or old revision is built and the customer refuses it. |
| A cancellation is accepted after material is bought or work is done | The seller carries stock or scrap nobody pays for. |
| A pull-in is confirmed without checking material and capacity | The new date is missed and other customers' orders are pushed late to attempt it. |
| A change is missed or keyed late | Goods ship to the old date, quantity or address, followed by a return and a dispute. |
| The change is applied to the wrong order or line | Two orders are now wrong: the one changed and the one that should have been. |
| A lower price in a revised purchase order is keyed unnoticed | Margin is given away without anyone deciding to give it. |
| A re-sent request is applied twice | A quantity is cut or raised twice, or a date moved twice. |
| A ship-to change is made after export or tax details were set | Goods are held in transit or the wrong tax is charged. |
| No record of who asked and who agreed | A later dispute over a charge or a date cannot be settled. |

## 10. New glossary terms
| Term | Meaning | Not to be confused with |
|---|---|---|
| Change request | A customer's request to alter a sales order that already exists. | A new purchase order, which creates a sales order. |
| Revised purchase order | The customer's purchase order reissued under the same number with a higher revision number. | A second purchase order, which is a new order. |
| Pull-in | A request to ship earlier than the current promise date. | Push-out. |
| Push-out | A request to ship later than the current promise date. | Cancellation; the order still stands. |
| Line cancellation | Removing one line, or the unshipped balance of one line, from a sales order. | Order cancellation. |
| Order cancellation | Withdrawing every open line of a sales order. | Line cancellation. |
| Cancellation charge | An amount billed to the customer for cost already committed to an order they cancel or reduce. | A restocking fee, which applies to goods returned after shipment. |
| Order progress status | How far a sales order line has moved toward shipment: not started, material bought, in production, finished, picked, shipped. | Credit hold, which blocks an order for a financial reason. |
| Committed cost | Money already spent or owed for an order: material bought, hours worked, outside work ordered. | Order value, which is what the customer would pay. |
| Work in process (WIP) | Material and labor in jobs that are started but not finished. | Finished goods. |
| Allocation | Stock reserved for a specific sales order line. | A pick, which is the physical removal of that stock from its location. |
| Pick | Taking allocated stock from its location to prepare a shipment. | A shipment, which has left the building. |
| Part revision | The version of a part's design, shown by a letter or number after the part number. | Revised purchase order, or the change level of a sales order. |
| Change level | A counter on the sales order that goes up each time the order is changed, so every version can be told apart. | Part revision. |
| Make-to-order | Producing an item only after a customer orders it. | Make-to-stock. |
| Make-to-stock | Producing an item ahead of orders and shipping from inventory. | Make-to-order. |
| Change authority | The written limit on who may accept a change of a given kind or cost. | Credit limit. |

## 11. Questions for the owner
1. Is the first scope limited to lines where nothing has been started? Recommended: yes, because such a change touches only the sales order and commits no cost, so a rule can decide it.
2. Which change types are in the first scope? Recommended: push-outs, quantity decreases and cancellations on unstarted lines, because none of them needs a new promise to be made. Pull-ins and increases come second.
3. Who gives the new date for a pull-in or an increase? Recommended: the planner, with customer service only passing it on, because the promise depends on material and capacity that customer service cannot see in full.
4. Is there a written rule for cancellation charges, or is each one decided case by case? Recommended: write the rule first (what is charged at each point of progress), because without it every late cancellation stops for a negotiation.
5. Is a price change ever keyed without a supporting quote or contract? Recommended: no, it always stops for the person with price authority, because an unsupported price is a negotiation.
6. When a revised purchase order arrives, is every difference from the sales order treated as requested? Recommended: no, every difference is listed and any the customer did not mention is confirmed with them first.
7. Does a changed order always get a new confirmation sent to the customer? Recommended: yes, every time, so both sides hold the same version.
8. Is the confirmation, counter-offer or refusal drafted or sent? Recommended: drafted for a person to send, because it goes to a customer and may carry a charge.
9. Who is told when a change is accepted on a line with a job or bought material behind it? Recommended: one named owner in planning and one in purchasing, so no change depends on who happened to be copied.

## 12. Verdict
Fixed pipeline. A change request is a document matched to one existing sales order, and the order's progress status is a recorded fact that decides by written rule whether the change is keyed or stops for a person.
