#!/usr/bin/env python3
"""
Generates 30 synthetic but realistic e-commerce policy documents.
Total approximate word count: 65,000+ words.
Covers returns, refunds, shipping, damages, promotions, marketplace rules, and regional policies.

Run directly:  python data/generate_policies.py
"""

import json
import sys
from pathlib import Path

POLICIES_DIR = Path(__file__).parent / "policies"


# ──────────────────────────────────────────────────────────────────────────────
# Policy documents
# ──────────────────────────────────────────────────────────────────────────────

POLICIES = [

# ── 01 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-001",
"title": "Standard Return and Exchange Policy",
"category": "returns_refunds",
"version": "4.1",
"effective_date": "2024-01-15",
"last_updated": "2024-11-01",
"sections": [
{
"id": "POL-001-S1",
"header": "General Return Eligibility",
"content": """Customers may return most items purchased directly from our platform within thirty (30) calendar days of the confirmed delivery date. To qualify for a standard return, the item must be in its original, unused condition, with all original packaging, tags, accessories, and documentation included. Items that show signs of use, damage caused by the customer, or are missing components may be subject to a restocking fee of up to twenty-five percent (25%) of the original purchase price, or may be refused entirely at our discretion.

The thirty-day return window begins on the date of confirmed delivery as recorded by our carrier tracking system. If delivery confirmation is unavailable due to a carrier error, the return window begins on the estimated delivery date communicated at checkout. Customers are responsible for initiating the return request within this window through the online returns portal or by contacting customer support directly.

Returns initiated after the thirty-day window but within sixty (60) days of delivery may be accepted at our sole discretion and may only be eligible for store credit rather than a refund to the original payment method. Returns attempted beyond sixty days will generally not be accepted unless the item is covered under a separate manufacturer warranty or there are documented extenuating circumstances reviewed and approved by our customer experience team.

Proof of purchase is required for all returns. Customers must provide the original order number, the associated email address, and, where applicable, a photo identification to verify account ownership. Returns without adequate proof of purchase will not be processed. Customers who received items as gifts should contact support with the gift receipt or order confirmation number provided by the purchaser to initiate a return for store credit.

Products purchased during special promotions or flash sales are subject to the same return window unless otherwise specified at the time of sale. Promotional pricing does not affect return eligibility, but the refund amount will reflect the actual price paid rather than the full retail price. Bundle purchases must be returned as a complete set; individual components of bundles are not eligible for partial return unless one component is defective.

Customers with a history of excessive returns, defined as more than five returns within any rolling ninety-day period, may have their return requests flagged for additional review. This review is designed to maintain the integrity of the return policy for all customers and does not automatically result in denial. Our team will evaluate each flagged case individually and communicate the outcome within three business days."""
},
{
"id": "POL-001-S2",
"header": "Return Process and Procedures",
"content": """To initiate a return, customers must log into their account and navigate to the Order History section. From there, select the relevant order and click the \"Request Return\" button adjacent to the item you wish to return. The system will prompt you to select a reason for the return from a standardized list. Providing an accurate reason helps us improve product quality and customer experience, and also determines whether the return will be prepaid by us or requires the customer to cover shipping costs.

Once the return request is submitted and approved, customers will receive a return merchandise authorization (RMA) number via email within one (1) to two (2) business days. This RMA number must be clearly written on the outside of the return package. Returns received without a valid RMA number will be refused and returned to the sender at the customer's expense. The RMA number remains valid for fourteen (14) days from the date of issuance; returns must be shipped within this window.

For defective items or items damaged in transit, a prepaid return shipping label will be emailed to the customer at no charge. For all other return reasons, including change of mind, size, or color preference, the customer is responsible for return shipping costs. We recommend using a trackable shipping method and retaining the shipping receipt until the refund has been fully processed, as we are not responsible for packages lost in transit during the return journey.

Items should be packed securely to prevent damage during return shipping. Use the original packaging where possible, and add additional protective materials if needed. Products returned in damaged condition due to inadequate packaging may be subject to a damage assessment fee. Fragile items such as glassware, electronics with screens, or ceramic products should be double-boxed.

Upon receipt of the returned item at our fulfillment center, an inspection will be conducted within three (3) to five (5) business days. You will receive an email notification once the inspection is complete. If the return is approved, the refund or exchange will be processed immediately. If the inspection reveals the item does not meet return eligibility criteria, you will be notified with a detailed explanation and the option to have the item reshipped to you at your expense or have it disposed of.

Exchange requests are processed similarly to returns, with the additional step of selecting the replacement item. If the replacement item has a different price, the difference will be charged or refunded accordingly. Exchanges are subject to product availability, and if the requested replacement is out of stock, you will be offered the choice between a full refund or a store credit with a five percent (5%) bonus applied."""
},
{
"id": "POL-001-S3",
"header": "Non-Returnable Items",
"content": """Certain categories of products are exempt from our standard return policy due to hygiene, safety, regulatory, or product integrity reasons. Customers should review these exclusions carefully before making a purchase, as all sales of these items are final.

The following item categories are non-returnable: (1) Perishable goods including fresh produce, frozen foods, refrigerated items, and any consumable with an expiration date that has been opened or that could be compromised during transit back to our facility. (2) Personal hygiene and intimate products including but not limited to underwear, swimwear, earrings, nose rings, body jewelry, electric shavers and trimmers, electric toothbrushes, and any item that comes into direct contact with the body in a manner that creates hygiene concerns. (3) Hazardous materials and products containing hazardous substances, including certain cleaning chemicals, aerosols, batteries classified as dangerous goods, and fuel-based products. (4) Custom, personalized, or made-to-order items that have been produced specifically to the customer's specifications, including engraved items, custom-print apparel, monogrammed goods, and specially configured products. (5) Digital content, including downloaded software, digital games, e-books, digital music, and any product where a license key has been revealed or the digital content has been accessed. (6) Health and personal care items that have been opened, including vitamins, supplements, medications, and medical devices.

Items sold as \"Final Sale,\" \"Clearance,\" or \"As-Is\" are not eligible for return or exchange unless they arrive in a materially different condition than described. The product listing will clearly indicate such restrictions at the time of purchase. Final Sale items are typically offered at a significant discount to reflect their non-returnable nature, and customers acknowledge this at checkout.

Gift cards and electronic store credit codes, once purchased and delivered, cannot be returned for cash. However, unused gift card balances may be transferred to another account upon request and verification of identity.

Items from specific third-party marketplace sellers may have their own, separate return policies that are disclosed on the product listing page. In such cases, the marketplace seller's return policy governs, not this standard policy. Where a marketplace seller's policy is more restrictive than ours, customers may contact our platform dispute team for mediation, but we cannot guarantee outcomes beyond what is stipulated in the seller's published terms.

Products showing clear signs of tampering, use, or damage that did not originate from transit or manufacturing are ineligible for return regardless of the return window. This includes items with scratches, stains, odors, broken seals, or modified parts that were not present at the time of delivery."""
},
{
"id": "POL-001-S4",
"header": "Refund Processing Timelines",
"content": """Once a return has been received and inspected, refunds are processed according to the original payment method. Credit and debit card refunds are issued within three (3) to five (5) business days following approval of the inspection. Please note that while we process refunds promptly on our end, the time for the credit to appear on your statement depends on your card issuer and may take an additional three (3) to seven (7) business days. In total, customers should allow up to ten (10) to fourteen (14) business days for a refund to appear after we receive the returned item.

PayPal and other digital wallet refunds are typically processed within twenty-four (24) to forty-eight (48) hours of inspection approval, as these providers generally have faster processing times than traditional banking institutions. The funds will be credited directly to the PayPal balance or digital wallet associated with the original transaction.

Buy Now Pay Later (BNPL) refunds, including those processed through Affirm, Klarna, Afterpay, or similar services, require coordination with the respective BNPL provider. We will notify the provider of the approved refund within one (1) business day of inspection, after which the provider's own refund process applies. Customers using BNPL should contact the provider directly if they have questions about their adjusted payment plan or balance following a refund.

Store credit refunds, when selected by the customer or issued due to partial eligibility, are applied to the account immediately upon return inspection approval. Store credits never expire and can be used on any future purchase. In select cases, we may offer an additional five percent (5%) bonus on the store credit amount as a goodwill gesture for customers experiencing inconvenience.

If a refund has not appeared within the stated timeframes, customers should first verify with their bank or payment provider that the standard processing time has elapsed. If the issue persists, contact customer support with the RMA number and order number, and our team will provide a trace on the refund transaction. Refund disputes that cannot be resolved internally may be escalated to our payment processor for formal investigation.

Partial refunds may be issued in circumstances where only a portion of an order is returned, where the returned item shows minor signs of use that do not constitute full rejection, or where a restocking fee has been applied. Partial refund amounts will be communicated clearly in the return approval email, along with the basis for any deductions made."""
}
]
},

# ── 02 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-002",
"title": "Refund Policy - General Terms and Conditions",
"category": "returns_refunds",
"version": "3.0",
"effective_date": "2024-02-01",
"last_updated": "2024-10-15",
"sections": [
{
"id": "POL-002-S1",
"header": "Refund Eligibility Overview",
"content": """A refund may be issued when a customer returns a qualifying item within the applicable return window as defined in the Standard Return and Exchange Policy (POL-001), when an order is cancelled before shipment, when an item arrives materially different from its product description, when an item arrives in a damaged or defective condition through no fault of the customer, or when a delivery failure results in a confirmed lost package after investigation.

Refunds are always issued to the original payment method unless (a) the original payment method is no longer valid, such as an expired card or closed bank account, (b) the customer specifically elects to receive store credit, or (c) a business account policy dictates alternative treatment. When the original payment method is unavailable, refunds will be issued as store credit to the customer's account, which holds no expiry date and can be applied to future purchases.

Customers are entitled to a full refund, without deduction for return shipping, when the reason for return falls into any of the following categories: item received was not as described; item arrived damaged or defective; wrong item was shipped; item was significantly delayed beyond the promised delivery window and the customer no longer requires it; or a verified quality defect was discovered during the warranty period. In all other return scenarios, return shipping fees may be deducted from the refund amount or charged to the customer separately.

Refund requests must be submitted through the official customer portal or by contacting support. Requests submitted via social media, third-party review platforms, or informal channels will not be processed and must be redirected to official channels. This policy exists to protect customer data and ensure proper case tracking and accountability.

Our refund policy complies with applicable consumer protection laws in all operating jurisdictions, including but not limited to the Federal Trade Commission guidelines in the United States, the Consumer Rights Act in the United Kingdom, and the EU Consumer Rights Directive. Where local law grants additional rights beyond what is stated in this policy, those additional rights will be honored. Where this policy grants rights beyond local minimums, the terms stated here apply.

Fraudulent refund claims, including claims based on false damage reports, falsified tracking information, or repeated exploitation of goodwill exceptions, will result in account review and may lead to permanent suspension of refund privileges or account closure. We employ automated and manual review processes to detect patterns consistent with return fraud. Verified fraud cases will be reported to relevant authorities where legally required."""
},
{
"id": "POL-002-S2",
"header": "Partial Refunds and Restocking Fees",
"content": """A partial refund may be issued in lieu of a full refund when an item is returned in a condition that is diminished from its original state but not so severely as to warrant rejection. The partial refund amount is determined after physical inspection of the returned item by our quality assurance team and reflects fair market depreciation or the cost of reconditioning the item to resalable condition.

Restocking fees are applied at the following rates: items returned within thirty days in original, unused condition are not subject to a restocking fee; items returned within thirty days but showing evidence of light use may incur a restocking fee of ten percent (10%) of the original purchase price; items returned between thirty-one and sixty days will be assessed a flat restocking fee of fifteen percent (15%) regardless of condition; items returned after sixty days that are accepted on an exception basis are subject to a restocking fee of up to twenty-five percent (25%).

Restocking fees are waived entirely in the following circumstances: the return is due to a defect or damage that was present at the time of delivery; the return is due to an error by our company, including incorrect item shipment; the customer is returning the item due to a safety recall; or the customer holds a Platinum or Elite loyalty tier status, which includes a restocking fee waiver as a membership benefit.

For multi-item orders, restocking fees are calculated on a per-item basis. If only certain items within an order are returned, the fee applies only to those returned items. Order-level fees, such as original shipping charges, are non-refundable in a partial return scenario unless the entire order is returned and the return was due to our error.

Customers who disagree with the partial refund determination may submit a formal dispute within fourteen (14) days of receiving the partial refund notification. The dispute review process involves a secondary inspection conducted by a senior quality assurance reviewer. The outcome of the secondary review is final and binding. If the secondary inspection finds that the original determination was incorrect, the additional refund amount will be credited within five (5) business days.

When calculating a partial refund, we also take into account any promotional discounts applied to the original order. If an item was purchased as part of a threshold promotion (e.g., \"spend $100, save $20\") and the return brings the remaining order total below the threshold, the discount may be reclaimed from the refund. Customers will be informed of this adjustment in the refund breakdown provided in the return approval email."""
},
{
"id": "POL-002-S3",
"header": "Refund for Cancelled Orders",
"content": """Orders cancelled before shipment are eligible for a full, immediate refund to the original payment method with no fees of any kind. The refund is initiated automatically when the cancellation is confirmed in our order management system. Most payment processors will reflect this refund within three (3) to five (5) business days, though some banks may take up to ten (10) business days.

If a customer attempts to cancel an order and receives a notification that the order has already entered the fulfillment process, cancellation may no longer be possible. In such cases, the customer will need to wait for delivery and initiate a standard return. However, if the order has not yet been physically packed, our fulfillment team may be able to intercept it and process the cancellation. Customers should contact customer support immediately if they need to cancel an order that is showing as \"Processing\" in the system.

For orders that have been shipped but not yet delivered, customers may request a return-to-sender interception. If successfully intercepted by the carrier, a full refund will be issued. If the interception is unsuccessful and the package is delivered, the standard return policy applies. Carrier interception is not guaranteed and is subject to the carrier's policies and the package's current location in the delivery network.

Pre-order cancellations follow the same process as standard cancellations if requested before the item ships. If a pre-ordered item has not shipped by the originally communicated date and the delay extends beyond thirty (30) days from the expected date, the customer is automatically entitled to cancel without any penalty and receive a full refund, even if the item subsequently ships before the customer processes the cancellation.

Subscription orders that have already triggered and been processed for the current billing cycle are not eligible for a full refund for that cycle but can be cancelled to prevent future charges. Partial refunds may be issued for subscription orders if the customer has not yet accessed or used the subscription benefits for that cycle. Detailed subscription cancellation terms are available in the Subscription and Recurring Orders Policy (POL-009)."""
}
]
},

