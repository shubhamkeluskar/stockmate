# StockMate

A simple inventory and restock planning application for a local
bakery and general store in Bhandup West, Mumbai.

## About the Project

I built StockMate after visiting Aai Bakery & General Stores,
a shop near my home where I have been purchasing daily
essentials for more than 10 years.

During my conversation with the shopkeeper, I learned that
milk needs to be restocked daily, while demand for sweets
and chocolates increases during festivals.

I wanted to build something that could help the shopkeeper
review available stock and decide which products require
replenishment.

## Field Visit

| Details | Information |
|---|---|
| Shop | Aai Bakery & General Stores |
| Location | Kokan Nagar, Bhandup West, Mumbai |
| Shopkeeper | Mr. Narendra Singh |
| Date | 28 December 2026 |
| Duration | 24 minutes |

More details are available in [Fieldwork](fieldwork.md).

## Problem Statement

A small retail shop manages several categories of products,
each having different stock requirements and demand patterns.

A product may have only a few units displayed on the shelf
while additional quantities are available in storage.

Placing an order based only on shelf stock could result
in unnecessary purchases.

StockMate considers both shelf stock and reserve stock
before calculating suggested purchase quantities.

## Features

- Bulk inventory updates
- Permanent local storage using SQLite
- Product-wise demand levels
- Adjustable stock targets
- Festival demand adjustment
- Shelf and reserve stock management
- Expiry monitoring
- Supplier return reminders
- Product search and filtering
- Colour-coded stock status
- Downloadable inventory report
- CSV data validation
- Automated unit tests

## Technology Used

| Technology | Purpose |
|---|---|
| Python | Business logic |
| Streamlit | User interface |
| Pandas | Data processing and validation |
| SQLite | Local inventory storage |
| unittest | Automated testing |
| Git and GitHub | Version control |

## How the Application Works

1. The application reads the original product observations
   from data.csv.
2. Each record is checked for invalid or missing values.
3. Previously saved inventory updates are loaded from SQLite.
4. The user can update stock quantities, demand levels and
   expiry details.
5. The application calculates stock requirements.
6. Products are displayed according to their priority.
7. The updated inventory report can be downloaded as a CSV.

## Inventory Calculation

### Total Stock

```text
Total Stock = Shelf Stock + Reserve Stock
```

### Purchase Quantity

```text
Purchase Quantity = max(0, Target Stock - Total Stock)
```

For example, consider a product with the following quantities.

| Parameter | Quantity |
|---|---:|
| Shelf Stock | 4 |
| Reserve Stock | 6 |
| Total Stock | 10 |
| Target Stock | 15 |
| Suggested Purchase | 5 |

The application prevents negative purchase quantities.

If reserve stock is unknown, the application leaves the
purchase quantity unconfirmed.

## Demand Levels

The application uses three configurable planning levels.

| Demand | Multiplier |
|---|---:|
| High | 1.5 |
| Medium | 1.0 |
| Low | 0.5 |

For a product with a base target of 10 units, the adjusted
target would be 15 units for high demand, 10 units for
medium demand and 5 units for low demand.

These multipliers are planning assumptions and can be
modified in the business logic.

## Festival Mode

During the field visit, the shopkeeper mentioned that
he keeps additional varieties of sweets such as rabdi
and gulab jamun, along with larger chocolate gift packs,
during festivals.

This observation influenced the festival mode feature.

The user can increase stock targets for chocolates,
snacks and sweets during periods of higher expected demand.

```text
Festival Target = ceil(Adjusted Target × (1 + Increase / 100))
```

The default increase is 25% and can be changed from
the sidebar.

## Expiry Monitoring

The user can enter expiry dates for individual products
and configure a warning period.

The application identifies products that are:

- Expired
- Expiring today
- Approaching expiry
- Within their entered expiry date

Products requiring expiry review are excluded from
automatic purchase recommendations until reviewed.

If supplier returns are applicable, the application
reminds the user to check the return deadline.

## Stock Priority

| Availability | Status |
|---|---|
| Zero stock with a positive target | Out of Stock |
| Up to 30% of target | High |
| Above 30% to 60% | Medium |
| Above 60% but below target | Low |
| Target reached or exceeded | Sufficient |
| Reserve quantity unavailable and shelf stock is low | Check Stock |

Expiry-related warnings take priority over stock calculations.

## Dataset and Storage

The project includes 20 product entries across four categories.

- Dairy
- Chocolates
- Snacks
- Beverages

The initial CSV contains visible product counts estimated
from photographs taken during the shop visit, with AI
assistance in identifying products and organising records.

Each entry includes a reference to its source photograph.

The original CSV is preserved separately from subsequent
inventory updates.

SQLite stores changes made through the application, including:

- Shelf stock
- Reserve stock
- Demand level
- Expiry date
- Supplier return setting

The local database is created automatically when the
application starts.

Local inventory updates are excluded from the GitHub
repository. A fresh installation starts with the original
CSV observations.

## Sample Results

Using the original CSV observations and default stock
targets, the shelf replenishment calculations produced
the following results.

| Metric | Normal Mode | Festival Mode (+25%) |
|---|---:|---:|
| Total Products | 20 | 20 |
| Suggested Shelf Replenishment Units | 93 | 111 |

The festival adjustment increased the calculated shelf
requirement by 18 units.

These figures represent shelf replenishment estimates.
Final purchase quantities depend on confirmed reserve
stock, demand settings and expiry information.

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

http://localhost:8501

SQLite is included with Python and does not require
a separate database server.

## How to Update Inventory

1. Open the Edit Inventory section.
2. Select the product row.
3. Enter the shelf and reserve quantities.
4. Select the demand level.
5. Enter the expiry date if available.
6. Select the supplier return option if applicable.
7. Click Save All Changes.

The updated values are stored in the local SQLite database
and remain available after restarting the application.

## Automated Testing

Run the following command:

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

## Error Handling

The application checks individual CSV records before
processing them.

Records containing invalid quantities, missing information
or duplicate product IDs are excluded, and a warning is
displayed to the user.

Valid records continue to be processed.

## Project Structure

| File | Description |
|---|---|
| app.py | Streamlit dashboard and inventory editor |
| analysis.py | Inventory validation and calculations |
| database.py | SQLite database operations |
| test_analysis.py | Automated unit tests |
| data.csv | Original product observations |
| requirements.txt | Python dependencies |
| research.md | Research and existing solutions |
| fieldwork.md | Shop visit and observations |
| reflection.md | Personal reflection, to be added |
| photos/ | Field visit photographs |
| ai-chats/ | AI conversation history, to be added |

## Limitations

- Visible quantities may differ from actual shop inventory.
- Some products may be hidden behind other products.
- The application depends on accurate manual stock updates.
- Historical sales records are unavailable.
- Demand multipliers are configurable assumptions.
- Expiry monitoring depends on correctly entered dates.
- Supplier returns depend on individual supplier agreements.
- SQLite storage is intended for local, single-user operation.
- The application does not manage multiple expiry batches
  of the same product.

## Future Improvements

- Historical sales tracking.
- Individual product stock targets.
- Barcode-based inventory updates.
- Multiple expiry batch management.
- Supplier delivery time tracking.

## Demo Video

The three-minute application demonstration will be linked here.

## AI Usage

I used ChatGPT for research assistance, organising observations,
code development, debugging, testing and documentation.

The shop visit and conversation with the shopkeeper were
conducted by me.

AI conversation history will be included in the ai-chats folder.

## Author

Shubham Keluskar

[GitHub](https://github.com/shubhamkeluskar)