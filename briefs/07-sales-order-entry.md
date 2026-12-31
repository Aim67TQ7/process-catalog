# Process brief: Sales order entry

Status: draft, 2026-12-31. Not approved. Generic: contains no company data.

Catalog #7 · End-to-end process: quote-to-cash · Closeness to AP: D M E R, 4 of 4

## 1. What the work is
A customer sends a purchase order. A person re-keys it into the ERP as a sales order and checks it against what was quoted.

## 2. Trigger and input
A customer purchase order arrives, usually as a PDF attached to an email sent to a shared customer service mailbox. Some arrive as text in the email body, through a customer portal, or by EDI. EDI orders are already structured and are out of this brief.

## 3. Manual steps today
1. Open the email and the attachment.
2. Identify the customer and the ship-to address.
3. Find the quote the order refers to, if any.
4. Key each line: part, quantity, unit of measure, unit price, requested date.
5. Compare price and terms with the quote or price list.
6. Check the part is active and the revision is current.
7. Check credit status.
8. Set the promise date from lead time or stock.
9. Save the order and send an order acknowledgment.
10. Contact the customer or inside sales about any difference.

## 4. Records
| Role | Record |
|---|---|
| System of record | ERP |
| Matched against | Customer, ship-to, quote, price list, part and revision, customer part cross-reference |
| Entry proposed | Sales order header and lines |

## 5. Pipeline stages
| AP stage | Here |
|---|---|
| 1 Ingestion | Reused with changes: a different mailbox, same read-only rule. |
| 2 Classification | Reused with changes: purchase order, change request, inquiry, other. |
| 3 Extraction | Reused with changes: a sales order schema in place of the invoice schema. |
| 4 Matching | Reused with changes: match to the quote and price list in place of the purchase order. |
| 5 Normalization | Reused as is: units of measure. Adds customer part number to internal part number. |
| 6 Three-way match | Not needed. Replaced by a credit and availability check. |
| 7 Exception handling | Reused as is: one owner per exception, drafted for a person. |
| 8 Pending queue | Reused with changes: orders waiting on a credit hold or a customer answer. |
| 9 Posting | Reused as is: dry run first, then entry with the original email attached, then read-back. |

## 6. What differs from AP
- **Direction of trust.** In AP the ERP already holds the purchase order that says what is right. Here the customer's document creates the commitment, so there is less to match against when no quote exists.
- **Promise date.** Setting it needs lead time, stock and schedule. AP has nothing like it.
- **Customer part numbers.** Customers order by their own numbers. A cross-reference is needed and is often incomplete.
- **Terms and conditions.** A customer purchase order can carry contract terms that a person should read.
- **Speed matters more.** A late invoice entry costs little. A late order entry delays a shipment.

## 7. Candidate success metrics
Dry-run agreement, touchless rate, first-pass match rate, exception rate and cycle time carry over from AP unchanged. Add **order entry accuracy**: the share of orders entered with no later correction.

## 8. Risks
| Risk | Effect |
|---|---|
| Wrong part, revision or quantity entered | The wrong thing is built and shipped. Higher cost than a wrong AP entry. |
| Price taken from the order when it differs from the quote | Margin lost without anyone deciding to give it. |
| Duplicate order from a re-sent email | Double production. |
| An unread contract term is accepted | Legal exposure. |

## 9. New glossary terms
| Term | Meaning | Not to be confused with |
|---|---|---|
| Order acknowledgment | The seller's confirmation to the customer of price, quantity and date. | Purchase order acknowledgment, which a supplier sends to a buyer. |
| Customer part cross-reference | The table linking a customer's part number to the internal one. | Item master. |
| Promise date | The date the seller commits to ship. | Requested date, which the customer asks for. |
| Credit hold | A block on an order until credit is reviewed. | An exception. |
| EDI | Electronic data interchange: orders sent as structured data between systems. | Email. |

## 10. Questions for the owner
1. Is the first scope limited to orders that reference a quote? Recommended: yes, because that keeps a record to match against, as the PO did for AP.
2. Does the pipeline set the promise date, or leave it to a person? Recommended: leave it to a person in phase 1.
3. Is a price difference always an exception? Recommended: yes, in either direction.
4. Who owns an exception: customer service, inside sales, or the customer? Recommended: customer service for all in phase 1.
5. Is the order acknowledgment drafted or sent? Recommended: drafted, as AP exception emails are.

## 11. Verdict
Fixed pipeline. It is the mirror image of AP and reuses seven of the nine stages, so it is the natural second project once the AP dry run has proven them.