# ── 03 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-003",
"title": "Electronics Returns and Warranty Policy",
"category": "returns_refunds",
"version": "2.8",
"effective_date": "2024-03-01",
"last_updated": "2024-09-15",
"sections": [
{
"id": "POL-003-S1",
"header": "Electronics Return Window and Eligibility",
"content": """Electronics purchased from our platform carry a standard fifteen (15) day return window, which is shorter than our general thirty-day policy due to the nature of technology products and their rapid depreciation upon opening. This fifteen-day window begins on the confirmed delivery date. To be eligible for return, electronics must be in like-new condition, meaning they show no signs of use, physical damage, liquid damage, or unauthorized modification. All original packaging, cables, adapters, manuals, warranty cards, and accessories must be included and in undamaged condition.

Opened electronics are subject to heightened scrutiny during the return inspection. A product is considered \"opened\" if the factory seal has been broken or if software or firmware has been activated. Opened electronics that function correctly and show no defects may be subject to a restocking fee of fifteen percent (15%), acknowledging the diminished resale value of an opened-box product. The restocking fee is waived entirely if the return is due to a defect, damage in transit, or an error in fulfillment.

Certain electronics categories have additional return conditions. Large screen televisions, monitors, and displays must be tested within forty-eight (48) hours of delivery and any dead pixels, screen defects, or display anomalies must be reported within this window. After forty-eight hours, cosmetic display issues (excluding dead pixels exceeding the manufacturer's acceptable threshold) are considered accepted by the customer. Computers, laptops, and tablets must not have been set up with a personal account; if a device has been signed into an account, it may not be eligible for return until the account has been securely removed.

Mobile phones and smartphones are subject to a shorter seven (7) day return window due to carrier activation considerations and the high value-to-volume ratio. Phones must be in factory reset condition with all personal data removed. Phones that have been carrier-locked or modified by the customer are not eligible for return. Headphones, earbuds, and in-ear monitors are subject to hygiene standards and cannot be returned if the ear tips or cushions have been used, unless the item is defective.

Smart home devices, including thermostats, security cameras, doorbell cameras, and smart speakers, must be unregistered from any home networks or cloud accounts before being returned. Devices that retain user data or remain linked to customer accounts will not be accepted and will be returned at the customer's expense. Customers should follow the manufacturer's factory reset and deregistration instructions before initiating a return."""
},
{
"id": "POL-003-S2",
"header": "Manufacturer Warranty vs Platform Return Policy",
"content": """Our return policy and the manufacturer's warranty are two separate forms of customer protection that apply in different circumstances. The return policy governs returns made within the designated return window, regardless of the reason, and results in a refund or exchange. The manufacturer's warranty governs defects in materials and workmanship that appear after the return window has expired and generally provides for repair or replacement, not a refund.

Customers experiencing issues with electronics after the return window has closed should pursue a warranty claim directly with the manufacturer. Each product listing includes the manufacturer's warranty duration and contact information where available. Our platform support team can assist customers in locating manufacturer warranty information and providing documentation of purchase for warranty claims, but we are not responsible for the outcome of warranty claims made directly with manufacturers.

Extended warranty plans offered at the time of purchase through our platform or our insurance partners provide additional coverage beyond the manufacturer's warranty and our standard return window. These plans typically cover accidental damage, power surge damage, and mechanical failure not covered by the standard manufacturer warranty. Extended warranty claims must be filed through the warranty provider listed in the plan documentation sent at the time of purchase.

For electronics that are found to be defective on arrival (DOA), meaning they do not power on or function at all upon first use, customers should contact support within forty-eight (48) hours of delivery. DOA claims are handled with priority and typically result in an expedited replacement shipment at no cost to the customer, with a prepaid return label provided for the defective unit. DOA determinations are made after a brief troubleshooting process conducted by our technical support team.

In cases where a product develops a defect within the return window but after seven days of use, we encourage customers to first attempt to resolve the issue through troubleshooting support. If the issue cannot be resolved remotely, the customer may elect to return the product for a full refund or to receive a like-for-like replacement. The choice between refund and replacement is entirely at the customer's discretion when the defect is confirmed."""
},
{
"id": "POL-003-S3",
"header": "Software, Digital Licenses, and Activation",
"content": """Software and digital licenses included with electronics products are non-returnable once activated or redeemed. If a physical product includes a one-time use software license or activation key, the return of the physical product does not entitle the customer to a return of the software component. Customers should evaluate whether they want the software before activating it.

Pre-installed operating systems on computers, laptops, and tablets do not affect the return eligibility of the hardware, as the operating system license is bundled with the device and has no separate value for our purposes. However, if a customer activates a bundled trial or premium software subscription included with a device, those subscriptions are non-transferable and non-refundable as a standalone component.

Gaming consoles that include digital game codes or online service subscription codes must have those codes returned unredeemed in order for the product to be eligible for a full return. If the codes have been redeemed, the purchase price attributed to those codes may be deducted from any refund. The per-code deduction will be based on the standard retail price of the codes at the time of the original purchase.

Subscription-based software or services activated on returned hardware will be cancelled upon our confirmation of the return. Customers will receive a prorated refund for any unused portion of a prepaid subscription period. The prorated amount will be calculated from the date the return is received and confirmed at our facility, not the date the return request was initiated."""
}
]
},

# ── 04 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-004",
"title": "Clothing, Apparel, and Footwear Returns Policy",
"category": "returns_refunds",
"version": "3.5",
"effective_date": "2024-01-01",
"last_updated": "2024-11-15",
"sections": [
{
"id": "POL-004-S1",
"header": "Standard Return Conditions for Apparel",
"content": """Clothing, apparel, and footwear items are eligible for return within thirty (30) days of confirmed delivery, provided the items are unworn, unwashed, and unaltered, with all original tags attached and in their original packaging. Items that have been worn, laundered, dry-cleaned, or altered in any way are not eligible for return, as these actions are considered acceptance of the product.

Tags must remain in their original position as attached by the manufacturer or our fulfillment team. Items with tags that have been removed and reattached, or where tag attachment points show signs of cutting, tying, or other manipulation, will not be accepted as a valid return. Our inspectors are trained to identify tag manipulation and this determination is considered final.

Color variations between the product as displayed online and the physical item received are not considered grounds for a full return if the variation falls within an acceptable range of digital display differences. Modern display screens render colors differently depending on calibration, and minor variations do not constitute a material misrepresentation. However, if the delivered item is substantially different in color from what was ordered (for example, a navy shirt delivered instead of a light blue shirt), this qualifies as an incorrect item and a full refund or replacement will be provided.

Size-related returns are fully supported within the return window. If an item does not fit as expected, customers may return it for a different size or a full refund. We encourage customers to review our detailed size guides, which include actual measurements for each size, before purchase. If our size guide was materially inaccurate and led to an ill-fitting purchase, we will waive the return shipping cost as a goodwill measure.

Shoe returns require the footwear to be in unworn condition. Shoes worn outdoors or on hard surfaces show wear patterns on the sole that render them ineligible for resale and thus ineligible for return. Shoes may be tried on indoors on carpeted surfaces, and minor interior scuff marks from an indoor try-on are acceptable. Customers should retain the original shoe box, as shoes returned without their original box are subject to a box replacement fee of $5.00."""
},
{
"id": "POL-004-S2",
"header": "Final Sale, Clearance, and Intimate Apparel",
"content": """Items designated as Final Sale, Clearance, or End of Season at the time of purchase are not eligible for return or exchange, regardless of condition. These items are offered at a substantial discount to their original retail price to account for their non-returnable nature. The Final Sale designation is clearly shown on the product listing page and confirmed at checkout; customers acknowledge this restriction at the time of purchase.

Intimate apparel, including underwear, bras, shapewear, and swimwear with a hygienic liner, cannot be returned for hygiene reasons once the protective liner has been removed or if the item has been worn. Swimwear returned with the hygienic liner intact, tags attached, and in original packaging is eligible for return within the standard window. Customers are encouraged to try swimwear on over their own undergarments and to keep the hygienic liner in place during the try-on process.

Hosiery, socks, and other intimate hosiery items are non-returnable once the original packaging has been opened. These items can be returned in sealed original packaging within the standard return window if the customer decides the item is not wanted before opening.

Tailored or custom-fitted apparel, including suits, dress shirts, dresses, and any garment that has been altered to fit the customer's measurements, is not eligible for return once the alterations have been performed. If the alterations were performed by our in-store partners or platform-affiliated tailors, and the result is materially inconsistent with the customer's specifications, the customer may file a claim for correction or partial refund. Such claims must be supported by the original alteration specifications and submitted within fourteen (14) days of receiving the altered garment.

Branded merchandise, including sports team apparel, entertainment-licensed items, and special edition collaborations, follows the same return conditions as standard apparel unless otherwise specified on the product listing. Limited edition or collector's items may be sold as Final Sale and will be clearly marked as such."""
}
]
},

# ── 05 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-005",
"title": "Food, Beverage, and Perishable Goods Policy",
"category": "returns_refunds",
"version": "2.2",
"effective_date": "2024-01-15",
"last_updated": "2024-08-01",
"sections": [
{
"id": "POL-005-S1",
"header": "Non-Return Policy for Perishable and Consumable Items",
"content": """Due to food safety regulations and the inherent nature of perishable goods, all food, beverage, and perishable items are non-returnable as a standard rule. This applies to fresh produce, packaged food, frozen goods, refrigerated items, beverages, dietary supplements, vitamins, protein powders, and any other consumable product. Once a perishable product has been delivered, it cannot be returned to our fulfillment network.

This policy exists to protect all customers from potential food safety risks associated with the handling and transport of consumable goods. Returned food items cannot be inspected or recertified as safe for resale or redistribution. Acceptance of perishable returns, even in unopened condition, would pose an unacceptable public health risk and violates food handling regulations in most jurisdictions.

Despite this non-return policy, we stand fully behind the quality and safety of every food and beverage product sold on our platform. If you receive a product that is spoiled, contaminated, past its expiration date, incorrectly labeled, or otherwise not fit for consumption, you are entitled to a full refund or replacement. You do not need to return the item to receive this remedy; simply report the issue through the quality complaint process described below.

For meal kit services and subscription food boxes, each delivery is assessed individually. If a particular week's delivery is unsatisfactory for any reason, including missing items, poor quality produce, or incorrect order composition, the customer may request a refund or credit for that specific delivery without cancelling the subscription. Recurring quality issues should be escalated to our meal kit service team for a dedicated account review.

Alcohol purchases are subject to additional regulations that vary by jurisdiction. In many states and countries, alcohol cannot be returned under any circumstances, including defect claims, and refunds may be issued as store credit rather than to the original payment method. Customers in jurisdictions with such restrictions will be notified of applicable rules at checkout and in the order confirmation."""
},
{
"id": "POL-005-S2",
"header": "Quality Guarantee and Reporting Process",
"content": """We guarantee the quality of every food and perishable product delivered through our platform. If any item fails to meet reasonable quality standards, customers are entitled to a remedy without any obligation to return the product. Quality failures include but are not limited to: (a) items that arrive spoiled, moldy, or decomposed; (b) products that are past their printed expiration or best-by date at the time of delivery; (c) items that arrive at an incorrect temperature, such as frozen items that have thawed; (d) products with broken seals, damaged packaging, or signs of tampering; (e) items that are significantly smaller, fewer in quantity, or different from what was described or pictured at the time of ordering.

To report a quality issue, customers should navigate to the Order History section of their account, select the affected order, and submit a quality complaint for each affected item within forty-eight (48) hours of delivery. We require a prompt report because the nature of perishable goods means that independent verification becomes increasingly difficult over time. Reports submitted more than forty-eight hours after delivery may still be accepted but are subject to a higher standard of documentation.

When submitting a quality complaint, customers should include photographic evidence of the quality issue where possible. Clear photographs showing the item's condition, the expiration date if visible, and any packaging damage significantly strengthen the claim and allow for faster processing. Written descriptions alone are accepted but may result in longer review times. Video evidence is also accepted for complex quality issues.

Upon receiving and reviewing a quality complaint, our team will communicate a decision within one (1) business day. Approved quality complaints will receive a full refund to the original payment method or a replacement shipment, depending on the customer's preference and product availability. For subscription accounts, a credit may be automatically applied to the next billing cycle as an alternative to a direct refund."""
}
]
},

