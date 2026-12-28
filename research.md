## Existing Solutions.

### 1. Zoho Inventory

Zoho Inventory allows users to set a reorder level for each product.
When the stock falls below that level, the user receives an email alert.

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
- I plan to use a similar approach to highlight low stock items.

### Source 2 - Odoo Inventory

[Reordering Rules](https://www.odoo.com/documentation/master/applications/inventory_and_mrp/inventory/management/products/reordering_rules.html)

- Minimum stock levels help identify when to reorder.
- Maximum stock levels help avoid unnecessary purchases.
- I plan to use these concepts to calculate suggested restock quantities.

## What I Plan to Do Differently

During my conversation with Mr. Narendra Singh, he mentioned
that milk is restocked daily and demand changes during festivals.

He also mentioned that they keep more varieties of sweets,
such as rabdi and gulab jamun, along with larger chocolate gift
packs during festivals.

Based on this, I plan to add an option where the shopkeeper
can adjust expected demand for selected products during festivals
and check the suggested restock quantities.
