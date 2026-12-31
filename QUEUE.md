# Brief queue

Status: draft 0.1, 2026-12-31. Order: closest to the AP pipeline first.

## How closeness is judged

The AP pipeline is: a document arrives, it is classified and extracted, matched against records in the ERP, and one entry is proposed. A process scores one point for each of these that holds.

| Test | Question |
|---|---|
| D | Does the work start with a document that arrives from outside, usually by email? |
| M | Is there an existing ERP record to match it against? |
| E | Is the result one entry or update in the ERP? |
| R | Can the decision be made from written rules, without judgment or a physical check? |

## Tier 1: same pipeline as AP (score 4)

| Order | # | Business process | Arrives | Matched against | Proposed entry | Status |
|---|---|---|---|---|---|---|
| 1 | 7 | Sales order entry | Customer purchase order | Quote, customer, price list | Sales order | Brief drafted |
| 2 | 20 | Purchase order acknowledgment | Supplier confirmation | Purchase order | Updated price and promise date | Queued |
| 3 | 11 | Cash application | Remittance advice, bank file | Open AR invoices | Cash receipt | Queued |
| 4 | 9 | Sales order change | Customer change request | Sales order | Updated sales order | Queued |
| 5 | 26 | Freight audit | Carrier invoice | Shipment, quoted rate | AP invoice (already AP phase 2) | Queued |
| 6 | 27 | Expense report processing | Receipts, card statement | Policy, employee | AP invoice or journal | Queued |
| 7 | 49 | Certificates of conformance and material certificates | Supplier certificate | Receipt, purchase order, specification | Attachment and pass or fail | Queued |
| 8 | 15 | Sales tax exemption certificates | Certificate | Customer | Customer tax record | Queued |

## Tier 2: same pipeline, one test weaker (score 3)

| Order | # | Business process | Weak test | Status |
|---|---|---|---|---|
| 9 | 2 | Quotation entry | R: pricing a custom item needs judgment | Queued |
| 10 | 18 | Supplier RFQ and quote comparison | E: result is a comparison, not one entry | Queued |
| 11 | 23 | Receiving | R: quantity needs a physical count | Queued |
| 12 | 13 | Deduction and credit memo processing | R: cause needs investigation | Queued |
| 13 | 22 | Supplier master maintenance | M: the record does not exist yet | Queued |
| 14 | 5 | Customer master maintenance | M: the record does not exist yet | Queued |
| 15 | 52 | Bank reconciliation | D: input is a bank feed, not a document | Queued |
| 16 | 44 | Export documentation | D: produces documents, does not receive them | Queued |

## Tier 3: drafting and chasing (reuses AP exception drafts, stage 7)

No document arrives. The ERP shows something is late or open, and a person writes to someone. The reusable part is the draft-for-review email.

17 Quotation follow-up (4) · 18 Collections (12) · 19 Expediting (21) · 20 Order acknowledgment (8) · 21 Customer inquiry handling (1) · 22 Supplier corrective action (48)

## Tier 4: data preparation from engineering documents

Input is a drawing or CAD export, output is structured ERP data. Extraction is reusable. Matching is not.

23 Bill of materials maintenance (29) · 24 Item master maintenance (28) · 25 Manufacturing routing maintenance (30) · 26 First article inspection (46) · 27 Cost estimating (3) · 28 Engineering change (31)

## Tier 5: not close to AP

Planning, physical or judgment work. Briefed last, and some may be marked not suited.

Credit review (6), customer invoicing (10), return authorization (14), commission calculation (16), requisition entry (17), purchase order entry (19), subcontract (24), document control (32), demand planning (33), material planning (34), production scheduling (35), job release and job traveler (36), material issue (37), labor reporting (38), production reporting and job close (39), maintenance work orders (40), cycle counting (41), inventory transfer (42), shipping execution (43), receiving inspection (45), nonconformance and corrective action (47), calibration records (50), warranty claims (51), journal entries and month-end close (53), price list maintenance (54), time and attendance and payroll (55), employee onboarding and training records (56), safety incident reporting (57).

Accounts payable invoice entry (25) is already a project and is not briefed.