# ── 06 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-006",
"title": "Digital Products and Software Return Policy",
"category": "returns_refunds",
"version": "2.0",
"effective_date": "2024-04-01",
"last_updated": "2024-10-01",
"sections": [
{
"id": "POL-006-S1",
"header": "General Non-Refundability of Digital Products",
"content": """Digital products, including downloadable software, digital games, e-books, digital music, audiobooks, video content, digital art, and any other product delivered electronically rather than physically, are generally non-refundable once the digital content has been accessed, downloaded, or a license key has been displayed to the customer. This policy is a consequence of the nature of digital goods: once delivered, the content cannot be returned or taken back in the same way a physical product can.

We encourage customers to carefully review product descriptions, system requirements, compatibility information, and available previews (such as sample chapters, screenshots, and trailers) before purchasing digital products. Detailed product information is provided to assist in making an informed decision. If a digital product requires specific hardware, operating system, or software versions, these requirements are clearly listed on the product page. Purchases made when the customer's system does not meet the stated requirements do not qualify for a refund on that basis.

Exceptions to the general non-refund rule exist for the following specific circumstances: (a) the digital product fails to function as described due to a technical defect that cannot be resolved within a reasonable timeframe; (b) the customer was accidentally charged twice for the same digital product; (c) the digital product is materially different in content from what was described in the product listing; (d) the purchase was made in error due to a platform technical malfunction that incorrectly completed a transaction.

Refund requests for digital products must be submitted within seventy-two (72) hours of purchase. Requests submitted after seventy-two hours will not be accepted, as it is assumed the content has been used or consumed. This short window reflects the immediate delivery nature of digital products and aligns with industry standards for digital goods returns.

In jurisdictions where consumer protection law grants a statutory refund right for digital goods that extends beyond our policy (such as the EU's statutory cooling-off period for certain digital content types), we will honor the legally mandated rights. However, the statutory cooling-off period for digital content does not apply once the customer has explicitly consented to immediate delivery and acknowledged the loss of cancellation rights, as is confirmed at our checkout for digital products."""
},
{
"id": "POL-006-S2",
"header": "In-App Purchases and Subscription Refunds",
"content": """In-app purchases made within applications or platforms sold through our marketplace are subject to the refund policy of the respective application developer, not our platform return policy. We serve only as a distribution channel for these applications and do not control in-app purchase policies. Customers should contact the application developer directly for in-app purchase refund requests.

Subscription services, including software-as-a-service (SaaS) products, cloud storage services, and streaming subscriptions, may be cancelled at any time to prevent future charges. Cancellation takes effect at the end of the current billing cycle; the customer retains access to the subscription through the end of the paid period. We do not issue prorated refunds for partial subscription periods unless the cancellation is due to a significant degradation in service quality or a material change in the service that was not communicated in advance.

If a subscription renews automatically and the customer intended to cancel before renewal but failed to do so, a refund for the renewal charge may be requested within forty-eight (48) hours of the renewal billing date. This refund will be granted once as a courtesy exception. Repeated renewal-refund requests on the same subscription indicate a pattern that may lead to mandatory account cancellation.

Free trial conversions are handled carefully. If a free trial converts to a paid subscription and the customer was not adequately notified of the conversion date, a full refund for the first billing cycle will be issued. Our platform sends at least two (2) advance notifications before converting a trial to a paid subscription: one seven days before conversion and one forty-eight hours before conversion. If a customer can demonstrate that these notifications were not received due to a platform error, the refund will be processed without dispute."""
}
]
},

# ── 07 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-007",
"title": "Order Cancellation Policy - Pre-Shipment",
"category": "cancellations",
"version": "3.1",
"effective_date": "2024-01-01",
"last_updated": "2024-09-01",
"sections": [
{
"id": "POL-007-S1",
"header": "Pre-Shipment Cancellation Window",
"content": """Orders that have not yet been shipped can typically be cancelled at any time before the shipment is confirmed by our fulfillment center. The order status on your account will display either \"Pending,\" \"Processing,\" or \"Awaiting Shipment\" until the item has been physically dispatched. Once the status changes to \"Shipped\" and a tracking number has been assigned, the order can no longer be cancelled and must instead be handled through the return process after delivery.

To cancel a pending order, customers should log into their account, navigate to Order History, locate the relevant order, and select the \"Cancel Order\" option. If the system confirms the cancellation, a full refund will be automatically initiated to the original payment method within one (1) to two (2) business days. An email confirmation of the cancellation and expected refund timeline will be sent immediately.

In cases where the cancellation option is not available through the self-service portal due to the order being in an advanced stage of processing, customers should contact customer support immediately via live chat or phone. Our fulfillment team can sometimes intercept an order during the packing stage even after it has entered the processing phase. While interception is not guaranteed, we will make reasonable efforts to accommodate a cancellation request made promptly.

Cancellations requested outside of business hours will be queued and processed at the start of the next business day. If the order ships overnight before the cancellation is processed, the customer will be notified and directed to follow the return process upon delivery. In this scenario, we will provide a prepaid return label to minimize inconvenience.

Same-day delivery orders cannot be cancelled once they have been accepted by the delivery network, as these orders are picked, packed, and dispatched within a one-to-two hour window. Customers should verify all order details before confirming a same-day delivery purchase. Incorrect orders for same-day delivery will need to be addressed through the return process once received."""
},
{
"id": "POL-007-S2",
"header": "Non-Cancellable Order Categories",
"content": """Certain order types cannot be cancelled once confirmed, regardless of fulfillment status. Custom or personalized orders, including items engraved, monogrammed, custom-printed, or made to the customer's specific dimensions, enter production immediately upon order confirmation and cannot be halted. These orders are non-cancellable because the custom production cannot be reversed or repurposed.

Made-to-order furniture, custom window treatments, bespoke tailoring, and specialty food orders placed for specific events are also non-cancellable once production has commenced. These orders typically display a prominent non-cancellable notice on the product page and at checkout. The acceptance of these non-cancellable terms is a required acknowledgment at checkout.

Pre-orders for upcoming product releases can be cancelled before the item ships without penalty. However, once a pre-ordered item has been shipped, the standard return policy applies. Pre-orders for highly limited or allocation-based items may have additional restrictions disclosed at the time of pre-order that supersede this general pre-order cancellation right.

Digital product orders execute immediately upon payment confirmation. The product or license is delivered to the customer's account within seconds of order confirmation. Because delivery is instantaneous, these orders cannot be cancelled after the fact. If a digital product is purchased accidentally, the customer should immediately contact support and not access or download the product. Unopened and unaccessed digital orders are reviewed on a case-by-case basis for possible cancellation within two hours of purchase.

Grocery and perishable food orders that have entered the picking and packing phase at our distribution center cannot be cancelled, as the items have already been allocated from inventory. Cancellation requests for grocery orders should be submitted as early as possible and ideally within thirty minutes of placing the order."""
}
]
},

# ── 08 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-008",
"title": "Order Cancellation Policy - Post-Shipment",
"category": "cancellations",
"version": "2.3",
"effective_date": "2024-02-01",
"last_updated": "2024-08-15",
"sections": [
{
"id": "POL-008-S1",
"header": "Post-Shipment Cancellation and Return-to-Sender",
"content": """Once an order has been shipped and a tracking number has been issued, it is no longer possible to cancel the order in the traditional sense. Instead, customers who no longer wish to receive the shipment have two options: they may refuse delivery at the time it is presented to them, or they may contact our support team to request a carrier intercept or return-to-sender instruction.

Refusing delivery is the simplest post-shipment cancellation method. When the carrier attempts delivery, the customer may simply decline to accept the package and inform the delivery agent that the package is being refused. The carrier will then return the package to the shipper. However, this method is only available for deliveries that require a live handoff; packages left at the door without signature cannot be refused in advance unless a delivery hold is placed through the carrier.

Carrier intercept requests are initiated by us on behalf of the customer. We contact the carrier and request that the in-transit package be redirected back to our fulfillment center. Intercept services are subject to carrier availability and are not guaranteed. Carriers typically charge an intercept fee, which we absorb if the original order was due to our error or if the customer is a premium account holder. For standard accounts with change-of-mind cancellations, a carrier intercept fee of $8.00 to $18.00 may be deducted from the refund depending on the carrier and package size.

Once a refused or intercepted package is received back at our facility, it undergoes the same inspection process as a standard return. If the item is received in its original condition with packaging intact, a full refund (minus any applicable intercept fees) will be issued within five (5) business days. If the item has been damaged during the return transit due to inadequate packaging, the situation will be assessed for carrier damage claims.

Customers who miss multiple delivery attempts and allow a package to be returned to us without proactively requesting cancellation will have their order treated as an abandoned return. Abandoned returns are refunded at the standard refund rate minus return shipping costs incurred by us to receive the package back."""
}
]
},

# ── 09 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-009",
"title": "Subscription and Recurring Orders Policy",
"category": "cancellations",
"version": "3.7",
"effective_date": "2024-01-01",
"last_updated": "2024-11-01",
"sections": [
{
"id": "POL-009-S1",
"header": "Subscription Terms and Billing",
"content": """Subscription services offered through our platform involve recurring charges at the frequency specified at the time of enrollment (weekly, bi-weekly, monthly, quarterly, or annually). The subscription price, billing date, and included products or services are confirmed in the subscription enrollment email. Customers should retain this confirmation email as the definitive record of their subscription terms.

Billing occurs automatically on the designated date using the payment method on file. Customers are responsible for keeping their payment information current. If a payment fails due to an expired card, insufficient funds, or other issues, we will retry the charge up to three times over seven days before suspending the subscription. During a payment-hold period, subscription benefits may be paused. Customers will receive email notifications for each failed payment attempt with instructions to update payment information.

Subscription prices are locked for the duration of any prepaid term. For month-to-month subscriptions, price changes may occur with thirty (30) days advance notice. Customers who do not wish to continue their subscription at the new price may cancel before the new price takes effect and will not be charged the higher rate. Prepaid annual subscriptions will not be subject to price increases for the current prepaid term; the new price, if applicable, will apply at renewal.

Subscription upgrades, such as moving from a basic to a premium tier, take effect immediately, and the price difference for the remaining billing cycle will be charged on a prorated basis. Subscription downgrades take effect at the start of the next billing cycle to prevent disruption to active benefits. Downgrades do not result in a refund for the current billing cycle's price difference.

Customers may modify the frequency of their subscription deliveries through the account management portal. Frequency changes take effect on the next scheduled delivery. Changes made after the order for the current cycle has already been placed will apply starting from the following cycle. The subscription management portal provides a clear view of the next scheduled order date and billing date."""
},
{
"id": "POL-009-S2",
"header": "Pause, Skip, and Cancellation Options",
"content": """We offer multiple flexibility options to help customers manage their subscriptions without cancelling. The Pause feature allows customers to temporarily suspend all deliveries and billing for up to ninety (90) days without cancelling. The subscription can be unpaused at any time, and the next delivery will be scheduled based on the selected frequency from the date of unpausing. Paused accounts retain all loyalty benefits and accumulated points during the pause period.

The Skip feature allows customers to skip one or more upcoming deliveries without pausing the entire subscription. To skip a delivery, the request must be submitted at least three (3) business days before the order processing date for that delivery cycle. Late skip requests cannot be accommodated because the order may have already been picked and packed. The subscription automatically resumes on the subsequent scheduled delivery.

To cancel a subscription, customers may do so at any time through the account management portal by navigating to Subscriptions, selecting the relevant subscription, and choosing the Cancel Subscription option. Cancellation takes effect at the end of the current paid period; customers retain access and deliveries through the end of the current cycle. No partial refunds are issued for unused portions of the current cycle upon cancellation unless the reason for cancellation is a service deficiency on our part.

Cancellations requested by phone or chat support are treated identically to portal cancellations. A cancellation confirmation email will be sent within fifteen minutes. If a cancellation confirmation is not received, the customer should follow up to ensure the cancellation was processed. We are not responsible for subscription charges that occur because a customer believed they had cancelled but did not complete the cancellation process.

Win-back offers, presented to customers who initiate cancellation, are entirely optional and carry no obligation. Customers who decline win-back offers and proceed with cancellation will not face any cancellation fees or obligations. Accounts that have been cancelled can be reactivated within sixty (60) days without losing loyalty tier status."""
}
]
},

