# Process catalog: manual-input work in a manufacturer

Status: draft 0.1, 2026-12-31. Not approved. Written from general industry knowledge, not from measurements at any company. No row is a commitment to build.

Purpose: one list of every business process where a person keys, re-keys, checks or chases information by hand, named with its standard industry term, so each can be considered for automation on its own terms.

## Terms this catalog needs

Proposed for the glossary. None is in the owner's glossary yet.

| Term | Meaning | Not to be confused with |
|---|---|---|
| Business process | A repeatable set of steps that turns an input into a business result. | A module, which is the software area that supports it. |
| Process catalog | The one list of business processes considered for automation, each with a standard name. | The project register, which lists only chartered projects. |
| Process brief | A one-page draft describing one process before a charter: trigger, input, manual steps, system of record, volume, candidate success metrics. | A project charter, which is approved by interview. |
| Quote-to-cash (Q2C) | The end-to-end process from a customer inquiry to money received. Order-to-cash is its later part. | Order-to-cash. |
| Plan-to-produce (P2M) | The end-to-end process from demand to finished goods. | Procure-to-pay. |
| Record-to-report (R2R) | The end-to-end process from accounting entries to financial statements. | Accounts payable. |
| Hire-to-retire (H2R) | The end-to-end process covering an employee from hiring to leaving. | Payroll alone. |
| Design-to-release | The end-to-end process from an engineering design to a released, buildable item. | Manufacturing routing. |

"Node" is not used. What the owner called a node is a **business process** in this catalog. It becomes a **project** in the base when it gets a charter.

## Informal words and the standard term

| Informal | Standard term | Note |
|---|---|---|
| Quote entry | Quotation entry, from a request for quotation (RFQ) | |
| Quote follow up | Quotation follow-up | |
| Sales order entry | Sales order entry | Same. |
| Purchase order confirmations | Purchase order acknowledgment | The supplier's confirmation of price, quantity and date. |
| Accounts receivables | Accounts receivable (AR): invoicing, cash application, collections | Three separate processes. |
| Printing jobs | Job release, producing the job traveler (shop packet) | My reading. Confirm. |
| Manufacturing engineering | Method of manufacture: bill of materials and manufacturing routing maintenance | |
| Making planning | Production planning and production scheduling | My reading. Confirm. |

## Catalog

"Writes to" names the kind of record changed in the ERP. "Glossary" says whether the glossary already covers the process term.

### Quote-to-cash

| # | Business process | Usual role | Manual input today | Writes to | Glossary |
|---|---|---|---|---|---|
| 1 | Customer inquiry handling | Customer service representative | Reads emails and calls, answers order status, price and availability | Nothing, or a CRM note | New |
| 2 | Quotation entry | Inside sales, estimator | Re-keys an RFQ from email or PDF into a quote; looks up price and lead time | Quote | CPQ only |
| 3 | Cost estimating | Estimator, manufacturing engineer | Builds material, labor and outside-process cost for a custom item | Quote worksheet | New |
| 4 | Quotation follow-up | Inside sales | Tracks open quotes, sends reminders, records won or lost | Quote, CRM | New |
| 5 | Customer master maintenance | Customer service, credit | Keys new customers, ship-to addresses, terms, tax status | Customer | New |
| 6 | Credit review | Credit analyst | Checks credit limit and past-due balance before an order releases | Customer, order hold | New |
| 7 | Sales order entry | Customer service representative | Re-keys the customer's purchase order into a sales order; checks it against the quote | Sales order | Order management |
| 8 | Order acknowledgment | Customer service representative | Sends confirmation of price, quantity and ship date | Outbound document | New |
| 9 | Sales order change | Customer service representative | Keys date, quantity and price changes requested by the customer | Sales order | New |
| 10 | Customer invoicing | Billing clerk | Reviews shipments, adds freight and charges, releases invoices | AR invoice | AR |
| 11 | Cash application | AR clerk | Matches incoming payments and remittance advice to open invoices | Cash receipt | New |
| 12 | Collections | AR clerk, credit | Works the aging report, sends reminders, logs promises to pay | AR notes | New |
| 13 | Deduction and credit memo processing | AR clerk | Investigates short payments, issues credits | Credit memo | New |
| 14 | Return authorization (RMA) | Customer service, quality | Approves a return, keys the RMA, tracks receipt and disposition | RMA | New |
| 15 | Sales tax exemption certificates | AR clerk | Collects, files and renews certificates | Customer tax record | New |
| 16 | Commission calculation | Accounting | Computes sales commissions from invoices and rules | Commission report | New |

### Procure-to-pay

| # | Business process | Usual role | Manual input today | Writes to | Glossary |
|---|---|---|---|---|---|
| 17 | Requisition entry | Requester, buyer | Keys a purchase request | Requisition | Procurement |
| 18 | Supplier RFQ and quote comparison | Buyer | Sends RFQs, keys supplier quotes, compares them | Supplier price list | New |
| 19 | Purchase order entry | Buyer | Turns requisitions and planning suggestions into purchase orders | Purchase order | Procurement |
| 20 | Purchase order acknowledgment | Buyer | Reads supplier confirmations, updates price and promise date | Purchase order | New |
| 21 | Expediting | Buyer, expediter | Chases late purchase orders, updates dates | Purchase order | New |
| 22 | Supplier master maintenance | Purchasing, AP | Onboards suppliers: W-9, terms, bank details | Supplier | New |
| 23 | Receiving | Receiving clerk | Keys a receipt from the packing slip against the purchase order | Receipt | WMS |
| 24 | Subcontract (outside processing) | Buyer, planner | Ships parts out, tracks them, receives them back | Subcontract PO, job | New |
| 25 | Accounts payable invoice entry | AP clerk | Keys supplier invoices and checks them against the purchase order and receipt | AP invoice | AP |
| 26 | Freight audit | AP clerk, logistics | Checks carrier invoices against quoted rates and shipments | AP invoice | Freight terms only |
| 27 | Expense report processing | AP clerk | Keys and checks employee expenses and card statements | AP invoice or journal | New |

