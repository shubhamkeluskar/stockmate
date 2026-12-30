# StockMate – Research

## Problem Statement

I visited Aai Bakery & General Stores in Kokan Nagar, Bhandup West, Mumbai.  
The shop sells dairy products, bakery items, snacks, chocolates and beverages.  
Mr. Narendra Singh, the shopkeeper, explained that milk requires daily replenishment.  
Customer demand changes during festivals, and additional products are stocked accordingly.  
I wanted to build a simple tool to help him review available inventory and calculate suggested purchase quantities.

## Who I Am Building This For

| Details | Information |
|---|---|
| Name | Mr. Narendra Singh |
| Role | Shopkeeper |
| Shop | Aai Bakery & General Stores |
| Location | Kokan Nagar, Bhandup West, Mumbai |
| Date of Visit | 28 December 2026 |

I have been purchasing products from this shop for more than
10 years. Since it is close to my home, I decided to understand
how the shopkeeper manages different products and changing
customer requirements.

The conversation helped me understand how daily replenishment,
supplier availability and customer preferences influence
inventory decisions.

## Existing Solutions

### 1. Zoho Inventory

Zoho Inventory allows users to configure reorder levels for
individual products and receive notifications when stock
falls below the configured level.

This approach helps businesses identify products that
require replenishment.

#### Why it was not the best fit for this shop

For a small neighbourhood shop, I wanted the shopkeeper
to be able to review purchase requirements directly while
working at the counter.

A simple dashboard showing available quantities and purchase
recommendations would reduce the need to depend on separate
email notifications.

### 2. Odoo Inventory

Odoo Inventory allows users to define minimum and maximum
stock levels and manage replenishment based on configured
rules.

It provides additional inventory and purchasing capabilities
that are useful for businesses with more detailed operations.

#### Why it was not the best fit for this shop

Setting up products, replenishment rules and related
configuration would introduce additional work for the
shopkeeper.

The requirement I identified was a quick way to review
stock availability and calculate purchase quantities
during daily operations.

## Research Sources

### Source 1 – Zoho Inventory

[Low Stock Notifications](https://www.zoho.com/us/inventory/kb/items/item-reorder-notification.html)

- Different products can have different reorder levels.
- Low stock notifications help identify products that require attention.
- I used this idea to display replenishment priorities directly on the dashboard.

### Source 2 – Odoo Inventory

[Reordering Rules](https://www.odoo.com/documentation/master/applications/inventory_and_mrp/inventory/management/products/reordering_rules.html)

- Minimum stock levels help identify when replenishment is required.
- Maximum stock levels help control unnecessary purchases.
- I used the idea of stock targets to calculate suggested purchase quantities.

## Findings From the Shop Visit

During my conversation with Mr. Narendra Singh, I learned
that different products require different approaches to
inventory planning.

Milk is replenished regularly, while some packaged products
sell more slowly.

Nearby wholesalers can arrange additional products when
stock runs low during the day.

The shop also keeps additional varieties of sweets, such as
rabdi and gulab jamun, along with larger chocolate gift
packs during festivals.

Another consideration was that the quantity visible on
the shelf may represent only part of the available stock.

## What I Decided to Build

Based on the research and shop visit, I decided to include
the following features in StockMate.

- Record shelf and reserve stock separately.
- Calculate total available stock.
- Suggest purchase quantities using configurable targets.
- Support different product demand levels.
- Allow adjustments for festival demand.
- Highlight products requiring replenishment.
- Monitor expiry dates when available.
- Allow multiple products to be updated together.
- Save inventory updates locally.
- Generate a downloadable inventory report.

## Why These Features Matter

| Observation | Application Feature |
|---|---|
| Different products sell at different rates | Product-wise demand levels |
| Additional stock may be available in storage | Reserve stock calculation |
| Demand changes during festivals | Festival mode |
| Perishable products require attention | Expiry monitoring |
| Multiple products require regular updates | Bulk inventory editing |
| Stock decisions may be made during the day | Purchase recommendations |
| Inventory updates need to be retained | SQLite storage |

## Scope of the Project

StockMate uses product observations from the shop visit,
manually entered inventory information and configurable
stock targets.

The application supports short-term inventory planning.

Historical sales records, exact supplier delivery schedules
and complete inventory records were unavailable.

The calculated recommendations therefore depend on the
information entered by the user.

The shopkeeper retains the final decision regarding purchase
quantities, supplier availability and product freshness.