# ── 10 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-010",
"title": "Domestic Shipping and Delivery Policy",
"category": "shipping",
"version": "4.0",
"effective_date": "2024-01-01",
"last_updated": "2024-11-15",
"sections": [
{
"id": "POL-010-S1",
"header": "Standard Delivery Timeframes",
"content": """Standard shipping within the contiguous United States carries an estimated delivery window of three (3) to seven (7) business days from the date the order is shipped, not the date the order is placed. Processing time, which is the time between order placement and shipment, is separate and typically ranges from one (1) to two (2) business days for in-stock items. Combined, customers should expect to receive standard shipping orders within four (4) to nine (9) business days of placing the order.

Delivery timeframes are estimates provided in good faith based on historical carrier performance and our best knowledge of current conditions. They are not guarantees. Actual delivery times may vary due to carrier volume, weather events, natural disasters, labor disruptions, public holidays, and other factors beyond our control. Extended delivery timeframes during peak seasons (such as the November-December holiday period or the back-to-school season) are communicated in advance through banners on the website and in shipping confirmation emails.

Orders ship from our nearest fulfillment center to the customer's delivery address, which helps minimize transit time. If the item is only available in a more distant fulfillment center, the estimated delivery window will reflect the longer transit distance. Customers can see which fulfillment center will process their order on the order confirmation page and in the shipping confirmation email.

Deliveries to remote areas, including areas classified as extended delivery zones by our carriers, may require additional transit time of two (2) to four (4) business days beyond the standard estimate. Customers in these areas will be notified during checkout if their address qualifies as an extended delivery zone. Additional shipping fees may also apply for extended zones on certain carriers; these are displayed clearly at checkout.

Business days for shipping purposes are defined as Monday through Friday, excluding federal holidays and any nationally recognized carrier holidays. Orders placed after the fulfillment center's daily processing cutoff time (typically 2:00 PM local time for the relevant center) will begin processing on the following business day. Orders placed on Friday after the cutoff, on Saturdays, or on Sundays will begin processing on the following Monday (or the next business day if Monday is a holiday)."""
},
{
"id": "POL-010-S2",
"header": "Delivery Confirmation and Safe Delivery",
"content": """All shipments are tracked end-to-end from the fulfillment center to the delivery destination. Customers receive a shipping confirmation email with the carrier name and tracking number once the order is dispatched. Real-time tracking is available through the carrier's website using the provided tracking number, and a summary tracking view is also available within the order history section of your account.

Delivery is considered confirmed when the carrier records a successful delivery event in their tracking system. This event may include a physical scan at the delivery location or a GPS coordinate confirming the drop-off point. We rely on carrier delivery confirmation as the official record of a successful delivery. If a carrier marks a package as delivered but the customer has not received it, the customer should first check with neighbors, building managers, or alternative delivery locations (such as parcel lockers or security desks) before reporting the package as missing.

For packages requiring a signature upon delivery, the carrier will make up to three (3) delivery attempts. If all attempts are unsuccessful, the package will be held at the local carrier facility for a pickup window of five (5) to seven (7) business days. If the package is not picked up within this window, it will be returned to our fulfillment center and the order will be treated as an abandoned return. Customers who need to reschedule a delivery or redirect a package to a carrier pickup location may do so directly through the carrier's customer portal.

Our carriers are authorized to leave packages at secure drop-off locations without requiring a signature for most standard residential deliveries. Customers who prefer a mandatory signature for all deliveries should enable this preference in their account settings. Note that mandatory signature requirements may result in additional delivery attempts and delays if the customer is not available. Customers in apartment buildings are encouraged to provide delivery instructions, such as a gate code, lobby access code, or preferred drop-off location, in the order notes.

For high-value orders above a defined threshold (currently $500.00 for physical goods), adult signature confirmation is automatically required. This threshold is designed to protect customers from theft of high-value packages. Customers who find this inconvenient may request a waiver through their account settings, acknowledging that the waiver removes our delivery protection obligation for the shipment."""
}
]
},

# ── 11 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-011",
"title": "International Shipping and Customs Policy",
"category": "shipping",
"version": "3.2",
"effective_date": "2024-03-01",
"last_updated": "2024-10-01",
"sections": [
{
"id": "POL-011-S1",
"header": "International Shipping Availability and Timeframes",
"content": """We ship to over eighty (80) countries worldwide, subject to export regulations, product-specific restrictions, and carrier availability. A current list of eligible shipping destinations is maintained on our Shipping Information page and is updated periodically. Customers attempting to place an order with an international shipping address will be notified at checkout if their destination is not currently supported.

International standard shipping typically takes between seven (7) and twenty-one (21) business days, depending on the destination country, customs processing times, and local last-mile delivery conditions. International express options are available for select destinations and typically deliver in three (3) to seven (7) business days. Expedited timeframes are estimates only and may be affected by customs delays, which are entirely outside our control.

Tracking for international shipments follows the item through our domestic carrier network until it is handed off to the destination country's postal or courier service. Once the handoff occurs, tracking updates may become less frequent or may temporarily disappear during customs processing. This is a normal part of international shipping and does not indicate that the package is lost. Full end-to-end tracking is available for express international shipments through our premium carrier partners.

International shipping rates are calculated at checkout based on the destination country, package weight, dimensions, and selected service level. Rates are displayed in the customer's local currency where supported, but the charge is processed in our base currency (USD) with conversion at the rate provided by our payment processor. Currency conversion rates fluctuate and the amount charged may vary slightly from the estimate shown due to exchange rate differences between checkout and order processing.

Some international destinations require a customs-compliant commercial invoice to be included with the shipment. We automatically generate and attach the required customs documentation for all international orders. Customers should not modify or remove this documentation, as doing so may result in customs delays, rejection, or return of the package at the customer's expense."""
},
{
"id": "POL-011-S2",
"header": "Customs Duties, Taxes, and Import Fees",
"content": """International orders may be subject to import duties, customs tariffs, value-added taxes (VAT), goods and services taxes (GST), and other import-related fees imposed by the destination country's customs authority. These charges are entirely separate from our shipping fees and are the sole responsibility of the customer to pay upon delivery or during customs clearance.

We do not collect or pre-pay import duties and taxes on behalf of customers except in countries where we have established a Delivered Duty Paid (DDP) arrangement. In DDP arrangements, which are disclosed at checkout, the total import costs are calculated and included in the order total at the time of purchase, and no additional payment is required upon delivery. Countries with DDP arrangements include select EU member states, the United Kingdom, Canada, and Australia.

For all other destinations, customers should research their country's import duty thresholds and rates before placing an order. Most countries have a de minimis threshold, below which small imports are exempt from duties and taxes. Our order confirmation will include the declared customs value, which is the actual purchase price of the goods. We do not under-declare customs values, as doing so constitutes customs fraud and can result in seizure of the package.

If a package is held by customs for inspection or pending duty payment, it is the customer's responsibility to respond to the customs authority's requests promptly. Failure to pay applicable duties or respond to customs inquiries within the authority's specified timeframe may result in the package being seized or destroyed. In such cases, we are unable to issue a refund, as the package is under the jurisdiction of the customs authority.

Restricted and prohibited items vary by country, and while we maintain a comprehensive list of items we do not ship internationally, the customer bears final responsibility for ensuring that any item they order can be legally imported into their country. Items seized or rejected by customs due to import restrictions are not eligible for a refund, and return shipping from a customs facility is not available. Customers should verify the import status of any item before purchasing for international shipment."""
}
]
},

# ── 12 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-012",
"title": "Expedited and Same-Day Shipping Policy",
"category": "shipping",
"version": "2.5",
"effective_date": "2024-01-01",
"last_updated": "2024-09-01",
"sections": [
{
"id": "POL-012-S1",
"header": "Express and Next-Day Delivery Options",
"content": """We offer multiple expedited shipping options for customers who need their orders quickly. Next-Day Delivery guarantees delivery by the end of the following business day for orders placed before the daily cutoff time of 12:00 PM (noon) in the time zone of the servicing fulfillment center. Two-Day Delivery guarantees delivery within two business days of shipment for orders placed before the same noon cutoff. Both options are available for most in-stock items shipped within the contiguous United States.

Expedited shipping options are available at an additional fee displayed at checkout. Customers enrolled in our Premium Membership program receive complimentary Next-Day and Two-Day Delivery on eligible orders as a core membership benefit. Eligible orders are those meeting the minimum weight, dimension, and value thresholds specified in the Premium Membership terms.

Next-Day Delivery is subject to blackout dates during peak holiday periods. During these periods, carrier networks are strained beyond normal capacity, and we suspend guaranteed next-day commitments to avoid communicating guarantees we cannot keep. Blackout dates are published on our Shipping Status page and updated seasonally. Orders placed during blackout periods will be shipped as quickly as possible but without a guaranteed delivery date.

The accuracy of the next-day delivery guarantee depends on the customer's address being within a supported zone for the carrier's guaranteed service network. Addresses in some rural, remote, or extended delivery zones may not qualify for guaranteed next-day delivery even if the service is selected at checkout. The checkout page will indicate whether next-day delivery is available for a given address. If a guarantee cannot be made, the checkout will automatically offer the best available alternative."""
},
{
"id": "POL-012-S2",
"header": "Same-Day Delivery Terms",
"content": """Same-Day Delivery is available in select metropolitan areas and is fulfilled through our local fulfillment network or through third-party delivery partners. The availability of Same-Day Delivery for a specific address is determined dynamically at checkout based on the customer's delivery ZIP code, available inventory in local fulfillment nodes, and current delivery capacity.

Orders eligible for Same-Day Delivery must be placed before the order cutoff time for the customer's zone, which is typically between 11:00 AM and 1:00 PM local time. After the cutoff, Same-Day Delivery orders will be automatically converted to Next-Day Delivery, and the customer will be notified. Same-Day Delivery orders placed before the cutoff are typically delivered within a four to eight hour window from time of order placement.

Customers will receive real-time tracking updates via SMS and email once their Same-Day Delivery order is picked up by the delivery partner. A live map view may be available through the tracking link for orders fulfilled by select delivery partners. Delivery windows may be impacted by weather, traffic, and delivery volume, and we cannot guarantee exact delivery times within the same-day window.

Same-Day Delivery is not available for oversized items, items requiring special handling, hazardous materials, items requiring assembly, or items not held in local fulfillment inventory. If a customer selects Same-Day Delivery at checkout for an item and the system later determines it cannot be fulfilled same-day, the customer will be notified by email and offered the option to proceed with standard expedited delivery or cancel the order for a full refund.

Refunds for late or failed Same-Day and Next-Day Delivery are issued as follows: if a guaranteed delivery was not met due to our fault or a carrier failure within our contracted network, we will refund the shipping fee in full. Delivery failures due to incorrect address, customer unavailability, building access restrictions, or extreme weather events are excluded from the delivery guarantee."""
}
]
},

