# Process brief: Sales order entry

Status: draft, 2026-12-31. Not approved. Generic: contains no company data.

Catalog #7 · End-to-end process: quote-to-cash

This brief stands alone. It names another business process only in section 2, and only a direct parent or child.

## 1. What the work is
A customer sends a purchase order. A person re-keys it into the ERP as a sales order and checks it against what was quoted.

## 2. Parent and child processes
| Relation | Process |
|---|---|
| Parent | Quotation entry (#2), when the order refers to a quote. Otherwise none. |
| Children | Order acknowledgment (#8), sales order change (#9). |

## 3. Trigger and input
A customer purchase order arrives, usually as a PDF attached to an email sent to a shared customer service mailbox. Some arrive as text in the email body, through a customer portal, or by EDI. EDI orders are already structured data and are outside this brief.

## 4. Manual steps today
1. Open the email and the attachment.
2. Identify the customer and the ship-to address.
3. Find the quote the order refers to, if any.
4. Key each line: part, quantity, unit of measure, unit price, requested date.
5. Compare price and terms with the quote or price list.
6. Check the part is active and the revision is current.
7. Check the customer's credit status.
8. Set the promise date from lead time or stock.
9. Save the sales order.
10. Contact the customer or inside sales about any difference.

## 5. Records
| Role | Record |
|---|---|
| System of record | ERP |
| Checked against | Customer, ship-to, quote, price list, part and revision, customer part cross-reference |
| Entry made | Sales order header and lines |

## 6. Stages
| # | Stage | Input | Output | Stops when |
|---|---|---|---|---|
| 1 | Ingestion | Schedule tick | Message with body and attachments, read without changing the mailbox | |
| 2 | Classification | Message | Purchase order, change request, inquiry or other | It is not a new purchase order |
| 3 | Extraction | Purchase order document | Structured order: customer, ship-to, customer PO number, lines with part, quantity, unit of measure, unit price, requested date | Line values do not add up to the printed total |
| 4 | Customer and part resolution | Structured order | Customer, ship-to and internal part numbers identified | Customer, ship-to or a part cannot be identified |
| 5 | Duplicate check | Customer and customer PO number | Confirmation the order is new | The same customer PO number is already entered |
| 6 | Price and terms validation | Order lines, quote, price list | Each line agreed or a stated difference | Price, unit of measure or terms differ |
| 7 | Credit check | Customer, order value | Released or held | Customer is on credit hold |
| 8 | Promise date | Lines, lead time, stock | A proposed promise date per line | Requested date cannot be met |
| 9 | Exception routing | Any stop above | One draft message to one owner, stating the exact difference | |
| 10 | Posting | Validated order | Sales order saved with the original email attached, then read back and confirmed | |

Posting starts as a dry run: the order that would be saved is shown and nothing is written.

## 7. Where judgment is needed
- **No quote to check against.** The customer's document then creates the commitment, and only the price list stands behind it.
- **Promise date.** It depends on lead time, stock and the schedule, and a wrong promise is a broken commitment.
- **Customer part numbers.** Customers order by their own numbers, and the cross-reference is often incomplete.
- **Terms and conditions.** A purchase order can carry contract terms that a person should read.
- **Urgency.** A slow order entry delays the shipment itself.

## 8. Candidate success metrics
| Metric | Meaning |
|---|---|
| Dry-run agreement | The share of proposed sales orders that match, field by field, what staff actually entered. |
| Touchless rate | The share of orders entered with no person involved. |
| Exception rate | The share of orders that stop and need a person. |
| Cycle time | The time from the purchase order arriving to the sales order being saved. |
| Order entry accuracy | The share of sales orders that need no later correction. |

## 9. Risks
| Risk | Effect |
|---|---|
| Wrong part, revision or quantity entered | The wrong thing is built and shipped. |
| Price taken from the order when it differs from the quote | Margin is lost without anyone deciding to give it. |
| Duplicate order from a re-sent email | Double production. |
| A contract term is accepted unread | Legal exposure. |

## 10. New glossary terms
| Term | Meaning | Not to be confused with |
|---|---|---|
| Customer part cross-reference | The table linking a customer's part number to the internal one. | Item master. |
| Requested date | The date the customer asks for. | Promise date. |
| Promise date | The date the seller commits to ship. | Requested date. |
| Credit hold | A block on an order until credit is reviewed. | An exception. |
| EDI | Electronic data interchange: orders sent as structured data between systems. | Email. |

## 11. Questions for the owner
1. Is the first scope limited to orders that refer to a quote? Recommended: yes, because the quote is a record every line can be checked against.
2. Does the system set the promise date, or leave it to a person? Recommended: a person, until the first scope is proven.
3. Is a price difference always an exception? Recommended: yes, in either direction, because a lower price is lost margin and a higher one is a customer dispute.
4. Who owns an exception: customer service, inside sales or the customer? Recommended: customer service for all at first, so one team sees every stop.
5. Are exception messages drafted or sent? Recommended: drafted for a person to send, because they go to customers.

## 12. Verdict
Fixed pipeline. The work starts with one document, is checked against records the ERP already holds, and ends in one entry, and most stops can be decided by a written rule.