### Design-to-release

| # | Business process | Usual role | Manual input today | Writes to | Glossary |
|---|---|---|---|---|---|
| 28 | Item master maintenance | Engineering, data clerk | Creates part numbers, descriptions, units, classes | Part | New |
| 29 | Bill of materials maintenance | Design engineer | Keys the BOM from a drawing or CAD export | BOM | BOM |
| 30 | Manufacturing routing maintenance | Manufacturing engineer | Keys operations, work centers, setup and run times | Routing | Manufacturing routing |
| 31 | Engineering change (ECR and ECO) | Engineer, document control | Routes the request, updates revisions, notifies affected jobs and orders | Revision, BOM, routing | PLM only |
| 32 | Document control | Document control clerk | Releases drawings and specifications, controls revisions | Attachments | New |

### Plan-to-produce

| # | Business process | Usual role | Manual input today | Writes to | Glossary |
|---|---|---|---|---|---|
| 33 | Demand planning | Planner, sales | Keys the forecast | Forecast | New |
| 34 | Material planning (MRP review) | Planner | Reviews planning suggestions, firms jobs and purchase suggestions | Job, PO suggestion | New |
| 35 | Production scheduling | Scheduler | Sequences jobs, adjusts dates, often in a spreadsheet | Job schedule | Production scheduling |
| 36 | Job release and job traveler | Planner, production clerk | Releases the job, prints the traveler, drawings and labels | Job | New |
| 37 | Material issue | Material handler | Keys material issued to a job | Inventory transaction | New |
| 38 | Labor reporting | Operator, supervisor | Keys time and quantity per operation, often from paper | Labor transaction | MES |
| 39 | Production reporting and job close | Supervisor, cost accountant | Reports completions and scrap, reviews variances, closes the job | Job | New |
| 40 | Maintenance work orders | Maintenance planner | Keys preventive and breakdown work orders | Maintenance record | New |

### Inventory, shipping and quality

| # | Business process | Usual role | Manual input today | Writes to | Glossary |
|---|---|---|---|---|---|
| 41 | Cycle counting | Inventory clerk | Counts, keys counts, investigates differences | Inventory adjustment | Inventory management |
| 42 | Inventory transfer | Material handler | Keys moves between bins and warehouses | Inventory transaction | WMS |
| 43 | Shipping execution | Shipping clerk | Packs, keys the shipment, prints packing list, bill of lading and labels, books the carrier | Shipment | Shipping execution |
| 44 | Export documentation | Shipping clerk, compliance | Prepares commercial invoice and export filings | Outbound document | New |
| 45 | Receiving inspection | Quality inspector | Records inspection results against the receipt | Inspection record | QMS |
| 46 | First article inspection | Quality inspector | Fills the inspection report from the drawing | Inspection record | New |
| 47 | Nonconformance and corrective action | Quality engineer | Keys the nonconformance report, runs the corrective action | NCR, CAPA | QMS |
| 48 | Supplier corrective action | Quality engineer, buyer | Issues the request to the supplier and tracks the reply | SCAR | New |
| 49 | Certificate of conformance and material certificates | Quality clerk | Collects supplier certificates, produces customer certificates | Attachments, outbound document | New |
| 50 | Calibration records | Quality technician | Tracks gauges and due dates | Calibration record | New |
| 51 | Warranty claims | Customer service, quality | Keys the claim, decides repair, replace or credit | Claim | New |

### Record-to-report and hire-to-retire

| # | Business process | Usual role | Manual input today | Writes to | Glossary |
|---|---|---|---|---|---|
| 52 | Bank reconciliation | Accountant | Matches bank lines to the ledger | Bank reconciliation | New |
| 53 | Journal entries and month-end close | Accountant | Keys accruals, allocations and reconciliations | General ledger | GL only |
| 54 | Price list maintenance | Sales operations, accounting | Updates prices and discounts | Price list | New |
| 55 | Time and attendance, payroll | Payroll clerk | Corrects punches, keys payroll changes | Payroll | New |
| 56 | Employee onboarding and training records | HR | Keys the new hire, tracks required training | Employee record | New |
| 57 | Safety incident reporting | Safety manager | Keys incident reports and regulatory logs | Incident log | New |

## Parent and child processes

Each business process stands alone. A brief names another process only when one is the direct parent or child of the other. A child acts on the record its parent creates and would not exist without it. Confirmed by the owner on 2026-12-31:

| Parent | Children |
|---|---|
| Quotation entry (2) | Cost estimating (3), quotation follow-up (4) |
| Sales order entry (7) | Order acknowledgment (8), sales order change (9) |
| Customer invoicing (10) | Cash application (11), collections (12), deduction and credit memo processing (13) |
| Purchase order entry (19) | Purchase order acknowledgment (20), expediting (21) |
| Receiving (23) | Receiving inspection (45) |
| Job release and job traveler (36) | Material issue (37), labor reporting (38), production reporting and job close (39) |
| Nonconformance and corrective action (47) | Supplier corrective action (48) |

Every other process has no parent and no children in this catalog.

## What this draft does not have

- **Volumes.** No row has transactions per month or hours per week. Ranking by value needs those numbers from one real company.
- **Fit.** Whether a process suits a fixed pipeline, a drafting assistant, or no automation is judged in its brief, not here.
- **Company specifics.** Nothing here was checked against how any one company does the work.