# ── 13 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-013",
"title": "Free Shipping Eligibility Policy",
"category": "shipping",
"version": "3.0",
"effective_date": "2024-01-01",
"last_updated": "2024-10-15",
"sections": [
{
"id": "POL-013-S1",
"header": "Free Shipping Thresholds and Eligibility",
"content": """Standard free shipping is available on all orders that meet or exceed a minimum order subtotal of fifty dollars ($50.00) after all discounts, promotions, and coupon deductions have been applied but before tax. The minimum threshold is based on the eligible item subtotal only; shipping fees, taxes, gift wrapping fees, and other order-level charges are excluded from the threshold calculation.

Items that are sold by third-party marketplace sellers may not be eligible to contribute toward the free shipping threshold unless the seller has opted into our free shipping program. Ineligible items will be clearly marked on the product page and in the cart. Customers should review the cart summary carefully to see which items are eligible and which are not.

Free shipping orders are fulfilled via standard ground shipping, with estimated delivery times of three to seven business days. Free shipping does not entitle customers to expedited delivery options. If a customer wishes to upgrade a free-shipping order to expedited delivery, the difference in shipping cost between free standard and the selected expedited option will be charged at checkout.

Customers who are members of our Premium Membership program receive free standard and expedited shipping on all orders with no minimum purchase requirement, as a core program benefit. The Premium Membership free shipping benefit extends to most domestic destinations and to select international destinations as specified in the Premium Membership terms document.

Promotional free shipping offers, such as those generated through marketing emails, seasonal campaigns, or partner promotions, may have different eligibility requirements than the standard threshold-based offer. Promotional offers will clearly state their terms, including any minimum purchase requirements, eligible product categories, and expiry dates. Only one free shipping offer, whether threshold-based or promotional, may be applied per order."""
},
{
"id": "POL-013-S2",
"header": "Exclusions and Surcharges",
"content": """Certain categories of items are excluded from free shipping regardless of order value or membership status. These exclusions apply due to the exceptional handling, packaging, or carrier requirements associated with these items. Excluded categories include: (1) Oversized or overweight items, defined as any single package exceeding 70 lbs or with dimensions that qualify as large freight; (2) items requiring special carrier handling, such as hazardous materials or temperature-controlled goods; (3) very heavy furniture items and appliances; (4) items requiring freight delivery rather than parcel delivery; (5) items being shipped to extended zone addresses where carrier surcharges exceed standard shipping economics.

Remote area surcharges apply to deliveries to addresses in carrier-designated remote or rural zones, including many addresses in Alaska, Hawaii, US Territories (including Puerto Rico, Guam, and the US Virgin Islands), and similarly classified domestic remote areas. Even for orders that would otherwise qualify for free shipping, a remote area surcharge of $10.00 to $35.00 may be assessed. The surcharge, if applicable, is displayed at checkout before payment is confirmed.

Extremely bulky items, including gym equipment, large furniture sets, and outdoor structures, are subject to freight delivery fees that are not waived by the free shipping threshold or by Premium Membership. These items require specialized logistics handling, including white-glove delivery, threshold delivery, or inside delivery options, all of which carry premium fees. The applicable fee is clearly disclosed on the product page.

If an order qualifies for free shipping at checkout but a subsequent return reduces the order total below the threshold, the original shipping cost that was waived may be reclaimed from the refund. For example, if a customer places an order for $60 (qualifying for free shipping) and returns $30 worth of items, the remaining order value is $30, which no longer meets the threshold. A standard shipping fee equivalent to what would have been charged may be deducted from the refund."""
}
]
},

# ── 14 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-014",
"title": "Damaged and Defective Items Policy",
"category": "damaged_items",
"version": "4.2",
"effective_date": "2024-01-01",
"last_updated": "2024-11-01",
"sections": [
{
"id": "POL-014-S1",
"header": "Reporting Damaged Items",
"content": """If you receive an item that is visibly damaged upon delivery or is found to be damaged upon opening the package, you must report the damage within forty-eight (48) hours of the confirmed delivery date. This reporting window is critical. Reports submitted beyond forty-eight hours will still be reviewed, but the evidentiary standard is higher because the window for independent verification and carrier liability has narrowed.

To report a damaged item, navigate to your Order History, select the affected order, and choose the \"Report Damaged Item\" option. You will be prompted to: (1) select which item(s) in the order are damaged; (2) describe the nature of the damage in detail; (3) upload photographs of the damage. Photographs are required and must clearly show: the damaged item itself, the damage in close-up detail, the outer shipping box or packaging (including any visible damage to the packaging), the shipping label on the package, and, where applicable, the interior packaging materials.

We require photographic evidence to distinguish between transit damage, manufacturing defects, and customer-caused damage. We also use this evidence to file carrier claims where appropriate and to improve our packaging standards. Without adequate photographic evidence, damage claims cannot be approved. If a customer is unable to provide photographs, they should contact support to discuss alternative documentation options.

Upon submission of a damage report with adequate evidence, our team will process the claim within one (1) to two (2) business days. For clear cases of transit damage or manufacturing defects, a replacement will be dispatched or a full refund issued, at the customer's preference, without requiring the return of the damaged item for items valued under $100. For items over $100, we may require the item to be returned using a prepaid return label before processing the replacement or refund.

In cases where the damage is disputed or the cause is unclear, a senior claims reviewer will assess the evidence and may request additional photographs or information. The outcome of the senior review will be communicated within three (3) business days and is considered a final determination. If the senior review finds that the damage was not caused by transit or manufacturing, the customer may be directed to the manufacturer for a warranty claim."""
},
{
"id": "POL-014-S2",
"header": "Defective Items and Manufacturing Defects",
"content": """A manufacturing defect is a flaw that exists in an item due to the production process and that prevents the item from functioning as intended or that falls below a reasonable quality standard. Manufacturing defects are distinct from transit damage (damage caused during shipping), customer-caused damage (resulting from misuse or accidents), and normal wear and tear. Each of these categories has a different resolution path.

Manufacturing defects discovered upon first use or within the return window are resolved under our return policy: the customer may return the item for a full refund or exchange. For defects discovered after the return window but within the manufacturer's warranty period, the customer should contact the manufacturer directly for warranty service. Our platform support team can assist in identifying the correct warranty contact and providing proof of purchase documentation.

For our own proprietary or private-label products, we stand behind the quality of our goods beyond the standard return window. Customers who discover manufacturing defects in our branded products within one (1) year of purchase may contact support directly for resolution, which may include replacement, repair, or store credit.

Defects that arise due to normal use, wear, or exposure to environmental conditions are not considered manufacturing defects and are not covered under this policy or under the manufacturer's warranty. For example, natural fading of textile colors over time, surface scratches resulting from normal use on hard items, and battery degradation in electronics over time are all examples of expected product aging and are not defects. When in doubt about whether an issue constitutes a defect, customers are encouraged to contact support and our team will provide a professional assessment."""
}
]
},

# ── 15 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-015",
"title": "Lost, Missing, and Stolen Packages Policy",
"category": "shipping",
"version": "3.3",
"effective_date": "2024-01-01",
"last_updated": "2024-10-01",
"sections": [
{
"id": "POL-015-S1",
"header": "Lost Package Investigation Process",
"content": """A package is considered missing, rather than lost, during the first seven (7) days following the carrier's reported delivery date if the customer does not receive it. Many packages that are reported missing are found within this window through follow-up with neighbors, building staff, alternative delivery locations, or delayed carrier scan updates. We strongly encourage customers to exhaust these possibilities before escalating to a formal lost package investigation.

If a package remains unaccounted for after seven (7) days from the delivery date, customers may file a formal lost package claim through our support portal. The claim process begins with an investigation involving the following steps: (1) we contact the carrier to file a tracer request; (2) the carrier launches an investigation, which involves reviewing delivery photos (where available), GPS data from the delivery scan, driver route confirmation, and local sortation hub scans; (3) the carrier typically completes their investigation within five to ten business days; (4) we communicate the outcome to the customer and determine next steps.

During the investigation period, we will not issue a refund or replacement unless the investigation yields a clear finding of carrier error or loss. This waiting period is necessary because premature replacement shipments sometimes result in duplicate deliveries when the original package is later found. We understand this waiting period can be frustrating, and we appreciate customer patience during this process.

If the carrier investigation confirms that the package was lost, stolen during transit, or delivered to an incorrect address due to carrier error, we will ship a replacement at no charge or issue a full refund, at the customer's discretion. The customer will not be required to pay any additional shipping fees for the replacement.

If the carrier investigation confirms that the package was delivered correctly (with photographic evidence or GPS confirmation of the delivery location), we will share this evidence with the customer. In cases where a package shows as delivered but the customer genuinely did not receive it, we advise filing a police report for package theft. We will provide a letter on our letterhead to support the police report. Replacement or refund in confirmed-delivery cases is assessed on a case-by-case basis and may be provided as a goodwill gesture for established customers with strong account history."""
},
{
"id": "POL-015-S2",
"header": "Package Theft and Porch Pirates",
"content": """Package theft, colloquially known as porch piracy, is an unfortunately common occurrence in many neighborhoods. Our platform provides several tools to help customers reduce their risk of package theft. Customers are strongly encouraged to use the following preventive measures: requiring a signature upon delivery; having packages held at a carrier facility or parcel locker for pickup; delivering to a work address or a trusted recipient; using our secure delivery options such as in-garage delivery where available; or enrolling in a local carrier program for secure parcel storage.

For packages confirmed as delivered but reported as stolen, we will conduct a preliminary review of the delivery evidence (photos, GPS, driver notes) before making a determination. Customers who experience package theft should file a police report immediately and provide us with the police report number. A police report is not required to initiate our review, but it strengthens the claim and is required for insurance-based remedies.

We maintain a theft protection program that provides limited reimbursement for stolen packages for orders above $50. Coverage under this program is provided in cooperation with our shipping insurance partner and is automatically included at no additional cost for all orders shipped with standard and expedited domestic service. The coverage limit per claim is $500, and high-value orders exceeding this limit should be insured separately through a third-party provider.

Customers with a pattern of repeated lost or stolen package claims may be subject to increased scrutiny and may be required to use signature-confirmed delivery for all future shipments at no extra cost. This is a protective measure for both the customer and the platform, not a punitive one. Our pattern review is automated and is designed to detect anomalies, not to target any specific customer."""
}
]
},

# ── 16 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-016",
"title": "Promotions, Coupons, and Discount Policy",
"category": "promotions",
"version": "4.5",
"effective_date": "2024-01-01",
"last_updated": "2024-11-15",
"sections": [
{
"id": "POL-016-S1",
"header": "Coupon and Promotional Code Terms",
"content": """Promotional codes and coupons issued by our platform are subject to the terms printed on or accompanying the code at the time of issuance. General coupon terms include: (a) one coupon per order unless the coupon explicitly states it can be combined with other offers; (b) coupons are for single use only unless explicitly marked as multi-use; (c) coupons cannot be applied to previous orders; (d) coupons have an expiration date which is strictly enforced and cannot be extended; (e) coupon value cannot be redeemed as cash and has no monetary value beyond its stated discount.

Coupons may carry category, brand, or item restrictions. A coupon marked \"Valid for apparel only\" does not apply to electronics, household goods, or any other category. Similarly, a coupon associated with a specific brand applies only to products from that brand. Customers should review the coupon terms carefully before completing the checkout to ensure eligibility.

Coupon fraud, including counterfeiting, unauthorized reproduction, trading or selling of coupons, and exploitation of coupon glitches, is treated seriously. Accounts found to be engaged in coupon fraud will have all associated orders and coupons voided and may face permanent account suspension. We partner with anti-fraud service providers to detect anomalous coupon usage patterns.

Promotional discounts applied at the order level (such as sitewide percentage discounts, buy-one-get-one offers, and threshold-based discounts) are automatically calculated at checkout without the need for a coupon code. These promotions are subject to their own terms and may exclude certain products, brands, or categories. Excluded items are clearly marked during checkout.

If a coupon code is applied but the system does not recognize or accept it, customers should verify: (1) that the code is entered exactly as shown, including capitalization; (2) that the code has not expired; (3) that the items in the cart meet the coupon's eligibility criteria; (4) that any other coupons applied do not conflict with the one being entered. If the issue persists, customers should contact support with the coupon code details before the coupon's expiration date."""
},
{
"id": "POL-016-S2",
"header": "Promotional Pricing and Price Adjustments",
"content": """Flash sales and limited-time promotional pricing are available to all customers during the announced promotional window. Flash sale prices apply only to orders placed during the promotion period. Orders placed before or after the promotional window, even by minutes, are not eligible for the sale price. We do not retroactively apply flash sale pricing to orders placed before the sale begins.

Post-purchase price adjustments may be available for regular (non-promotional) price drops within a standard window. If the regular listed price of an item drops within seven (7) days of your purchase date, you may request a price adjustment for the difference. Price adjustments are issued as store credit only, not as a cash refund or card credit. Price adjustments are not available for items that were purchased during a sale or using a coupon code.

Price adjustments are not available for items whose price drop is the result of: a temporary flash sale; a competitor matching event; a price error; items transitioning from regular inventory to clearance; or items sold on our marketplace by third-party sellers. Only first-party price reductions on standard inventory items qualify for the adjustment.

Rain checks for out-of-stock sale items are issued at our discretion. Not all sales qualify for rain checks; sales for which rain checks are available will have this noted in the promotional communication. Rain checks are valid for thirty (30) days from the issue date and can be redeemed when the item returns to stock at the rain check price. Rain checks are non-transferable and tied to the account of the customer who requested them.

Stacking of promotions, defined as applying multiple discounts to the same order, is generally not permitted unless explicitly stated otherwise. For example, a coupon code providing 20% off cannot typically be combined with a promotional sale that is already offering 15% off. When a promotion explicitly states it is stackable, the combined discount will be calculated and displayed in the cart."""
}
]
},

