# StockMate

A simple inventory and shelf restocking planner for a local
bakery and general store in Bhandup West, Mumbai.

## About the Project

I built StockMate after visiting Aai Bakery & General Stores,
a shop near my home where I have been purchasing daily
essentials for more than 10 years.

During my conversation with the shopkeeper, I learned that
some products require daily replenishment, while demand for
other products changes during festivals.

I wanted to build a small tool that could help the shopkeeper
identify which products need attention and how many additional
units may be required on the shelves.

## Field Visit

| Details | Information |
|---|---|
| Shop | Aai Bakery & General Stores |
| Location | Kokan Nagar, Bhandup West, Mumbai |
| Shopkeeper | Mr. Narendra Singh |
| Date | 28 December 2026 |
| Duration | 24 minutes |

More details about the visit and photographs are available
in [Fieldwork](fieldwork.md).

## Problem Statement

A local general store manages several categories of products,
including dairy items, snacks, chocolates and beverages.

Keeping track of these products becomes challenging when
different items have different stock requirements.

StockMate allows the user to review visible stock, adjust
stock targets and generate a restocking list.

## Features

- Product-wise restock recommendations
- Category-wise stock targets
- Festival demand adjustments
- Product search and filtering
- Colour-coded priority levels
- Inventory insights
- CSV upload and download
- Invalid record handling
- Automated unit tests

## Technology Used

| Technology | Purpose |
|---|---|
| Python | Business logic and calculations |
| Pandas | CSV processing and validation |
| Streamlit | User interface |
| unittest | Automated testing |
| Git and GitHub | Version control |

## How It Works

1. The application reads product observations from a CSV file.
2. Each record is checked for missing or incorrect values.
3. Valid products are compared with their category stock targets.
4. Restock quantities and priorities are calculated.
5. The results are displayed on the dashboard.
6. The user can download the restock list as a CSV file.

## Restock Calculation

The following formula is used to calculate the suggested
number of additional units.

```text
Restock Quantity = max(0, Target Stock - Visible Stock)
```

For example, if a product has 2 visible units and its
target is 6 units, the suggested restock quantity is 4.

The maximum function prevents negative recommendations
when available stock exceeds the target.

## Festival Mode

During the field visit, the shopkeeper mentioned that
demand increases during festivals. He also keeps additional
varieties of sweets and larger chocolate gift packs.

Based on this observation, I added a festival mode that
allows the user to increase stock targets for selected
product categories.

```text
Adjusted Target = ceil(Target Stock × (1 + Increase / 100))
```

For example, a target of 6 units with a 25% increase
becomes 8 units after rounding up.

The percentage can be adjusted from the dashboard.

## Priority Calculation

| Stock Availability | Priority |
|---|---|
| Zero stock with a positive target | Out of Stock |
| Above 0% to 30% | High |
| Above 30% to 60% | Medium |
| Above 60% but below target | Low |
| Target reached or exceeded | Sufficient |

## Dataset

The dataset contains 20 product entries across four
product categories.

- Dairy
- Chocolates
- Snacks
- Beverages

The visible quantities were estimated from photographs
taken during my shop visit, with AI assistance in
identifying products and organising the CSV.

Each record includes a reference to its source photograph
so that the observations can be reviewed.

The stock targets are configurable demonstration values.
They are not historical sales figures or confirmed
purchasing requirements.

The dataset is available in [data.csv](data.csv).

## Sample Output

The following results were obtained using the current
dataset and default stock targets.

| Metric | Normal Mode | Festival Mode (+25%) |
|---|---:|---:|
| Total Products | 20 | 20 |
| Products Requiring Restock | 20 | 20 |
| High Priority Products | 14 | 15 |
| Sufficient Stock | 0 | 0 |
| Suggested Restock Units | 93 | 111 |

Festival mode suggested 18 additional units under
the selected assumptions.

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

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the following URL in your browser.

http://localhost:8501

## Running the Tests

```bash
python -m unittest test_analysis.py -v
```

The project includes 18 automated test cases covering:

- Restock calculations
- Negative stock quantities
- Missing product names
- Duplicate product IDs
- Invalid dates
- Invalid categories
- Priority thresholds
- Festival mode calculations
- Inventory summary calculations

## Error Handling

The application checks individual records before
performing calculations.

If a product contains an invalid quantity, missing
information or a duplicate product ID, the application
displays a warning and continues processing valid records.

## Project Files

| File | Description |
|---|---|
| app.py | Streamlit dashboard |
| analysis.py | Inventory calculations and validation |
| test_analysis.py | Automated unit tests |
| data.csv | Product observations |
| requirements.txt | Python dependencies |
| research.md | Research and existing solutions |
| fieldwork.md | Shop visit and conversation |
| reflection.md | Personal reflection |
| photos/ | Field visit photographs |
| ai-chats/ | AI conversations used during development |

## Limitations

- Visible shelf quantities may differ from actual inventory.
- Products stored behind other items or in storage areas
  may not be visible in photographs.
- The application does not track historical sales.
- Festival demand adjustments are based on user input.
- The same default target is used for products within
  a category.
- The application does not automatically predict future demand.
- Reserve stock should be checked before placing an order.

## Future Improvements

- Individual stock targets for each product.
- Historical sales tracking.
- Expiry date monitoring for dairy products.
- Supplier delivery time tracking.
- Support for seasonal product varieties.

## Demo Video

The three-minute application demonstration will be linked here.

## AI Usage

I used ChatGPT to assist with research, organising product
observations, application development, debugging, testing
and documentation.

The field visit and conversation with the shopkeeper
were conducted by me.

AI conversations used during development will be included
in the ai-chats folder.

## Author

Shubham Keluskar

[GitHub](https://github.com/shubhamkeluskar)