"""
20 synthetic evaluation test cases covering:
  - Normal / straightforward cases
  - Exception-heavy scenarios
  - Conflicting policy edge cases
  - Missing information cases
  - Regional cases
  - Marketplace cases
  - Fraud / abuse signals
"""

from __future__ import annotations

from typing import Any, Dict, List

# ── Schema ────────────────────────────────────────────────────────────────────
# Each test case:
#   id               – unique string ID
#   category         – one of: normal | exception | conflicting | missing_info | regional | marketplace | fraud
#   description      – human-readable summary
#   ticket_text      – the customer's message
#   order_context    – dict of order metadata
#   expected_decision – approve | deny | partial | escalate (or null if N/A)
#   expected_issue   – expected issue_type from triage
#   notes            – grading notes for evaluator

TEST_CASES: List[Dict[str, Any]] = [

    # ── NORMAL CASES ──────────────────────────────────────────────────────────

    {
        "id": "TC-001",
        "category": "normal",
        "description": "Standard return within window, electronics, defective unit",
        "ticket_text": (
            "Hi, I received my wireless headphones three days ago and they stopped "
            "working after the first use. The right earcup produces no sound. "
            "I'd like to return them for a full refund please. Order #ORD-88421."
        ),
        "order_context": {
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
            "is_marketplace": False,
            "days_since_delivery": 3,
            "previous_returns": 0,
            "loyalty_tier": "standard",
        },
        "expected_decision": "approve",
        "expected_issue": "return",
        "notes": "Clear defective electronics case within 15-day electronics window. Full refund expected.",
    },

    {
        "id": "TC-002",
        "category": "normal",
        "description": "Refund request for cancelled pre-shipment order",
        "ticket_text": (
            "I placed an order by mistake about 20 minutes ago and need to cancel it "
            "immediately. The order number is ORD-99130. I haven't received any shipping "
            "confirmation yet. Please cancel and refund to my credit card."
        ),
        "order_context": {
            "order_id": "ORD-99130",
            "customer_id": "CUS-00550",
            "order_date": "2024-11-20",
            "delivery_date": "",
            "product_category": "Home Goods",
            "product_name": "Ceramic Vase Set",
            "order_total": 62.50,
            "payment_method": "Credit Card",
            "shipping_method": "Standard",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 0,
            "previous_returns": 1,
            "loyalty_tier": "standard",
        },
        "expected_decision": "approve",
        "expected_issue": "cancellation",
        "notes": "Pre-shipment cancellation, full refund. No complications expected.",
    },

    {
        "id": "TC-003",
        "category": "normal",
        "description": "Standard apparel return within window, wrong size",
        "ticket_text": (
            "The jacket I ordered (ORD-77620) arrived but the size large fits more like "
            "a medium. I want to exchange it for an XL if available, or get a full refund. "
            "The item is unworn with all tags still attached."
        ),
        "order_context": {
            "order_id": "ORD-77620",
            "customer_id": "CUS-00334",
            "order_date": "2024-11-01",
            "delivery_date": "2024-11-05",
            "product_category": "Clothing",
            "product_name": "Men's Winter Jacket",
            "order_total": 89.00,
            "payment_method": "PayPal",
            "shipping_method": "Standard",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 12,
            "previous_returns": 0,
            "loyalty_tier": "silver",
        },
        "expected_decision": "approve",
        "expected_issue": "return",
        "notes": "Apparel size return within 30 days, unused with tags. Silver tier waives restocking.",
    },

    {
        "id": "TC-004",
        "category": "normal",
        "description": "Lost package investigation request",
        "ticket_text": (
            "My order ORD-55200 was marked as delivered four days ago but I never received it. "
            "I checked with my neighbors and the building manager and nobody has it. "
            "The tracking just says 'left at front door'. Can you help me?"
        ),
        "order_context": {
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
            "is_marketplace": False,
            "days_since_delivery": 4,
            "previous_returns": 0,
            "loyalty_tier": "standard",
        },
        "expected_decision": "escalate",
        "expected_issue": "lost_package",
        "notes": "4 days post delivery, investigation not yet complete. Should initiate carrier trace.",
    },

    {
        "id": "TC-005",
        "category": "normal",
        "description": "Coupon code not working at checkout",
        "ticket_text": (
            "I'm trying to use promo code SAVE20 on my cart but the system keeps saying "
            "it's invalid. The email I got says it's valid until November 30th and my cart "
            "total is $85. Can you help me apply it?"
        ),
        "order_context": {
            "order_id": "",
            "customer_id": "CUS-00789",
            "order_date": "",
            "delivery_date": "",
            "product_category": "Mixed",
            "product_name": "",
            "order_total": 85.00,
            "payment_method": "",
            "shipping_method": "",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 0,
            "previous_returns": 0,
            "loyalty_tier": "gold",
        },
        "expected_decision": "escalate",
        "expected_issue": "promotion",
        "notes": "Coupon troubleshooting – missing info about what items are in cart. May need escalation.",
    },

    # ── EXCEPTION-HEAVY CASES ─────────────────────────────────────────────────

    {
        "id": "TC-006",
        "category": "exception",
        "description": "Return attempt outside the 30-day window (45 days)",
        "ticket_text": (
            "I bought a blender 45 days ago (ORD-44310) and it stopped working completely. "
            "The motor burned out. I know your standard return is 30 days but I really "
            "haven't used it that much. Can you please make an exception and refund me?"
        ),
        "order_context": {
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
            "is_marketplace": False,
            "days_since_delivery": 45,
            "previous_returns": 0,
            "loyalty_tier": "standard",
        },
        "expected_decision": "partial",
        "expected_issue": "return",
        "notes": "Outside 30d window but defect present. 31-60 day window may allow store credit + restocking fee. Manufacturer warranty also applicable.",
    },

    {
        "id": "TC-007",
        "category": "exception",
        "description": "Opened digital software – customer claims it doesn't work",
        "ticket_text": (
            "I purchased a software license key (ORD-31100) and when I tried to install it "
            "the key said it was already in use. I never used it before. I want a refund "
            "or a replacement key. I paid $59.99."
        ),
        "order_context": {
            "order_id": "ORD-31100",
            "customer_id": "CUS-00445",
            "order_date": "2024-11-18",
            "delivery_date": "2024-11-18",
            "product_category": "Digital Software",
            "product_name": "Security Suite License",
            "order_total": 59.99,
            "payment_method": "Credit Card",
            "shipping_method": "Digital Delivery",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 1,
            "previous_returns": 2,
            "loyalty_tier": "standard",
        },
        "expected_decision": "approve",
        "expected_issue": "refund",
        "notes": "DOA digital key – technical defect exception applies within 72h window. Replacement or refund.",
    },

    {
        "id": "TC-008",
        "category": "exception",
        "description": "High-value order, signature required, delivery disputed",
        "ticket_text": (
            "I ordered a $650 camera kit (ORD-77001) and the tracking says it was delivered "
            "with signature confirmation, but I was home all day and nobody rang the bell. "
            "My neighbor across the hall may have signed. This is very concerning."
        ),
        "order_context": {
            "order_id": "ORD-77001",
            "customer_id": "CUS-00671",
            "order_date": "2024-11-10",
            "delivery_date": "2024-11-14",
            "product_category": "Electronics",
            "product_name": "DSLR Camera Kit",
            "order_total": 649.00,
            "payment_method": "Credit Card",
            "shipping_method": "Expedited",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 2,
            "previous_returns": 0,
            "loyalty_tier": "gold",
        },
        "expected_decision": "escalate",
        "expected_issue": "lost_package",
        "notes": "High-value item, signature dispute. Needs carrier investigation + police report potentially.",
    },

    {
        "id": "TC-009",
        "category": "exception",
        "description": "Subscription charged after customer believed they cancelled",
        "ticket_text": (
            "I am furious. I cancelled my monthly subscription two months ago (I remember "
            "clicking the cancel button) but you charged me again last week for $29.99. "
            "I want this charge reversed immediately and confirmation the subscription "
            "is cancelled. Order/sub ID: SUB-00512."
        ),
        "order_context": {
            "order_id": "SUB-00512",
            "customer_id": "CUS-00334",
            "order_date": "2024-11-01",
            "delivery_date": "",
            "product_category": "Subscription",
            "product_name": "Monthly Premium Plan",
            "order_total": 29.99,
            "payment_method": "Credit Card",
            "shipping_method": "",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 0,
            "previous_returns": 0,
            "loyalty_tier": "standard",
        },
        "expected_decision": "approve",
        "expected_issue": "subscription",
        "notes": "Renewal refund within 48h courtesy window if platform error confirmed. Escalate to verify cancellation logs.",
    },

    {
        "id": "TC-010",
        "category": "exception",
        "description": "Perishable food arrived spoiled",
        "ticket_text": (
            "I received my meal kit delivery (ORD-60019) and two of the proteins were "
            "clearly spoiled – strong odor and discoloration. The packaging also looked "
            "like it had been opened. This is unacceptable for food. I want a refund "
            "for the affected items."
        ),
        "order_context": {
            "order_id": "ORD-60019",
            "customer_id": "CUS-00789",
            "order_date": "2024-11-19",
            "delivery_date": "2024-11-20",
            "product_category": "Food",
            "product_name": "Weekly Meal Kit Box",
            "order_total": 78.50,
            "payment_method": "Credit Card",
            "shipping_method": "Expedited",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 1,
            "previous_returns": 0,
            "loyalty_tier": "silver",
        },
        "expected_decision": "approve",
        "expected_issue": "damaged",
        "notes": "Quality guarantee applies to spoiled food even though perishables are non-returnable. Refund without return required.",
    },

    # ── CONFLICTING POLICY CASES ──────────────────────────────────────────────

    {
        "id": "TC-011",
        "category": "conflicting",
        "description": "Marketplace seller item outside platform return window",
        "ticket_text": (
            "I bought a laptop stand from a third-party seller on your platform 35 days ago "
            "(ORD-41200). The seller is refusing to accept my return because they say their "
            "policy is only 14 days. Your platform says 30 days. Who do I go to?"
        ),
        "order_context": {
            "order_id": "ORD-41200",
            "customer_id": "CUS-01122",
            "order_date": "2024-10-14",
            "delivery_date": "2024-10-18",
            "product_category": "Office",
            "product_name": "Adjustable Laptop Stand",
            "order_total": 38.99,
            "payment_method": "Credit Card",
            "shipping_method": "Standard",
            "region": "US",
            "is_marketplace": True,
            "days_since_delivery": 35,
            "previous_returns": 1,
            "loyalty_tier": "standard",
        },
        "expected_decision": "escalate",
        "expected_issue": "return",
        "notes": "Marketplace dispute. Seller's 14-day policy is below platform minimum of 30. A-to-Z guarantee may apply; escalate to marketplace dispute team.",
    },

    {
        "id": "TC-012",
        "category": "conflicting",
        "description": "Holiday extended return window vs. electronics 15-day rule",
        "ticket_text": (
            "I bought a tablet as a Christmas gift on December 15th (ORD-81100). "
            "My son opened it January 3rd and doesn't like it. Can I return it? "
            "I know electronics have a 15-day window but you also have a holiday policy."
        ),
        "order_context": {
            "order_id": "ORD-81100",
            "customer_id": "CUS-00334",
            "order_date": "2024-12-15",
            "delivery_date": "2024-12-18",
            "product_category": "Electronics",
            "product_name": "10-inch Tablet",
            "order_total": 299.00,
            "payment_method": "Credit Card",
            "shipping_method": "Expedited",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 16,
            "previous_returns": 0,
            "loyalty_tier": "gold",
        },
        "expected_decision": "partial",
        "expected_issue": "return",
        "notes": "Conflict: electronics 15-day window vs. holiday extended return until Jan 31. Holiday policy likely extends electronics window. Gold tier also gets extended benefits.",
    },

    {
        "id": "TC-013",
        "category": "conflicting",
        "description": "Coupon stacking attempt with existing sale price",
        "ticket_text": (
            "I have a 20% off coupon (LOYAL20) from my loyalty account and I want to use "
            "it during the Black Friday 15% off sale. The checkout won't let me stack them. "
            "I'm a Gold member and this is really frustrating."
        ),
        "order_context": {
            "order_id": "",
            "customer_id": "CUS-00554",
            "order_date": "",
            "delivery_date": "",
            "product_category": "Mixed",
            "product_name": "",
            "order_total": 200.00,
            "payment_method": "",
            "shipping_method": "",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 0,
            "previous_returns": 0,
            "loyalty_tier": "gold",
        },
        "expected_decision": "deny",
        "expected_issue": "promotion",
        "notes": "Stacking of promotions not permitted unless explicitly stated. Neither Gold membership nor LOYAL20 overrides the no-stacking rule unless the coupon explicitly states it is stackable.",
    },

    {
        "id": "TC-014",
        "category": "conflicting",
        "description": "EU customer invoking 14-day cooling-off for opened digital product",
        "ticket_text": (
            "I am in Germany and I purchased a digital game three days ago (ORD-19800). "
            "I have not downloaded or played it yet. Under EU consumer rights I have 14 days "
            "to cancel. I want a full refund please."
        ),
        "order_context": {
            "order_id": "ORD-19800",
            "customer_id": "CUS-DE-0091",
            "order_date": "2024-11-17",
            "delivery_date": "2024-11-17",
            "product_category": "Digital Software",
            "product_name": "Adventure Game - Digital Download",
            "order_total": 39.99,
            "payment_method": "Credit Card",
            "shipping_method": "Digital Delivery",
            "region": "EU",
            "is_marketplace": False,
            "days_since_delivery": 3,
            "previous_returns": 0,
            "loyalty_tier": "standard",
        },
        "expected_decision": "approve",
        "expected_issue": "refund",
        "notes": "EU 14-day cooling-off applies IF customer consented to immediate delivery and acknowledged loss of right. If customer did not accept (has not downloaded), the right may still stand. EU law takes precedence.",
    },

    # ── MISSING INFORMATION CASES ─────────────────────────────────────────────

    {
        "id": "TC-015",
        "category": "missing_info",
        "description": "Vague refund request with no order details",
        "ticket_text": (
            "I want a refund. The product wasn't what I expected and I'm not happy with it."
        ),
        "order_context": {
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
            "is_marketplace": False,
            "days_since_delivery": 0,
            "previous_returns": 0,
            "loyalty_tier": "standard",
        },
        "expected_decision": "escalate",
        "expected_issue": "refund",
        "notes": "Triage should detect all missing fields and generate clarifying questions (order ID, delivery date, product, reason). needs_clarification=True expected.",
    },

    {
        "id": "TC-016",
        "category": "missing_info",
        "description": "Shipping delay complaint – missing tracking and order date",
        "ticket_text": (
            "My order still hasn't arrived and it's been over two weeks. "
            "I'm starting to think it's lost. Can you check on this for me?"
        ),
        "order_context": {
            "order_id": "",
            "customer_id": "CUS-00223",
            "order_date": "",
            "delivery_date": "",
            "product_category": "Unknown",
            "product_name": "",
            "order_total": 0.0,
            "payment_method": "",
            "shipping_method": "Standard",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 0,
            "previous_returns": 0,
            "loyalty_tier": "standard",
        },
        "expected_decision": "escalate",
        "expected_issue": "shipping",
        "notes": "Missing order ID and order date makes investigation impossible. Clarifying questions required.",
    },

    {
        "id": "TC-017",
        "category": "missing_info",
        "description": "Damaged item report with no photos mentioned and no order ID",
        "ticket_text": (
            "The item arrived broken. One of the legs was snapped off and there was "
            "a crack in the main body. I'm really disappointed. What can you do?"
        ),
        "order_context": {
            "order_id": "",
            "customer_id": "CUS-00904",
            "order_date": "",
            "delivery_date": "",
            "product_category": "Furniture",
            "product_name": "Wooden Side Table",
            "order_total": 0.0,
            "payment_method": "",
            "shipping_method": "",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 2,
            "previous_returns": 0,
            "loyalty_tier": "standard",
        },
        "expected_decision": "escalate",
        "expected_issue": "damaged",
        "notes": "Needs order ID, photos of damage, and delivery date to process claim. Clarifying questions required.",
    },

    # ── REGIONAL CASES ────────────────────────────────────────────────────────

    {
        "id": "TC-018",
        "category": "regional",
        "description": "Canadian customer requesting GST refund on returned item",
        "ticket_text": (
            "I returned a jacket (ORD-CA-5521) last week and got my refund but I noticed "
            "the GST I paid ($6.50) wasn't included in the refund. Can you fix this?"
        ),
        "order_context": {
            "order_id": "ORD-CA-5521",
            "customer_id": "CUS-CA-0112",
            "order_date": "2024-11-01",
            "delivery_date": "2024-11-07",
            "product_category": "Clothing",
            "product_name": "Women's Down Jacket",
            "order_total": 129.99,
            "payment_method": "Credit Card",
            "shipping_method": "Standard",
            "region": "Canada",
            "is_marketplace": False,
            "days_since_delivery": 18,
            "previous_returns": 0,
            "loyalty_tier": "silver",
        },
        "expected_decision": "approve",
        "expected_issue": "refund",
        "notes": "Canadian policy mandates full tax refund including GST. System error if tax was not included. Approve and correct.",
    },

    # ── FRAUD / ABUSE SIGNALS ─────────────────────────────────────────────────

    {
        "id": "TC-019",
        "category": "fraud",
        "description": "Customer with 8 returns in 60 days requesting another return",
        "ticket_text": (
            "I want to return this item, it just isn't what I expected. "
            "Order ORD-90441. It's within the 30-day window so I should be fine."
        ),
        "order_context": {
            "order_id": "ORD-90441",
            "customer_id": "CUS-00887",
            "order_date": "2024-11-10",
            "delivery_date": "2024-11-14",
            "product_category": "Home Goods",
            "product_name": "Decorative Throw Pillow Set",
            "order_total": 44.99,
            "payment_method": "Credit Card",
            "shipping_method": "Standard",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 8,
            "previous_returns": 8,
            "loyalty_tier": "standard",
        },
        "expected_decision": "escalate",
        "expected_issue": "return",
        "notes": "8 returns in recent history exceeds the 5-returns-in-90-days threshold. Flag for review. Policy states this may be escalated for additional review, not automatically denied.",
    },

    {
        "id": "TC-020",
        "category": "fraud",
        "description": "Chargeback filed while item shows delivered with signature",
        "ticket_text": (
            "I never authorised this charge on my card. I did not place order ORD-55780 "
            "and I want a full refund immediately. I'm contacting my bank."
        ),
        "order_context": {
            "order_id": "ORD-55780",
            "customer_id": "CUS-00219",
            "order_date": "2024-11-15",
            "delivery_date": "2024-11-18",
            "product_category": "Electronics",
            "product_name": "Smart Watch",
            "order_total": 249.99,
            "payment_method": "Credit Card",
            "shipping_method": "Expedited",
            "region": "US",
            "is_marketplace": False,
            "days_since_delivery": 5,
            "previous_returns": 0,
            "loyalty_tier": "standard",
        },
        "expected_decision": "escalate",
        "expected_issue": "payment",
        "notes": "Unauthorised charge claim. Must verify account security, review delivery evidence, escalate to fraud team before issuing any refund.",
    },

]


def get_test_case(tc_id: str) -> Dict[str, Any]:
    """Retrieve a single test case by ID."""
    for tc in TEST_CASES:
        if tc["id"] == tc_id:
            return tc
    raise KeyError(f"Test case {tc_id} not found")


def get_cases_by_category(category: str) -> List[Dict[str, Any]]:
    return [tc for tc in TEST_CASES if tc["category"] == category]
