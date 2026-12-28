# StockMate - Research

## Problem Statement

I visited Aai Bakery & General Stores in Kokan Nagar, Bhandup West, Mumbai.  
The shop sells dairy products, bakery items, snacks, chocolates and beverages.  
Mr. Narendra Singh, the shopkeeper, explained that milk needs daily replenishment.  
During festivals, customer demand changes and additional varieties of sweets and chocolates are stocked.  
I wanted to build a simple tool to help him identify products that need restocking and plan the required quantities.

## Who I Am Building This For

- Name: Mr. Narendra Singh
- Role: Shopkeeper
- Shop: Aai Bakery & General Stores
- Location: Kokan Nagar, Bhandup West, Mumbai
- Date of Visit: 28 December 2026

I have been purchasing products from this shop for more than
10 years. Since it is close to my home, I decided to understand
how the shopkeeper manages different products and changing
customer requirements.

## Existing Solutions

### 1. Zoho Inventory

Zoho Inventory allows users to set a reorder level for each
product. When the stock falls below that level, the user
receives an email alert.

For this shop, I wanted something simpler where the shopkeeper
could directly check which products need restocking without
depending on email notifications.

### 2. Odoo Inventory

Odoo allows users to define minimum and maximum stock levels
and manage replenishment based on these values.

It offers several useful features, but setting up products and
reordering rules involves additional configuration. For a small
local shop, I wanted to keep the process as simple as possible.

## Research Sources

### Source 1 - Zoho Inventory

[Low Stock Notifications](https://www.zoho.com/us/inventory/kb/items/item-reorder-notification.html)

- Different products can have different reorder levels.
- Low stock alerts help identify products that need attention.
- I decided to use priority indicators to highlight products
  that require attention.

### Source 2 - Odoo Inventory

[Reordering Rules](https://www.odoo.com/documentation/master/applications/inventory_and_mrp/inventory/management/products/reordering_rules.html)

- Minimum stock levels help identify when to reorder.
- Maximum stock levels help avoid unnecessary purchases.
- I used the idea of stock targets to calculate suggested
  replenishment quantities.

## What I Decided to Build

During my conversation with Mr. Narendra Singh, he mentioned
that milk is restocked daily and demand changes during festivals.

He also mentioned that they keep more varieties of sweets,
such as rabdi and gulab jamun, along with larger chocolate
gift packs during festivals.

Based on this conversation, I decided to include the following
features in StockMate:

- Identify products with low visible stock.
- Calculate suggested shelf replenishment quantities.
- Allow the shopkeeper to adjust stock targets.
- Provide a festival mode for selected product categories.
- Generate a downloadable restock list.

## Scope of the Project

The application uses visible product quantities from the
shop visit and configurable stock targets.

Since I do not have historical sales records or complete
warehouse inventory, the recommendations are intended to
help with shelf replenishment planning.

The shopkeeper needs to check any additional stock available
before making a purchase decision.