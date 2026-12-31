# Process brief: Cash application

Status: draft, 2026-12-31. Not approved. Generic: contains no company data.

Catalog #11 · End-to-end process: quote-to-cash

This brief stands alone. It names another business process only in section 2, and only a direct parent or child.

## 1. What the work is
A customer pays. A person works out which open AR invoices the money is for and records a cash receipt against them, so the customer's balance and the bank deposit agree.

## 2. Parent and child processes
| Relation | Process |
|---|---|
| Parent | Customer invoicing (#10). Every payment is applied to an AR invoice that process created. |
| Children | None. |

## 3. Trigger and input
Money arrives in the bank account. Two things have to be brought together, and they often arrive apart:

- **The payment.** An electronic payment or wire shown on the daily bank file, a paper check in the mail, a check image and data file from a lockbox, or a card settlement report.
- **The remittance advice.** The customer's list of the invoices the payment covers, with the amount paid on each and any amount held back. It arrives as a PDF or spreadsheet attached to an email, as text in the email body, as a check stub, as a download from a customer payment portal, or as an addendum inside the electronic payment itself.

Some payments arrive with no remittance advice at all. Some remittance advices arrive days before or after the money.

## 4. Manual steps today
1. Download the bank file or open the bank's website and list the day's deposits.
2. Open the mail, the lockbox file and the shared AR mailbox and collect the day's remittance advices.
3. Pair each payment with its remittance advice by amount, date, payer name and payment reference.
4. Identify the customer account. The payer name on the bank line is often a parent company, a payment service or an abbreviation.
5. Open the customer's list of open invoices.
6. Key a cash receipt: date, payment reference, amount, bank account.
7. For each line on the remittance advice, find the invoice and key the amount applied to it.
8. Where the amount paid differs from the open amount, work out why: an early payment discount, an amount the customer held back, a credit memo the customer netted, a partial payment, or a keying error by the customer.
9. Check any discount taken against the payment terms and the payment date.
10. Put money that cannot be matched to an invoice on the customer account as unapplied cash, or in a holding account if the customer is not known.
11. Check that the amounts applied plus the amounts left unapplied equal the payment.
12. Total the day's receipts into a batch and check the batch total against the bank deposit.
13. Post the batch.
14. Write to the customer about any payment that could not be explained.

## 5. Records
| Role | Record |
|---|---|
| System of record | ERP accounts receivable ledger |
| Checked against | Open AR invoices, open credit memos, customer record and its parent or payer links, payment terms, bank file or bank statement line |
| Entry made | Cash receipt header and its application lines, grouped in a cash receipt batch |

## 6. Stages
| # | Stage | Input | Output | Stops when |
|---|---|---|---|---|
| 1 | Payment capture | Bank file, lockbox file, card settlement report | One payment record per deposit line: date, amount, payer name, payment reference | A deposit line cannot be read, or the file total does not equal the sum of its lines |
| 2 | Remittance capture | Email, attachment, check stub image, portal download, payment addendum | A structured remittance advice: payer, payment reference, total, lines with invoice number, amount paid, amount held back and the stated reason | The lines do not add up to the stated total |
| 3 | Payment and remittance pairing | Payment records, remittance advices | Each payment linked to its remittance advice, or marked as having none | Amounts differ, or more than one payment or remittance advice fits |
| 4 | Payer identification | Payer name, bank details, payment reference | The customer account, or the set of accounts one payer pays for | The payer matches no customer or more than one |
| 5 | Invoice matching | Remittance lines, open AR invoices | Each line tied to one open invoice | The invoice number is not found, is already paid, or belongs to another customer |
| 6 | Difference check | Matched lines, open amounts, payment terms, open credit memos | Each line classed as paid in full, earned discount, netted credit memo, or an unexplained difference | A discount is taken outside its terms, an amount is short with no credit memo behind it, or an amount is over |
| 7 | Unapplied cash handling | Money left after matching | An unapplied amount placed on the customer account with a note of what is known | The customer is not known |
| 8 | Receipt balancing | Proposed receipt | Confirmation that applied plus unapplied equals the payment | The receipt does not balance |
| 9 | Exception routing | Any stop above | One note to one owner stating the payment, the invoice and the exact difference | |
| 10 | Batch control and posting | Balanced receipts for one deposit | Cash receipt batch posted with the remittance advice attached, then read back and its total confirmed against the deposit | The batch total differs from the deposit, or the accounting period is closed |

Posting starts as a dry run: the receipts that would be posted are shown and nothing is written.

## 7. Where judgment is needed
- **No remittance advice.** The payment says how much but not what for. Applying it to the oldest invoices is a guess that can hide an invoice the customer is refusing to pay.
- **Short payments.** A rule can see that an amount is short. It cannot see whether the reason the customer gives is valid. The short amount is left open for a person to investigate.
- **Unearned discounts.** A customer takes the early payment discount after the discount date. Whether to allow it or bill it back is a commercial decision.
- **Small differences.** Writing off a small difference is quick and costs money each time. Where the line sits is a policy choice, not a matching rule.
- **One payer, many accounts.** A parent company or a payment service pays for several customer accounts in one payment, and the remittance advice may not say which account each invoice belongs to.
- **Overpayments and duplicate payments.** Whether to hold the money on account, apply it to the next invoice or refund it depends on the customer.
- **Unreadable or wrong invoice numbers.** Customers quote their own purchase order number, a shipment number, or an invoice number with digits dropped. Choosing the intended invoice from several close candidates is judgment.

## 8. Candidate success metrics
| Metric | Meaning |
|---|---|
| Dry-run agreement | The share of proposed cash receipts that match, line by line, what staff actually posted. |
| Auto-match rate | The share of payments applied in full to invoices with no person involved. |
| Exception rate | The share of payments that stop and need a person. |
| Unapplied cash balance | The total money received but not yet applied to an invoice, at the end of a day. |
| Unapplied cash age | The number of days an unapplied amount has waited. |
| Application cycle time | The time from money arriving in the bank to the cash receipt being posted. |
| Misapplication rate | The share of posted application lines later reversed and reapplied. |
| Batch balance | Whether each posted batch total equals its bank deposit, counted as the share of batches that agreed on first check. |

## 9. Risks
| Risk | Effect |
|---|---|
| Payment applied to the wrong invoice | A paid invoice shows as overdue and the customer is chased for money already sent. |
| Payment applied to the wrong customer | One customer's balance is understated and another's overstated, and the paying customer may be put on credit hold and have orders stopped. |
| Same payment recorded twice | Cash and the AR ledger are both wrong until the bank account is next checked against the ledger. |
| Unearned discount or short payment written off without review | Revenue is given away without anyone deciding to give it. |
| A short payment is cleared against the invoice instead of left open | The customer's dispute disappears from view and the cause is never fixed. |
| Money left unapplied | The AR aging report overstates what customers owe, and credit decisions are made on wrong balances. |
| Batch posted in the wrong period | Reported cash and receivables are wrong at month end. |

## 10. New glossary terms
| Term | Meaning | Not to be confused with |
|---|---|---|
| Cash application | Recording a customer payment against the specific invoices it pays. | Depositing the money, which the bank does. |
| Remittance advice | The customer's statement of which invoices a payment covers and for how much. | The payment itself. |
| Cash receipt | The ERP entry that records one customer payment and how it was applied. | A sales receipt given to a buyer. |
| Cash receipt batch | A group of cash receipts posted together and totaled against one bank deposit. | A bank deposit, which is the bank's own record of the money. |
| Bank file | The bank's daily data file listing each deposit and withdrawal. | A bank statement, which is the periodic formal summary. |
| Lockbox | A bank service that receives customers' mailed checks, deposits them and sends images and data. | A customer payment portal. |
| Payment reference | The identifier a payer or bank puts on a payment, such as a check number or trace number. | An invoice number. |
| Open invoice | An AR invoice with an amount still unpaid. | An overdue invoice, which is open and past its due date. |
| Application line | One line of a cash receipt, tying part of the payment to one invoice or credit memo. | An invoice line. |
| Unapplied cash | Money received from a known customer and not yet tied to an invoice. | Unidentified cash. |
| Unidentified cash | Money received where the customer is not yet known. | Unapplied cash. |
| Short payment | A payment of less than the open amount of the invoice it names. | A partial payment, which the customer intends to complete. |
| Overpayment | A payment of more than the open amount of the invoices it names. | A prepayment made before any invoice exists. |
| Early payment discount | A reduction the payment terms allow when the customer pays by a stated date. | A price discount on the order. |
| Unearned discount | An early payment discount taken after the date that allows it. | A short payment for any other reason. |
| Netting | A customer reducing a payment by the amount of a credit memo it holds. | A short payment with no credit memo behind it. |
| Write-off tolerance | The largest difference that may be cleared without review. | A credit limit. |
| Payer | The party that sends the money, which may differ from the customer invoiced. | Bill-to customer. |
| AR aging report | The list of open invoices grouped by how long they have been unpaid. | A customer statement. |

## 11. Questions for the owner
1. Is the first scope limited to payments that arrive with a remittance advice listing invoice numbers? Recommended: yes, because each line can then be checked against one open invoice and nothing is guessed.
2. Where does the payment side come from: the bank's daily file, or the bank statement keyed by hand? Recommended: the daily bank file, because it is structured, complete, and gives the deposit total every batch must equal.
3. Is any difference cleared automatically under a write-off tolerance? Recommended: no at first, so every difference is seen and the real size of the problem is measured before a tolerance is set.
4. Is a discount taken after its date an exception? Recommended: yes, always, because allowing it is a commercial decision.
5. What happens to a payment with no remittance advice? Recommended: record it as unapplied cash on the customer account and ask the customer, because applying it to the oldest invoices can hide a disputed one.
6. Who posts the batch? Recommended: a person posts at first, after reading the proposed batch and its tie to the deposit, because a posted batch changes the cash balance.
7. Who owns an exception? Recommended: the AR clerk for all at first, so one role sees every stop.
8. Are messages to customers about unexplained payments drafted or sent? Recommended: drafted for a person to send, because they go to customers.
9. Is the link from payer to customer accounts kept as a maintained table? Recommended: yes, added to each time a person resolves a new payer, because payer identification is the most common stop and the answer rarely changes.

## 12. Verdict
Fixed pipeline. The payment and its remittance advice are documents, each line is checked against an open invoice the ERP already holds, the result is one cash receipt, and two arithmetic checks (the receipt equals the payment, the batch equals the deposit) prove every entry before it posts.