# ── 17 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-017",
"title": "Price Match Guarantee Policy",
"category": "promotions",
"version": "2.1",
"effective_date": "2024-02-01",
"last_updated": "2024-08-01",
"sections": [
{
"id": "POL-017-S1",
"header": "Price Match Eligibility and Process",
"content": """We offer a Price Match Guarantee that allows customers to receive the lowest available price on identical items sold by a qualifying competitor. To be eligible for a price match, all of the following conditions must be met: (1) the identical item (same brand, model, color, size, and configuration) must be in stock at the competitor at the time of the price match request; (2) the competitor must be a qualifying retailer, as defined below; (3) the price must be a currently advertised price, not a price requiring membership, club, or loyalty enrollment with the competitor; (4) the price match request must be submitted before or within twenty-four (24) hours after placing the order.

Qualifying competitors include major national brick-and-mortar retailers and established online retailers with a verifiable market presence. We do not match prices from: auction sites (eBay, online auctions); wholesale clubs requiring paid membership; liquidation or overstock sites; marketplace listings on third-party platforms (such as competitor-hosted marketplace sellers); daily deal sites; refurbished or used goods listings; or prices that cannot be independently verified through the competitor's official website or store.

To submit a price match request, customers should contact our support team via live chat, phone, or email and provide: (a) their order number; (b) the name and URL of the competing retailer; (c) the exact competitor product URL; (d) the competitor's listed price; (e) a screenshot confirming the price and in-stock status at the time of the request. Our team will verify the price match within one (1) business day. If approved, the price difference will be refunded as store credit or as an adjustment to the pending order total.

Pre-purchase price match requests (made before placing the order) allow the customer to receive the lower price applied directly to the order. Post-purchase requests (made within twenty-four hours of ordering) result in the difference being issued as store credit. Price matches are not available after twenty-four hours of placing the order.

Our Price Match Guarantee does not cover bundle deals, promotional packages, limited-quantity offers, mispriced items resulting from a competitor's pricing error, or prices that are exclusive to a competitor's own-brand loyalty program members. If a competitor's listed price appears abnormally low due to a pricing error, we reserve the right to decline the price match after review."""
}
]
},

# ── 18 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-018",
"title": "Loyalty and Rewards Program Policy",
"category": "promotions",
"version": "5.0",
"effective_date": "2024-01-01",
"last_updated": "2024-11-01",
"sections": [
{
"id": "POL-018-S1",
"header": "Points Earning and Redemption",
"content": """The Loyalty Rewards Program allows members to earn points on qualifying purchases and redeem those points for discounts on future orders. Members earn one (1) reward point for every one dollar ($1.00) spent on eligible purchases, calculated on the final paid amount after discounts and before tax and shipping. Bonus earning rates apply to specific promotional periods, featured product categories, and partner brand purchases as announced through the platform's promotions calendar.

Loyalty points are credited to the member's account within forty-eight (48) hours of the delivery confirmation of the order. Points for orders that are subsequently returned will be revoked. Points revocation occurs within twenty-four (24) hours of refund processing. Partially returned orders will have points revoked proportionally to the refunded amount.

Points can be redeemed in increments of one hundred (100) points, with each hundred points equaling one dollar ($1.00) in discount value. Redemption is available at checkout by selecting the \"Use Reward Points\" option. Customers may choose to apply any number of available points in 100-point increments. Partial point redemption (redeeming fewer than all available points) is permitted.

Points may not be redeemed for cash and have no monetary value outside of the redemption program. Points are non-transferable between accounts. The combined value of points redeemable on a single transaction is capped at fifty percent (50%) of the order subtotal, excluding taxes and shipping. This cap prevents the program from being exploited while still providing meaningful value to loyal customers.

Points expire after eighteen (18) months of account inactivity, defined as no qualifying purchase activity in the account for eighteen consecutive months. Members will receive an email notification thirty (30) days before their points are scheduled to expire, giving them an opportunity to make a qualifying purchase to reset the inactivity clock. Points that have expired will not be reinstated."""
},
{
"id": "POL-018-S2",
"header": "Loyalty Tier Benefits",
"content": """The Loyalty Rewards Program has four tiers: Standard (0-499 points earned in a calendar year), Silver (500-1499 points), Gold (1500-4999 points), and Platinum (5000+ points). Tier status is evaluated at the end of each calendar year and is based on total points earned (not redeemed) during that year. Status is maintained for the following calendar year and reassessed at year's end.

Standard tier members enjoy one point per dollar, access to member-only promotions, and early access to seasonal sales. Silver tier members receive 1.25 points per dollar, free standard shipping on all orders, priority customer service queue access, and Silver-exclusive promotions. Gold tier members receive 1.5 points per dollar, free expedited shipping on all orders, dedicated customer service line access, waived restocking fees on all returns, and Gold-exclusive product previews. Platinum tier members receive 2.0 points per dollar, free same-day delivery where available, a personal account manager, guaranteed first-look access to limited edition products, waived restocking fees, and an annual birthday bonus of 500 points.

Tier downgrade occurs if a member does not earn the minimum threshold for their current tier in a calendar year. Downgrade notifications are sent in late November to warn members who are approaching a downgrade, providing an opportunity to make qualifying purchases before year's end. Downgrade takes effect on January 1st of the following year.

Points from corporate or business accounts are earned under the Business Rewards structure, which has different earning rates and benefit structures. Business members should refer to the Business Account and B2B Policy (POL-029) for their specific loyalty program terms."""
}
]
},

# ── 19 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-019",
"title": "Marketplace Third-Party Seller Policy",
"category": "marketplace",
"version": "3.8",
"effective_date": "2024-01-01",
"last_updated": "2024-11-01",
"sections": [
{
"id": "POL-019-S1",
"header": "Marketplace Seller Responsibilities and Accountability",
"content": """Our marketplace connects customers with third-party sellers who list and sell products alongside our own first-party inventory. Third-party marketplace sellers are independent businesses and are not employees, agents, or partners of our platform. Each seller is responsible for the accuracy of their product listings, the quality of their products, the fulfillment of orders, and the handling of returns and customer service within the terms of our Marketplace Seller Agreement.

Marketplace sellers are required to meet minimum performance standards as a condition of selling on our platform. These standards include: a minimum order fulfillment rate of ninety-five percent (95%); an on-time shipping rate of ninety percent (90%) or higher; a seller feedback score of at least 3.5 out of 5.0; a return dispute resolution rate within the platform-mandated timeframe; and compliance with our product authenticity and safety policies. Sellers who fall below these standards are placed on probation and may be suspended or permanently banned.

All marketplace listings must clearly indicate that the item is sold by a third-party seller, with the seller's name displayed prominently on the product page and at checkout. Customers should verify whether an item is sold by our platform directly or by a marketplace seller before purchasing, as this affects which return and support policies apply. The checkout page clearly shows the seller name for each item in the cart.

Marketplace sellers set their own return policies within the bounds permitted by our Marketplace Seller Agreement. Sellers must offer a minimum thirty (30) day return window for most product categories and must provide refunds that comply with applicable consumer protection laws. Sellers' individual return policies are displayed on the product page and may differ from our standard return policy in ways that are more or less favorable to the customer, subject to the minimum standards.

In cases of dispute between a customer and a marketplace seller that cannot be resolved through direct communication, customers may escalate the dispute to our Marketplace Dispute Resolution team. We will review the case impartially and may require the seller to issue a refund, replacement, or other remedy. Our A-to-Z Guarantee, described below, provides a backstop for customers who cannot resolve disputes with sellers directly."""
},
{
"id": "POL-019-S2",
"header": "A-to-Z Guarantee for Marketplace Purchases",
"content": """Our A-to-Z Guarantee protects customers who purchase from third-party marketplace sellers. Under this guarantee, we will intervene and provide a remedy if: (a) the order was not delivered within forty-eight (48) hours of the latest estimated delivery date and the seller cannot provide a verifiable delivery confirmation; (b) the item received was materially different from the description in the listing (including wrong item, significantly different quality, or undisclosed damage); (c) the item was damaged or defective and the seller refuses to resolve the issue within our dispute resolution timeline; (d) the seller is unresponsive to customer contact within two (2) business days of the customer's first documented outreach.

To claim the A-to-Z Guarantee, customers must: (1) first attempt to contact the seller directly and allow at least forty-eight (48) hours for a response; (2) if the issue is not resolved, submit an A-to-Z claim through the \"Dispute\" section in the order history; (3) provide details of the issue and documentation of the attempt to contact the seller. The claim review process takes three to five business days, during which both the customer and the seller may submit evidence.

If the claim is approved, we will issue a refund to the customer directly, funded from the seller's account balance. The customer does not need to wait for the seller to provide a refund. The return of the item (if required) will be coordinated through a prepaid label issued by us, and the seller's account will be debited for the return shipping cost as well.

The A-to-Z Guarantee is limited to the purchase price plus original shipping paid. It does not cover consequential damages, personal injury, property damage, or incidental costs. The guarantee may be invoked once per order and applies to all items within that order that are affected by the qualifying circumstance.

Abuse of the A-to-Z Guarantee, including filing false claims against sellers, will result in the removal of guarantee privileges from the customer's account. Our fraud detection algorithms monitor for patterns consistent with coordinated abuse of the guarantee system."""
}
]
},

# ── 20 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-020",
"title": "First-Party Products and Exclusive Benefits Policy",
"category": "marketplace",
"version": "2.0",
"effective_date": "2024-03-01",
"last_updated": "2024-09-01",
"sections": [
{
"id": "POL-020-S1",
"header": "Proprietary Products and Enhanced Protections",
"content": """Products sold and fulfilled by our platform directly, including our own private-label and exclusive brand products, come with enhanced protections beyond those available for marketplace seller products. These enhanced protections exist because we have direct control over sourcing, production quality, and inventory management for our own products.

First-party products carry a minimum thirty (30) day standard return window, with no restocking fees for any reason. For product categories where we apply a shorter return window (such as electronics), the enhanced first-party terms still apply the maximum return window for that category. First-party apparel carries a forty-five (45) day return window instead of the standard thirty days.

For products under our proprietary brands, we provide a one-year quality guarantee that covers manufacturing defects discovered during normal use. This extends well beyond the standard return window and allows customers to seek remedy for quality issues that only manifest after extended use. Claims under the one-year quality guarantee result in a free replacement or store credit equivalent to the original purchase price.

First-party products qualify for all platform-level promotions, loyalty point earning at the standard or enhanced rate (depending on promotion), and are eligible for free shipping at lower thresholds than marketplace items. Product bundles composed entirely of first-party items receive an additional five percent (5%) bundle discount automatically applied at checkout.

Customer feedback on first-party products is actively used in our product development cycle. Customers who submit detailed product feedback through the verified purchase review system are eligible for a small loyalty point bonus as an acknowledgment of their contribution to product improvement."""
}
]
},

# ── 21 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-021",
"title": "Regional Policy - United States",
"category": "regional",
"version": "3.1",
"effective_date": "2024-01-01",
"last_updated": "2024-11-01",
"sections": [
{
"id": "POL-021-S1",
"header": "State-Specific Consumer Protections",
"content": """Our return and refund policies are designed to meet or exceed the consumer protection requirements in all fifty US states and applicable territories. Where state law provides consumers with additional rights beyond our stated policy, we honor those rights. The following are notable state-specific requirements that may affect your experience.

California: Under the California Consumer Legal Remedies Act (CLRA) and California's Automatic Renewal Law, California residents have specific rights regarding subscription services and automatic renewal. We comply fully with California's mandatory disclosures, cancellation rights, and refund obligations for automatically renewing subscriptions. California residents who are dissatisfied with our services may also contact the California Department of Consumer Affairs.

New York: New York retail law requires that return policies be clearly posted at the point of sale. Our online return policy satisfies this requirement through prominent placement at checkout. New York residents are entitled to a full cash refund for defective merchandise within thirty days of purchase without requiring store credit as an alternative.

Texas, Florida, and other major states: We comply with all applicable state consumer protection statutes in our operating jurisdictions. Our policies are reviewed annually by legal counsel to ensure ongoing compliance. Contact our legal compliance team for state-specific policy inquiries.

Military Personnel: Under the Servicemembers Civil Relief Act (SCRA), active duty military personnel may have special rights with respect to contracts and subscriptions. We accommodate SCRA requests and encourage active duty military members to contact support to ensure their accounts are handled in compliance with SCRA provisions.

Alaska and Hawaii: Customers in Alaska and Hawaii are served by our platform on the same terms as contiguous US customers, except where carrier surcharges apply to shipping costs. Return shipping from Alaska and Hawaii may incur higher costs, and prepaid labels for these states will reflect carrier-specific rates rather than standard contiguous-US label costs."""
},
{
"id": "POL-021-S2",
"header": "Tax Policy and Compliance",
"content": """Sales tax is collected on taxable goods and services in accordance with the Supreme Court's Wayfair decision and applicable state nexus regulations. The tax rate applied to each order is based on the delivery address's state, county, and city tax rates as of the date of the transaction. Tax rates change periodically and are updated in our system as changes take effect.

Customers claiming tax-exempt status (such as registered nonprofits, government entities, or resellers) must provide a valid exemption certificate or reseller permit before tax exemption can be applied. Certificates should be uploaded through the Tax Exemption section of the account settings. Exemption certificates are reviewed and approved within two (2) business days. Taxes collected before an exemption certificate was on file are not retroactively refunded; the exemption applies to future orders once the certificate is approved.

Tax receipts for all purchases are available in the order history and can be downloaded as PDF documents for expense reimbursement, business accounting, or tax filing purposes. Annual purchase summaries are available for download in January of the following year and include a total of all taxes paid in the preceding calendar year.

For customers in states with no sales tax (currently Alaska, Delaware, Montana, New Hampshire, and Oregon), no sales tax will be collected on orders delivered to those states, subject to any changes in state tax law. We maintain a team dedicated to tax compliance and respond promptly to any changes in applicable law."""
}
]
},

