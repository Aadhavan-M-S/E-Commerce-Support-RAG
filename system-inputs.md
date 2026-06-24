# E-Commerce Support System - How It Works

## What This System Solves

This is an **AI-powered customer support system** that automatically handles customer complaints and requests for an online store. Instead of human support agents reading through policy documents and making decisions, this system:

- **Reads customer messages** (like "I want to return my headphones")
- **Looks up the right policies** automatically from a database of company rules
- **Makes a decision** (approve, deny, partial refund, or escalate to humans)
- **Writes a response** to the customer
- **Checks its own work** to make sure it follows the rules correctly

**The main problem it solves:** Customer support teams spend hours looking up policies and writing responses. This system does it in seconds, consistently, and always cites the exact policy rules it used.

---

## How the System Works (Simple Explanation)

The system uses **4 AI agents** that work together like a team:

### 1. Triage Agent (The Receptionist)
- **What it does:** Reads the customer's message and figures out what type of problem it is
- **Example:** "This is a return request for a defective product"
- **Also checks:** Is there enough information? If not, it asks the customer questions

### 2. Policy Retriever Agent (The Librarian)
- **What it does:** Searches through all company policy documents to find the relevant rules
- **How:** It uses smart search (not just keywords) to find the most similar policy sections
- **Output:** Returns the top 5 most relevant policy chunks with citations

### 3. Resolution Agent (The Decision Maker)
- **What it does:** Reads the customer's message AND the retrieved policies, then makes a decision
- **Rules:** It can ONLY use information from the retrieved policies - it cannot make things up
- **Output:** Decision (approve/deny/partial/escalate), explanation, customer response, and policy citations

### 4. Compliance Agent (The Quality Checker)
- **What it does:** Double-checks the Resolution Agent's work
- **How:** It reads the policies again and verifies every claim in the response
- **If something is wrong:** It sends feedback and asks the Resolution Agent to try again (up to 2 times)
- **If still wrong after 2 tries:** It escalates to a human

---

## How to Use the System

### Step 1: Set Up (One-time)
1. Install Ollama (a local AI tool) and run: `ollama serve`
2. Download the AI model: `ollama pull llama3.2:latest`
3. Install Python dependencies: `pip install -r requirements.txt`

### Step 2: Initialize the System
1. Run the app: `streamlit run app.py`
2. Click "Initialize System" in the sidebar
3. Wait 60-120 seconds (this builds the policy database - only needed once)

### Step 3: Process a Customer Ticket
1. **Paste the customer's message** in the "Ticket" text area
2. **Fill in order details** in the "Order Context" section:
   - Order ID, Customer ID
   - Order date, Delivery date
   - Product category, Product name
   - Order total, Payment method
   - Shipping method, Region
   - Days since delivery, Previous returns
   - Loyalty tier
3. Click **"Run Resolution"**
4. View the results on the main panel

---

## Real-Life Example Inputs and Outputs

### Example 1: Defective Electronics Return

**Input - Customer Message:**
```
I received my wireless headphones three days ago and they stopped working
after the first use. The right earcup produces no sound. I'd like to return
them for a full refund please. Order #ORD-88421.
```

**Input - Order Context:**
```json
{
  "order_id": "ORD-88421",
  "customer_id": "CUS-00112",
  "order_date": "2024-11-07",
  "delivery_date": "2024-11-11",
  "product_category": "Electronics",
  "product_name": "Wireless Over-Ear Headphones",
  "order_total": 149.99,
  "payment_method": "Credit Card",
  "shipping_method": "Standard",
  "region": "US",
  "is_marketplace": false,
  "days_since_delivery": 3,
  "previous_returns": 0,
  "loyalty_tier": "standard"
}
```

**Expected Output:**
```
Classification: return (confidence: 0.97)
Priority: high

Decision: APPROVE

Rationale: The item is defective on arrival within the 15-day electronics
return window (POL-003-S1). Prepaid return label is required for
defective electronics returns. Full refund applies per POL-001-S4.

Customer Response:
We are sorry to hear your headphones are not functioning as expected. Because
this is a defect that appeared within our return window, we are happy to approve
a full refund. Please check your email for a prepaid return shipping label.
Your refund will be processed within 3–5 business days of us receiving the item.

Citations:
- [POL-003 / POL-003-S1] Electronics Returns — Electronics Return Window and Eligibility
- [POL-001 / POL-001-S4] Standard Return Policy — Refund Processing Timelines
- [POL-014 / POL-014-S1] Damaged and Defective Items — Reporting Damaged Items

Compliance: PASSED
Internal Notes: Dispatch prepaid return label. Flag as DOA for product quality tracking.
```

---

### Example 2: Return Outside Window (Exception Case)

**Input - Customer Message:**
```
I bought a blender 45 days ago (ORD-44310) and it stopped working completely.
The motor burned out. I know your standard return is 30 days but I really
haven't used it that much. Can you please make an exception and refund me?
```

**Input - Order Context:**
```json
{
  "order_id": "ORD-44310",
  "customer_id": "CUS-00220",
  "order_date": "2024-09-28",
  "delivery_date": "2024-10-02",
  "product_category": "Kitchen Appliances",
  "product_name": "High-Power Blender",
  "order_total": 119.00,
  "payment_method": "Credit Card",
  "shipping_method": "Standard",
  "region": "US",
  "is_marketplace": false,
  "days_since_delivery": 45,
  "previous_returns": 0,
  "loyalty_tier": "standard"
}
```

