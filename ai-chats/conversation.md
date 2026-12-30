# StockMate – AI Conversation Excerpts

This document contains selected excerpts and summaries from
my development conversations with ChatGPT.

Longer discussions and repeated code have been shortened
for readability. Personal information and unrelated
discussions have been excluded.

I used ChatGPT for research, data organisation, code generation,
debugging, testing and documentation.

I ran the application locally, reviewed the suggested
implementation and made changes based on the requirements
identified during the shop visit.

## 1. CSV Validation and Debugging

### My Input

While running `analysis.py`, I encountered the following error.

```text
TypeError: Invalid value '2' for dtype 'str'.
Value should be a string or missing value, got 'int' instead.
```

### AI Assistance

ChatGPT suggested converting the records into Python
dictionaries before assigning validated integer values.

### What I Did

I understood that the CSV records were loaded as strings
and assigning an integer directly to a string-based Pandas
record caused a data type mismatch.

I applied the suggested change using:

```python
data.to_dict(orient="records")
```

This allowed individual fields to hold their appropriate
Python data types during validation.

I reran the application, and all 20 records were processed
successfully.

I also tested the validation logic by passing a negative
stock quantity without modifying the original CSV.

### Test Command

```powershell
python -c "from analysis import *; data = load_data(); data.loc[0, 'visible_stock'] = '-5'; valid, errors = validate_data(data); print(errors); print('Valid records:', len(valid))"
```

### Test Result

```text
['Row 2: Stock cannot be negative.']
Valid records: 19
```

The application rejected the invalid record and continued
processing the remaining records.

## 2. Dashboard Compatibility Issue

### My Input

While running the Streamlit dashboard, I encountered the
following error.

```text
ImportError: DLL load failed while importing rpds:
An Application Control policy has blocked this file.
```

### AI Assistance

ChatGPT suggested using Streamlit's built-in progress bars
as an alternative way to display inventory insights.

### What I Did

I replaced the affected chart implementation with
Streamlit's `st.progress()` component.

I ran the application again and verified that the inventory
insights were displayed correctly without changing Windows
security settings.

This allowed me to retain the required visual information
while keeping the application compatible with my local
environment.

## 3. Shelf Stock and Reserve Stock

### My Input (Excerpt)

> fridge me 4 bollte/pack hai matlab baki store me bhi
> thdoa extra maal pada hoga

*English translation — If four bottles or packets are visible
in the refrigerator, there could also be additional stock
in storage.*

### AI Assistance

We discussed introducing an editable reserve stock field
and including it in purchase calculations.

### My Decision

I realised that calculating purchase requirements using only
visible stock could result in unnecessary purchases.

A shopkeeper may have additional quantities available in
storage.

I therefore decided to include reserve stock in the
calculation.

The updated calculation considers both quantities.

```text
Total Stock = Shelf Stock + Reserve Stock

Purchase Quantity = max(0, Target Stock - Total Stock)
```

I also retained the distinction between unknown reserve
stock and zero reserve stock.

When the reserve quantity is unknown, the purchase
recommendation remains unconfirmed.

## 4. Inventory Updates and SQLite Storage

### My Input (Excerpt)

> isme bohot time ja raha hai data set ko update nhi
> kr sakte and fir se run krte hai ?

*English translation — This is taking too much time.
Can we update the dataset directly and run the application again?*

### AI Assistance

We discussed simplifying the inventory update process by
allowing multiple products to be edited together.

ChatGPT also assisted with implementing SQLite storage
for persistent inventory updates.

### My Decision

While testing the application, I found that updating
individual products separately was time-consuming.

I decided to simplify this process by allowing multiple
products to be edited together using a single save button.

I integrated SQLite to maintain inventory updates separately
from the original CSV observations.

The application uses the product ID to associate saved
inventory updates with the corresponding CSV records.

I verified the saved records through the terminal.

### Verification

```powershell
python -c "from database import get_saved_products; print('Saved products:', len(get_saved_products()))"
```

```text
Saved products: 20
```

I also checked that the updated inventory remained available
after restarting the application.

## 5. Festival Demand and Stock Calculations

### Requirement

During the shop visit, Mr. Narendra Singh explained that
customer demand changes during festivals.

He mentioned additional varieties of sweets and larger
chocolate gift packs.

### AI Assistance

ChatGPT helped me explore an adjustable percentage-based
approach for calculating festival stock requirements.

### Implementation

The application applies the festival adjustment to selected
product categories.

- Chocolate
- Snacks
- Sweets

The calculation uses the configured category target,
product demand level and expected festival increase.

```text
Festival Target =
ceil(Base Target × Demand Multiplier × (1 + Increase / 100))
```

During testing, I reviewed how changing Festival Mode
affected target quantities and purchase recommendations.

For example, a snack product with seven available units,
a base target of five and a high demand multiplier of
1.5 produces the following results.

| Parameter | Normal Mode | Festival Mode (+25%) |
|---|---:|---:|
| Available Stock | 7 | 7 |
| Calculated Target | 8 | 10 |
| Suggested Purchase | 1 | 3 |

The festival percentage is a configurable planning assumption.

## 6. Testing and Validation

I used ChatGPT to help generate automated test cases and
identify possible edge cases in inventory calculations
and CSV validation.

I executed the tests locally using Python's built-in
`unittest` framework.

### Command

```powershell
python -m unittest test_analysis.py
```

### Terminal Output

```text
..................
----------------------------------------------------------------------
Ran 18 tests in 0.185s

OK
```

### Automated Test Coverage

- Restock quantity calculations
- Excess and sufficient stock
- Negative stock quantities
- Invalid stock values
- Duplicate product IDs
- Missing product names
- Invalid observation dates
- Unknown product categories
- Priority thresholds
- Festival demand adjustments
- Missing CSV files
- Inventory summary calculations

### Manual Verification

I separately checked the following features during
local development.

- Streamlit dashboard
- Inventory editing
- SQLite persistence
- Festival mode
- CSV report download
- Category-wise inventory insights

## 7. Development Decisions

During development, I reviewed the suggested implementation
and made changes based on the practical requirements of
a local shopkeeper.

Some important decisions were:

- Separating shelf stock from reserve stock.
- Keeping inventory updates persistent using SQLite.
- Simplifying the main dashboard to seven columns.
- Allowing multiple products to be updated together.
- Including adjustable festival demand based on the
  conversation with the shopkeeper.
- Preserving the original observations separately from
  subsequent inventory updates.
- Removing additional interface options that complicated
  the daily inventory review process.

## 8. Data and Assumptions

I personally visited the shop, spoke with the shopkeeper
and collected timestamped photographs.

ChatGPT assisted with identifying products from these
photographs and organising the initial CSV records.

The initial visible stock quantities are photograph-based
estimates.

Additional inventory values entered during testing are
separate from the original observations.

Stock targets, demand multipliers and unverified inventory
settings are planning assumptions rather than confirmed
historical sales data.