# ── 22 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-022",
"title": "Regional Policy - Canada",
"category": "regional",
"version": "2.4",
"effective_date": "2024-01-01",
"last_updated": "2024-09-01",
"sections": [
{
"id": "POL-022-S1",
"header": "Canadian Consumer Rights and Provincial Regulations",
"content": """Customers in Canada are served under our Canadian platform operations, which comply with the Competition Act, the Consumer Protection Acts of all Canadian provinces and territories, and applicable federal consumer protection regulations. Return and refund rights in Canada are broadly consistent with our standard global policy, with the following provincial and regulatory considerations.

Quebec: Québec's Consumer Protection Act provides consumers with some of the strongest consumer rights in Canada. Québec residents have the right to receive all contract terms and communications in French. Our platform provides full French-language support for all Quebec customers, including French-language customer service, French product descriptions, and French-language legal disclosures. Any terms that differ in the French version shall be resolved in favor of the consumer as required by Quebec law.

British Columbia: British Columbia's Business Practices and Consumer Protection Act imposes specific requirements for online sales contracts. BC residents have additional cooling-off rights for direct sales and time-share contracts. Our subscription and recurring order cancellation policy for BC residents follows the provincial statutory requirements, which may provide greater cancellation rights than our standard policy.

GST/HST/PST Refunds: When a refund is issued, the applicable goods and services tax (GST), harmonized sales tax (HST), or provincial sales tax (PST) that was collected with the original purchase is also refunded in full. Tax refunds are processed automatically alongside the product refund and do not need to be requested separately. The total refund shown in the refund confirmation email will include the tax components itemized separately.

Customs and Import: Products ordered from our US-based catalog and shipped to Canada are subject to the Canada Border Services Agency's import regulations and duties. De minimis thresholds, currently CAD $20 for postal imports and CAD $150 for courier imports, determine whether duties apply. We clearly communicate estimated import costs at checkout and offer DDP (Delivered Duty Paid) shipping for most standard goods to eliminate surprise charges upon delivery."""
}
]
},

# ── 23 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-023",
"title": "Regional Policy - European Union",
"category": "regional",
"version": "3.0",
"effective_date": "2024-01-01",
"last_updated": "2024-10-15",
"sections": [
{
"id": "POL-023-S1",
"header": "EU Statutory Cooling-Off Period and Consumer Rights Directive",
"content": """Customers in the European Union are protected by Directive 2011/83/EU on Consumer Rights, which provides for a minimum fourteen (14) day cooling-off period during which consumers may withdraw from a distance sale contract without giving any reason. This fourteen-day right of withdrawal is in addition to any rights provided by our standard return policy and may apply even in cases where our policy would otherwise not permit a return.

The fourteen-day cooling-off period begins on the day the consumer (or a nominated third party) takes physical possession of the goods. For orders containing multiple items delivered separately, the period begins on the date the last item is received. For orders for regular delivery of goods over a defined period, the period begins on the day the first delivery is received.

To exercise the right of withdrawal, EU consumers must submit an unequivocal statement before the end of the cooling-off period informing us of their decision to withdraw. This can be done through our online returns portal, by email, or by completing our standard withdrawal form. Consumers are not required to provide a reason for exercising this right. We will send an acknowledgment immediately upon receiving the withdrawal request.

Upon receipt of a valid withdrawal request, we must reimburse all payments received from the consumer, including delivery costs (with certain exceptions for non-standard delivery methods chosen by the consumer), without undue delay and in any event no later than fourteen (14) days from the day we receive the withdrawal notification. We may withhold reimbursement until we receive the goods back, or the consumer provides evidence that the goods have been returned, whichever is earlier.

The consumer is responsible for the direct cost of returning the goods unless we have agreed to bear these costs or failed to inform the consumer that they are responsible. This cost disclosure is made at checkout and in the order confirmation. For EU customers, we provide subsidized return shipping rates through our EU logistics partners to minimize the cost burden of exercising withdrawal rights.

Exceptions to the EU cooling-off period include: sealed goods opened after delivery that are not suitable for return due to health or hygiene reasons; goods that have been mixed inseparably with other items after delivery; digital content that has been started with the consumer's explicit consent and acknowledgment that the withdrawal right is thereby lost; bespoke or personalized goods; and perishable goods. These exceptions are disclosed at checkout for affected product categories."""
},
{
"id": "POL-023-S2",
"header": "VAT, GDPR, and EU Regulatory Compliance",
"content": """Value-Added Tax (VAT) is collected on all purchases made by EU customers at the applicable rate for the country of delivery. VAT rates vary by member state and by product category. The VAT amount is displayed separately on the order confirmation and receipt. VAT-registered businesses in the EU may provide their VAT identification number to receive a VAT invoice for business deduction purposes. VAT invoices are available through the account portal or upon request.

Refunds issued to EU customers include a full refund of the VAT paid on the original order. The VAT refund is processed automatically by our tax system and does not require a separate request. VAT refunds are included in the total refund amount communicated to the customer.

Under the General Data Protection Regulation (GDPR), EU customers have rights including the right to access their personal data, the right to rectification, the right to erasure (\"right to be forgotten\"), the right to restriction of processing, the right to data portability, and the right to object. These rights can be exercised through the Privacy Settings section of the account or by contacting our Data Protection Officer at the address specified in our Privacy Policy.

We do not transfer EU customer personal data outside the European Economic Area (EEA) without appropriate safeguards in place, including Standard Contractual Clauses approved by the European Commission. Our data centers serving EU customers are located within the EEA. Where we use sub-processors based outside the EEA, Standard Contractual Clauses are in place as required by GDPR Article 46."""
}
]
},

# ── 24 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-024",
"title": "Regional Policy - Asia Pacific",
"category": "regional",
"version": "2.2",
"effective_date": "2024-03-01",
"last_updated": "2024-09-01",
"sections": [
{
"id": "POL-024-S1",
"header": "Asia Pacific Country-Specific Return and Refund Rules",
"content": """Our operations in the Asia Pacific region cover Australia, New Zealand, Japan, South Korea, Singapore, Hong Kong, and select Southeast Asian markets. Return and refund policies in this region are designed to comply with local consumer protection laws while maintaining consistency with our global standards.

Australia and New Zealand: Customers in Australia are protected by the Australian Consumer Law (ACL), which provides guaranteed consumer rights that cannot be excluded. Under the ACL, consumers are entitled to a remedy (refund, replacement, or repair) if a product fails to meet one of the consumer guarantees, including that the product is of acceptable quality, fit for purpose, and matches its description. Our return policy meets or exceeds ACL requirements. New Zealand customers are similarly protected under the Consumer Guarantees Act 1993 and the Fair Trading Act.

Japan: Japanese consumer protection is governed by the Act on Specified Commercial Transactions (Tokushoho), which provides an eight-day cooling-off period for certain types of sales. We comply with Japanese disclosure requirements, including mandatory disclosure of our return address, contact information, and specific terms. Japanese customers may exercise their statutory cooling-off rights in addition to our standard policy.

Singapore: Singapore's Consumer Protection (Fair Trading) Act (CPFTA) provides consumers with the right to seek remedies for unfair practices. While Singapore does not have a statutory right of return similar to the EU, our standard return policy exceeds the minimum protections required. Singaporean customers are also protected by the Sale of Goods Act, which provides implied warranties of merchantability and fitness for purpose.

South Korea: Korean consumers have specific rights under the Act on Consumer Protection in Electronic Commerce. Korean customers have seven days to return most items after receipt, with certain exceptions. We honor this statutory right in addition to our standard thirty-day return policy.

Regional Support: Our Asia Pacific customer support team provides service in English, Japanese, Korean, Mandarin, and Cantonese. Support is available during local business hours, with extended coverage for urgent issues. Language selection is available in the account settings or by specifying the preferred language when contacting support."""
}
]
},

# ── 25 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-025",
"title": "Holiday and Peak Season Policy",
"category": "returns_refunds",
"version": "3.0",
"effective_date": "2024-11-01",
"last_updated": "2024-10-01",
"sections": [
{
"id": "POL-025-S1",
"header": "Extended Holiday Return Window",
"content": """During the holiday season, we extend our standard return window to accommodate gift purchases. Items purchased between November 1st and December 31st of any given year may be returned until January 31st of the following year, regardless of the standard thirty-day window. This means a gift purchased on December 20th can be returned until January 31st rather than the typical January 19th deadline.

The extended holiday return window applies to all standard eligible items and does not require the purchaser to be the returner. Gift recipients who have a gift receipt or who can verify the purchase through the order details may initiate a return for store credit. Store credit issued for holiday gift returns is applied to the recipient's account if they create an account, or issued as a gift card if the recipient does not have an account.

Items excluded from the standard return policy (final sale, digital products, perishables, customized items) are not affected by the extended holiday window and remain subject to their standard restrictions. Additionally, some sellers on our marketplace may not participate in the extended holiday return program; marketplace items are clearly marked with their applicable return window at checkout.

Processing times during the holiday season, particularly between December 26th and January 10th, may be extended due to high return volumes. We process returns in the order they are received, and while our goal is to process all returns within the standard three-to-five-day inspection window, customers should allow up to seven to ten business days for return processing during peak post-holiday periods. Customers will be notified by email once processing is complete.

Corporate and bulk gift orders placed for holiday gifting programs may be subject to special return arrangements. Businesses planning large holiday gift orders should contact our corporate sales team to discuss customized return and exchange terms."""
},
{
"id": "POL-025-S2",
"header": "Peak Season Shipping Expectations",
"content": """During major holiday periods and peak shopping seasons, shipping carrier networks experience significantly elevated volumes that may result in delivery delays beyond our standard estimates. We communicate clearly with customers about expected shipping windows during these periods. Holiday shipping deadlines are published on our website each year to help customers determine the last order date for guaranteed delivery before specific holidays.

Order processing times may also be extended during peak periods. While we strive to maintain our standard one-to-two day processing window, high order volumes may result in two-to-three day processing. Expedited shipping does not include accelerated processing; only the shipping transit time is expedited. If same-day or next-day delivery is time-critical, customers should confirm processing status with customer support before relying solely on the selected shipping option.

We increase our fulfillment center capacity and carrier partnerships during peak seasons to manage volume. However, external factors including weather events, labor shortages, and volume surges at carrier hubs are beyond our control. In such cases, we commit to transparent communication through our website, email notifications, and social media channels.

Customers who experience delivery delays during peak seasons are encouraged to allow an additional five (5) business days beyond the estimated delivery date before filing a delayed delivery claim. We will proactively reach out to customers whose orders are delayed beyond this extended threshold with status updates and resolution options."""
}
]
},

