# StockMate – Inventory and Restock Planner

StockMate is a Python-based inventory planning application developed
for a local bakery and general store in Bhandup West, Mumbai.

It helps the shopkeeper review available stock, identify products
that require attention and calculate suggested purchase quantities.

## Project Walkthrough

[Watch the StockMate Project Walkthrough](https://drive.google.com/file/d/1GhQMzHiIGZFZi5sYLJ8r8rWNmo5hdpow/view?usp=sharing)

The walkthrough covers fieldwork findings, technical implementation,
inventory management, restocking calculations, festival demand
adjustments and expiry monitoring.

## About the Project

I developed StockMate after visiting Aai Bakery & General Stores,
a neighbourhood shop where I have been purchasing daily essentials
for more than 10 years.

During my conversation with the shopkeeper, I learned how he manages
daily requirements, arranges additional products through nearby
wholesalers and prepares for changes in customer demand during
festivals.

One observation that influenced the application was that the
quantity displayed on a shelf may represent only part of the
available inventory.

This led me to consider both shelf stock and reserve stock
while calculating purchase requirements.

## Field Visit

| Details | Information |
|---|---|
| Shop | Aai Bakery & General Stores |
| Location | Kokan Nagar, Bhandup West, Mumbai |
| Shopkeeper | Mr. Narendra Singh |
| Date | 28 December 2026 |
| Duration | 24 minutes |
| Operating Hours | 7 AM to 11 PM |

Further details are available in [Fieldwork](fieldwork.md).

## Problem Statement

A local retail shop handles products with different demand
patterns, storage requirements and shelf lives.

Daily essentials such as milk require regular replenishment,
while some packaged products sell more slowly.

Customer demand also changes during festivals.

Ordering additional products based only on visible stock can
result in unnecessary purchases when additional quantities
are already available in storage.

StockMate provides a simple way to review inventory and
calculate suggested purchase quantities using configurable
stock targets and available inventory.

## Features

- Bulk inventory updates
- Persistent local storage using SQLite
- Product-wise demand levels
- Adjustable category stock targets
- Festival demand adjustments
- Shelf and reserve stock management
- Expiry monitoring
- Supplier return reminders
- Product search and filtering
- Colour-coded stock status
- Category-wise inventory insights
- Downloadable inventory report
- CSV data validation
- Automated unit tests

## Technology Used

| Technology | Purpose |
|---|---|
| Python | Business logic and calculations |
| Streamlit | Interactive dashboard |
| Pandas | Data processing and validation |
| SQLite | Local inventory storage |
| unittest | Automated testing |
| Git and GitHub | Version control |

## How the Application Works

1. The application reads product observations from `data.csv`.
2. Each record is checked for invalid or missing values.
3. Previously saved inventory updates are loaded from SQLite.
4. Saved updates are associated with their corresponding products.
5. The user can update quantities, demand levels and expiry details.
6. The application calculates stock requirements.
7. Products are displayed according to their stock status.
8. The inventory report can be downloaded as a CSV file.

## Inventory Calculations

### Total Stock

```text
Total Stock = Shelf Stock + Reserve Stock
```

### Purchase Quantity

```text
Purchase Quantity = max(0, Target Stock - Total Stock)
```

Consider the following example.

| Parameter | Quantity |
|---|---:|
| Shelf Stock | 5 |
| Reserve Stock | 2 |
| Total Available Stock | 7 |
| Target Stock | 8 |
| Suggested Purchase | 1 |

The shopkeeper already has seven units available and needs
one additional unit to reach the target.

When available stock exceeds the target, the suggested purchase
quantity remains zero.

### Unknown Reserve Stock

An unknown reserve quantity and a confirmed reserve quantity
of zero are treated differently.

- Zero means that no additional stock is available.
- Unknown means that the available reserve stock has not been confirmed.

When reserve information is unavailable, the application avoids
confirming a purchase quantity until the required information
is available.

## Demand Levels

The application uses three demand levels.

| Demand | Multiplier |
|---|---:|
| High | 1.5 |
| Medium | 1.0 |
| Low | 0.5 |

```text
Target Stock = ceil(Base Target × Demand Multiplier)
```

For a product with a base target of 10 units, the calculated
target would be 15 units for high demand, 10 units for medium
demand and 5 units for low demand.

The calculations are rounded upwards to whole units.

These multipliers are planning assumptions and can be modified
in the business logic.

## Festival Mode

During the field visit, the shopkeeper mentioned that he keeps
additional varieties of sweets, including rabdi and gulab jamun,
along with larger chocolate gift packs during festivals.

This observation influenced the festival mode feature.

The user can increase expected demand for selected categories.

- Chocolate
- Snacks
- Sweets

```text
Festival Target =
ceil(Base Target × Demand Multiplier × (1 + Increase / 100))
```

The default increase is 25% and can be adjusted from the sidebar.

### Example Calculation

Consider a snack product with a base target of five units,
a high demand setting and seven available units.

| Parameter | Normal Mode | Festival Mode (+25%) |
|---|---:|---:|
| Base Target | 5 | 5 |
| Demand Multiplier | 1.5 | 1.5 |
| Available Stock | 7 | 7 |
| Calculated Target | 8 | 10 |
| Suggested Purchase | 1 | 3 |

The expected increase changes the calculated purchase requirement
without changing the physical stock quantity.

These example quantities illustrate the application logic.
They are not verified historical sales figures.

## Stock Priority

The application compares available stock with the calculated
target to determine replenishment priority.

| Availability | Status |
|---|---|
| Zero stock with a positive target | Out of Stock |
| Above zero and up to 30% of target | High |
| Above 30% and up to 60% | Medium |
| Above 60% but below target | Low |
| Target reached or exceeded | Sufficient |
| Reserve quantity unavailable and shelf stock is low | Check Stock |

Demand level represents expected product demand.

Stock priority represents the urgency of replenishment based
on the currently available quantity.

A high-demand product can therefore have a low replenishment
priority when sufficient quantities are already available.

## Expiry Monitoring

The user can enter expiry dates for individual products and
configure a warning period.

The application identifies products that are:

- Expired
- Expiring today
- Approaching expiry
- Within their entered expiry date

Products requiring expiry review are excluded from automatic
purchase recommendations until reviewed.

If supplier returns are applicable, the application reminds
the user to check the return deadline.

Products without an entered expiry date are reported separately.

## Dataset and Storage

The initial dataset contains 20 product entries across four
categories.

- Dairy
- Chocolate
- Snacks
- Beverages

I collected photographs during my shop visit and used them
to organise the initial inventory observations.

ChatGPT assisted with identifying products and organising
the CSV records.

The visible quantities are photograph-based estimates and
may differ from the complete inventory available at the shop.

Each record includes a reference to its source photograph.

### Data Fields

| Field | Description |
|---|---|
| product_id | Unique product identifier |
| product_name | Name of the product |
| category | Product category |
| visible_stock | Estimated visible quantity |
| unit | Unit of measurement |
| observation_date | Date of observation |
| source_photo | Corresponding photograph |

### Local Database

SQLite stores subsequent inventory updates, including:

- Shelf stock
- Reserve stock
- Demand level
- Expiry date
- Supplier return setting

The local database is created automatically when the
application starts.

The original CSV remains separate from inventory updates.

Local database files are excluded from the GitHub repository.
A fresh installation starts with the original CSV observations.

The inventory values shown in the project walkthrough include
additional illustrative values entered during testing.

## Sample Results

Using the original CSV observations and default stock targets,
the shelf replenishment calculations produced the following
results.

| Metric | Normal Mode | Festival Mode (+25%) |
|---|---:|---:|
| Total Products | 20 | 20 |
| Suggested Shelf Replenishment Units | 93 | 111 |

The festival adjustment increased the calculated shelf
requirement by 18 units.

These figures represent estimated shelf replenishment
requirements.

Final purchase quantities depend on confirmed reserve stock,
demand settings and expiry information.

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/shubhamkeluskar/stockmate.git
cd stockmate
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start the application

```bash
python -m streamlit run app.py
```

Open the application in your browser.

[http://localhost:8501](http://localhost:8501)

SQLite is included with Python and does not require a separate
database server.

## How to Update Inventory

1. Open the Edit Inventory section.
2. Locate the required product.
3. Enter the shelf and reserve quantities.
4. Select the demand level.
5. Enter the expiry date if available.
6. Select the supplier return option if applicable.
7. Click Save All Changes.

The updated values are stored in the local SQLite database
and remain available after restarting the application.

## Automated Testing

Run the following command.

```bash
python -m unittest test_analysis.py -v
```

The project includes 18 automated test cases covering:

- Restock calculations
- Negative stock quantities
- Invalid stock values
- Missing product names
- Duplicate product IDs
- Invalid dates and categories
- Priority thresholds
- Festival demand adjustments
- Inventory summary calculations

All 18 existing tests passed during local development.

Dashboard interactions and database persistence were also
checked manually.

## Error Handling

The application validates individual CSV records before
processing them.

Records containing invalid quantities, missing information
or duplicate product IDs are excluded, and a warning is
displayed to the user.

Valid records continue to be processed.

For example, when I tested a negative stock quantity in one
record, the validation returned the following result.

```text
Row 2: Stock cannot be negative.
Valid records: 19
```

## Project Structure

| File | Description |
|---|---|
| [app.py](app.py) | Streamlit dashboard and inventory editor |
| [analysis.py](analysis.py) | Inventory validation and calculations |
| [database.py](database.py) | SQLite database operations |
| [test_analysis.py](test_analysis.py) | Automated unit tests |
| [data.csv](data.csv) | Initial product observations |
| [requirements.txt](requirements.txt) | Python dependencies |
| [research.md](research.md) | Problem research and existing solutions |
| [fieldwork.md](fieldwork.md) | Shop visit and observations |
| [reflection.md](reflection.md) | Personal reflection and development learnings |
| [photos/](photos/) | Field visit photographs |
| [ai-chats/](ai-chats/) | AI conversation excerpts and development decisions |

## Limitations

- Visible quantities may differ from actual shop inventory.
- Some products may be hidden behind other products.
- The application depends on accurate manual stock updates.
- Historical sales records are unavailable.
- Demand multipliers and stock targets are planning assumptions.
- Festival adjustments cannot predict actual customer demand.
- Expiry monitoring depends on correctly entered dates.
- Supplier returns depend on individual supplier agreements.
- SQLite storage is intended for local, single-user operation.
- The application does not manage multiple expiry batches
  of the same product.

The shopkeeper should review the recommendations before
placing an order, particularly for perishable products.

## Future Improvements

- Historical sales tracking
- Individual product stock targets
- Barcode-based inventory updates
- Multiple expiry batch management
- Supplier delivery time tracking

## AI Usage

I used ChatGPT for research assistance, organising observations,
code development, debugging, testing and documentation.

I personally visited the shop, spoke with the shopkeeper and
collected the photographs.

Selected AI conversation excerpts, debugging discussions and
development decisions are documented in
[AI Conversations](ai-chats/conversation.md).

## Author

Shubham Keluskar

[GitHub](https://github.com/shubhamkeluskar)