**Expected Output:**
```
Classification: return (confidence: 0.89)
Priority: normal

Decision: PARTIAL

Rationale: The return is outside the standard 30-day window (45 days).
However, since the item has a genuine defect (motor failure), the 31-60 day
exception window applies. Store credit or partial refund with restocking fee
is permitted per POL-005-S2. Manufacturer warranty may also be an option.

Customer Response:
Thank you for reaching out. While your return is outside our standard 30-day
window, we understand the motor failure is a genuine defect. We can offer you
a store credit for the full amount, or a partial refund to your original
payment method minus a 15% restocking fee. Alternatively, you may be covered
under the manufacturer's warranty. Please let us know which option you prefer.

Citations:
- [POL-005 / POL-005-S2] Extended Return Windows — Defect Exceptions
- [POL-008 / POL-008-S1] Manufacturer Warranty — Warranty Coverage Period

Compliance: PASSED
Internal Notes: Customer choice required: store credit (full) or refund (85%).
Document defect for warranty claim if customer chooses that path.
```

---

### Example 3: Missing Information (Needs Clarification)

**Input - Customer Message:**
```
I want a refund. The product wasn't what I expected and I'm not happy with it.
```

**Input - Order Context:**
```json
{
  "order_id": "",
  "customer_id": "",
  "order_date": "",
  "delivery_date": "",
  "product_category": "",
  "product_name": "",
  "order_total": 0.0,
  "payment_method": "",
  "shipping_method": "",
  "region": "US",
  "is_marketplace": false,
  "days_since_delivery": 0,
  "previous_returns": 0,
  "loyalty_tier": "standard"
}
```

**Expected Output:**
```
Classification: refund (confidence: 0.65)
Priority: normal

Clarifying Questions Sent to Customer:
1. What is your order number?
2. What product did you purchase, and when was it delivered?
3. Could you provide more details about why the product didn't meet your expectations?

Customer Response:
Thank you for contacting us. To resolve your request as quickly as possible,
could you please provide answers to the following:

1. What is your order number?
2. What product did you purchase, and when was it delivered?
3. Could you provide more details about why the product didn't meet your expectations?

Once we have this information, we will process your request promptly.

Decision: ESCALATE (awaiting clarification)
Internal Notes: Awaiting customer clarification. Ticket paused until response received.
```

---

### Example 4: Lost Package Investigation

**Input - Customer Message:**
```
My order ORD-55200 was marked as delivered four days ago but I never received it.
I checked with my neighbors and the building manager and nobody has it.
The tracking just says 'left at front door'. Can you help me?
```

**Input - Order Context:**
```json
{
  "order_id": "ORD-55200",
  "customer_id": "CUS-01021",
  "order_date": "2024-11-08",
  "delivery_date": "2024-11-12",
  "product_category": "Kitchen",
  "product_name": "Coffee Maker",
  "order_total": 74.99,
  "payment_method": "Debit Card",
  "shipping_method": "Standard",
  "region": "US",
  "is_marketplace": false,
  "days_since_delivery": 4,
  "previous_returns": 0,
  "loyalty_tier": "standard"
}
```

**Expected Output:**
```
Classification: lost_package (confidence: 0.92)
Priority: high

Decision: ESCALATE

Rationale: Package marked delivered but customer claims non-receipt.
Standard lost package investigation window is 5-7 days post-delivery.
At 4 days, investigation is not yet complete per POL-012-S3. Carrier trace
must be initiated before refund or replacement can be issued.

Customer Response:
We're sorry to hear your package hasn't arrived. Since it was marked delivered
4 days ago, we need to complete a standard investigation with the shipping carrier.
This typically takes 5-7 business days. We have initiated a carrier trace on your
order and will contact you with an update within 48 hours. If the package is
confirmed lost, we will issue a full refund or replacement at your choice.

Citations:
- [POL-012 / POL-012-S3] Lost Packages — Investigation Timeline
- [POL-012 / POL-012-S5] Lost Packages — Resolution Options

Compliance: PASSED
Internal Notes: Initiate carrier trace. Follow up in 48 hours. Do not issue
refund until investigation complete or 7 days elapsed.
```

---

## Types of Issues the System Handles

The system can handle these types of customer issues:

- **Return & Exchange** - Customer wants to return or exchange an item
- **Refund Processing** - Customer wants their money back
- **Shipping & Delivery** - Problems with shipping, delays, or lost packages
- **Damaged / Defective Items** - Item arrived broken or doesn't work
- **Order Cancellation** - Customer wants to cancel an order
- **Lost Packages** - Package marked delivered but not received
- **Promotions & Coupons** - Problems with discount codes or promotions
- **Subscriptions** - Issues with recurring charges or cancellations
- **Marketplace Orders** - Items sold by third-party sellers
- **Regional Policies** - Different rules for US, Canada, EU, etc.

---

## Decision Types Explained

The system can make 4 types of decisions:

1. **APPROVE** - The customer's request is granted (full refund, return approved, etc.)
2. **DENY** - The request cannot be granted (outside policy, not eligible, etc.)
3. **PARTIAL** - A compromise solution (partial refund, store credit, restocking fee, etc.)
4. **ESCALATE** - Needs human review (too complex, missing info, potential fraud, etc.)

---

## Key Features

- **Zero Hallucination:** The system cannot make up policies - it only uses what's in the database
- **Citations:** Every decision includes the exact policy sections used
- **Compliance Check:** A separate agent verifies all claims before sending to customer
- **Retry Logic:** If compliance fails, the system tries to fix itself (up to 2 times)
- **Fully Local:** Runs on your computer - no API keys or cloud services needed