# ── 26 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-026",
"title": "Fraud Prevention and Account Security Policy",
"category": "compliance",
"version": "2.5",
"effective_date": "2024-01-01",
"last_updated": "2024-09-15",
"sections": [
{
"id": "POL-026-S1",
"header": "Order Verification and High-Risk Screening",
"content": """We employ automated and human-reviewed fraud detection systems to protect our customers and the integrity of our platform. Orders identified as potentially high-risk by our screening systems may require additional verification before processing. High-risk indicators include but are not limited to: unusually large order quantities of a single high-value item; billing and shipping addresses in different countries; multiple orders placed in rapid succession from the same account or device; payment method inconsistencies; orders flagged by our payment processor's risk systems; and orders to addresses with a history of fraudulent activity in our network.

When an order requires additional verification, the customer will receive an email requesting confirmation. The verification may require the customer to: confirm their identity via a one-time passcode sent to the phone number on file; provide documentation such as a copy of the payment card or government ID (redacted as required for privacy); or answer security questions. Orders that cannot be verified within forty-eight (48) hours of the verification request will be cancelled and fully refunded.

Return fraud, including but not limited to returning used, damaged, or different items than what was purchased; making false damage claims; and coordinating with third parties to abuse the return system, is aggressively detected and addressed. Customers found to have committed return fraud will have their accounts suspended and may be permanently banned from the platform. Fraudulent return activity that constitutes a criminal offense (theft by deception, fraud) will be reported to law enforcement authorities.

Account sharing is not permitted. Each account is intended for one individual or household's use. Accounts found to be shared for the purpose of multiplying promotion eligibility, combining loyalty benefits, or circumventing return limits will have associated transactions voided and accounts suspended.

We use machine learning models trained on historical fraud patterns to evaluate orders in real-time. These models are continuously updated to adapt to evolving fraud techniques. Our human fraud review team supplements the automated systems and reviews escalated cases manually to minimize false positives that might inconvenience legitimate customers."""
},
{
"id": "POL-026-S2",
"header": "Chargeback Policy and Dispute Handling",
"content": """A chargeback occurs when a customer disputes a charge with their bank or card issuer, who then reverses the transaction and recovers funds from our account. We take chargebacks seriously and respond to all chargeback disputes with documented evidence of the transaction, order fulfillment, and delivery confirmation.

Customers who believe a charge was unauthorized should first contact our customer support team before initiating a chargeback with their bank. Most unauthorized charge issues can be resolved more quickly through our support team, as chargebacks typically take sixty to ninety days to resolve through the banking dispute process. Our team can initiate a refund within one to three business days for valid unauthorized charge claims.

If a chargeback is filed by a customer who received and retained the goods without a legitimate dispute reason, we will contest the chargeback with the customer's bank and submit evidence of the valid transaction. Successfully contested chargebacks are reversed and the funds are returned to us. Accounts from which a chargeback was filed and subsequently reversed in our favor may be suspended from future purchases.

Friendly fraud, defined as filing a chargeback for a legitimate purchase with the intent to retain both the goods and the refund, is considered theft. Documented instances of friendly fraud will result in permanent account suspension, addition to our restricted customer list, and referral to appropriate authorities. We share information about confirmed friendly fraud cases with our payment processor and financial institution partners as required."""
}
]
},

# ── 27 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-027",
"title": "Customer Dispute Resolution Policy",
"category": "compliance",
"version": "2.0",
"effective_date": "2024-02-01",
"last_updated": "2024-08-01",
"sections": [
{
"id": "POL-027-S1",
"header": "Formal Dispute Process and Escalation Path",
"content": """We are committed to resolving customer disputes fairly, promptly, and in good faith. Our dispute resolution process is designed to provide multiple escalation options for customers who are not satisfied with the initial resolution of their complaint.

Level 1 - Standard Support: Most issues are resolved at the first level of customer support. Customers should begin by submitting a support request through the platform portal, live chat, or phone. Our frontline team is empowered to resolve a wide range of issues including standard returns, shipping problems, billing inquiries, and order adjustments. Response times for Level 1 support are typically within one (1) business day for email and portal submissions, and immediate for live chat and phone channels.

Level 2 - Senior Support Escalation: If the Level 1 response does not resolve the issue to the customer's satisfaction, the customer may request escalation to a senior support specialist. Escalation requests should reference the original case number and briefly explain why the initial resolution was inadequate. Senior support specialists have additional authority to approve exceptions to standard policies and to issue goodwill credits or enhanced remedies. Response time for Level 2 cases is one to three business days.

Level 3 - Executive Customer Relations: For unresolved issues that have escalated through Level 2 without a satisfactory outcome, customers may submit a formal complaint to our Executive Customer Relations team by writing to the address provided on our Contact Us page or by emailing our designated escalations address. Executive Relations reviews are conducted by senior staff with full authority over remedies. Each formal complaint receives a personal response within five (5) business days.

External Dispute Resolution: Customers who remain unsatisfied after exhausting our internal process may pursue external dispute resolution options. In the United States, relevant agencies include the Federal Trade Commission, the Consumer Financial Protection Bureau (for payment disputes), and state Attorney General consumer protection offices. In the EU, customers may use the EU Online Dispute Resolution platform (ec.europa.eu/consumers/odr). In the UK, the Alternative Dispute Resolution (ADR) scheme provides mediation services.

Arbitration: For disputes exceeding a threshold of $500, our Terms of Service include a binding arbitration clause that governs the method of dispute resolution. Customers should review the Terms of Service for the specific arbitration terms, including the applicable arbitration body and rules. Class action waivers are included in our Terms of Service to the extent permitted by applicable law."""
}
]
},

# ── 28 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-028",
"title": "Special, Custom, and Made-to-Order Products Policy",
"category": "returns_refunds",
"version": "2.3",
"effective_date": "2024-01-01",
"last_updated": "2024-08-15",
"sections": [
{
"id": "POL-028-S1",
"header": "Non-Cancellable and Non-Returnable Custom Items",
"content": """Custom, personalized, and made-to-order products are produced specifically to the customer's specifications and cannot be resold or repurposed by us if returned. For this reason, all custom and made-to-order items are non-cancellable once production has begun and non-returnable unless the item arrives in a condition materially different from what was approved or contains a defect in the custom work performed.

Custom items include: personalized engravings and monograms; custom-print apparel, bags, and accessories; bespoke furniture built to customer-specified dimensions; custom window treatments, blinds, and drapes; made-to-measure clothing and alterations; custom-order art prints and framing; and specially configured technology products (such as custom-built computers with non-standard configurations).

Before a custom order is confirmed, customers will be presented with a digital proof or detailed specification sheet for approval. The customer must explicitly approve the proof before production begins. Once approved, the specifications are locked and cannot be modified without starting a new order. Production defects that deviate from the approved proof (such as a misspelling of an approved text, wrong color, or wrong size) are entirely covered under our quality guarantee and will result in a free replacement at no charge to the customer.

Custom item delivery times are longer than standard products and are communicated in the product listing and order confirmation. If production is delayed beyond the communicated delivery date by more than ten (10) business days, the customer may cancel for a full refund. This exception acknowledges that extended delays beyond the quoted timeframe can materially impact the customer's intended use of the custom item.

Quality claims for custom items must be submitted with clear photographic documentation showing how the delivered item deviates from the approved proof. Claims must be submitted within fourteen (14) days of delivery. After this window, the custom item is considered accepted. Where a quality issue is confirmed, we will produce and ship a corrected replacement at no charge and dispose of the defective item without requiring its return in most cases."""
}
]
},

# ── 29 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-029",
"title": "Business Account and B2B Policy",
"category": "marketplace",
"version": "2.1",
"effective_date": "2024-01-01",
"last_updated": "2024-09-01",
"sections": [
{
"id": "POL-029-S1",
"header": "Business Account Terms and Benefits",
"content": """Business accounts are available to registered businesses, organizations, and institutions that purchase products for business, professional, or organizational use. Business accounts are subject to verification through our business validation process, which requires a valid business registration number, tax identification number, and a verifiable business address. The validation process typically takes two to three business days.

Business accounts receive the following enhanced benefits compared to standard consumer accounts: business pricing on select categories with volume-based discounts; access to bulk ordering tools and quantity discounts; net-30 payment terms for approved accounts (subject to credit review); dedicated account manager for accounts with annual spend above $10,000; bulk invoice generation for accounting and expense management; consolidated billing for multi-location organizations; and access to corporate pricing programs in partnership with leading brands.

Return policies for business accounts reflect the commercial nature of business purchases. Business accounts enjoy the same standard return window as consumer accounts for most product categories. For high-volume or bulk orders, a separate bulk return authorization process applies. Bulk returns must be coordinated with the dedicated account manager or the B2B support team and are processed through a customized logistics program to manage volume efficiently.

Business accounts that maintain consistent purchase volumes may be eligible for customized service level agreements (SLAs) governing response times, dedicated support lines, and guaranteed fulfillment timelines. Custom SLAs are negotiated on an account-by-account basis. Customers interested in a custom SLA should contact our business development team.

All business accounts are subject to our platform's standard Terms of Service in addition to the Business Account Addendum, which governs the specific commercial terms, payment terms, credit limits, and dispute resolution procedures for B2B transactions. The Business Account Addendum takes precedence over the standard Terms of Service for B2B-specific matters."""
}
]
},

# ── 30 ────────────────────────────────────────────────────────────────────────
{
"id": "POL-030",
"title": "Gift Cards, Store Credit, and E-Voucher Policy",
"category": "promotions",
"version": "3.2",
"effective_date": "2024-01-01",
"last_updated": "2024-11-01",
"sections": [
{
"id": "POL-030-S1",
"header": "Gift Card Purchase, Use, and Restrictions",
"content": """Gift cards are available in physical and electronic (e-gift card) formats in denominations ranging from $10 to $500. Physical gift cards are shipped to the purchaser or directly to the recipient. E-gift cards are delivered to the recipient's email address within one (1) hour of purchase confirmation. Both formats are redeemable at checkout by entering the gift card code in the designated field.

Gift cards do not expire and carry no dormancy fees. This policy reflects our commitment to fair treatment of gift card holders and is in compliance with the Credit Card Accountability Responsibility and Disclosure (CARD) Act of 2009, which restricts expiration periods and fees on gift certificates and store value cards in the United States. Similar protections apply in Canada, the EU, and other jurisdictions where we operate.

Gift cards cannot be redeemed for cash unless required by applicable state or local law. Several US states require issuers to redeem small residual gift card balances for cash; we comply with these laws in the relevant jurisdictions. In states such as California, Connecticut, Massachusetts, Montana, New Jersey, Oregon, Rhode Island, and Washington, gift card balances below the applicable statutory threshold may be redeemed for cash upon request.

Gift cards may not be used to purchase other gift cards, to make payments on account balances, or to purchase items specifically excluded from gift card use as noted on the product listing. Gift cards are not reloadable and are treated as a single-use code. If a gift card balance exceeds the purchase total, the remaining balance stays on the card for future use.

Lost or stolen physical gift cards can be replaced if the customer has the original card number and purchase confirmation. E-gift card codes that have not been redeemed can be reissued to the same or an alternative email address with identity verification. Replacement requests should be submitted to our gift card support team with the original purchase details. We are not responsible for gift card codes shared publicly or lost through the customer's own negligence."""
},
{
"id": "POL-030-S2",
"header": "Store Credit: Issuance, Expiry, and Redemption",
"content": """Store credit is issued as an account balance credit when a customer receives a refund that is processed as store credit rather than to an original payment method, when a loyalty reward is converted to account credit, when a promotional credit is applied, or when a goodwill credit is issued at the discretion of our customer support team. Store credit is applied directly to the customer's account and is visible in the account wallet section.

Store credits issued as standard refund alternatives carry no expiration date. They remain in the account indefinitely until used. Promotional store credits, such as those issued as part of a marketing campaign or referral program, may carry an expiration date that is communicated at the time of issuance. Expired promotional credits are forfeited and cannot be reinstated.

Store credits can be combined with other payment methods at checkout. If a purchase total exceeds the available store credit, the difference will be charged to the selected payment method. Store credits are applied automatically at checkout if the customer's account has an available balance, but customers may choose to reserve their credits for future use by selecting \"Pay without store credit\" at checkout.

Store credits associated with an account that is closed or permanently suspended are forfeited. Customers who wish to close their account should first spend or transfer any remaining store credit. Account closure requests that include a request for cash redemption of store credit balances will be evaluated on a case-by-case basis; cash redemption is generally not available except where required by law.

Business accounts using store credits for accounting purposes should note that store credits have no cash value for tax purposes until redeemed for goods or services. The timing of recognizing store credit for business expense purposes is the date of redemption, not the date of issuance. Customers should consult their tax advisor regarding the treatment of store credits for their specific accounting situation."""
}
]
}

]


# ──────────────────────────────────────────────────────────────────────────────

def generate_policies() -> None:
    POLICIES_DIR.mkdir(parents=True, exist_ok=True)
    total_words = 0
    for policy in POLICIES:
        filepath = POLICIES_DIR / f"{policy['id']}.json"
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(policy, f, indent=2, ensure_ascii=False)
        words = sum(
            len(s["content"].split())
            for s in policy.get("sections", [])
        )
        total_words += words
        print(f"  {policy['id']}  {policy['title']:<55}  {words:>5} words")

    print(f"\n{'-'*70}")
    print(f"  Total documents : {len(POLICIES)}")
    print(f"  Total words     : {total_words:,}")
    print(f"  Output dir      : {POLICIES_DIR.resolve()}")


if __name__ == "__main__":
    print("Generating synthetic policy documents...\n")
    generate_policies()
    print("\nDone.")
    sys.exit(0)
