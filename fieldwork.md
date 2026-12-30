# StockMate – Fieldwork

## 1. Shop Visit Details

| Details | Information |
|---|---|
| Shop Name | Aai Bakery & General Stores |
| Location | Kokan Nagar, Bhandup West, Mumbai |
| Date of Visit | 28 December 2026 |
| Visit Duration | 24 minutes |
| Shopkeeper | Mr. Narendra Singh |
| Role | Shopkeeper |
| Operating Hours | 7 AM to 11 PM |

## 2. Why I Selected This Shop

Aai Bakery & General Stores is a neighbourhood shop located
within walking distance of my home.

I have been purchasing daily essentials from this shop for
more than 10 years.

Over the years, I have noticed that the shop keeps a wide
variety of products and makes an effort to arrange items
when customers request something that is unavailable.

I wanted to understand how the shopkeeper manages inventory,
maintains product availability and handles changes in
customer demand throughout the day.

## 3. How I Collected the Data

I visited the shop and spoke directly with Mr. Narendra Singh
about his daily operations and restocking process.

During the visit, I observed the front counter, packaged
snacks, chocolates, refrigerated beverages and dairy products.

I also collected timestamped photographs of different sections
of the shop.

After the visit, I organised product observations into a CSV
file using the photographs as references.

ChatGPT assisted with identifying products from the photographs
and organising the initial records.

The quantities recorded in the CSV are estimates of visible
stock. Products placed behind other items and additional
stock in storage could not be completely counted from the
photographs.

I did not have access to historical sales records, supplier
invoices or complete inventory records.

The original observations are available in [data.csv](data.csv).

## 4. Products Available at the Shop

During my visit, I observed and discussed the availability
of several types of products.

| Category | Examples |
|---|---|
| Dairy | Milk, butter, cheese and paneer |
| Snacks | Chips, wafers and packaged snacks |
| Bakery | Biscuits and toast |
| Chocolates | Chocolate bars and gift packs |
| Beverages | Cold drinks, flavoured milk and bottled water |
| Seasonal Products | Sweets and festival gift packs |

The application dataset focuses on 20 product entries across
four categories.

## 5. Conversation With the Shopkeeper

I discussed the following points with Mr. Narendra Singh
during the visit.

The observations below are summaries of our conversation
in my own words.

### Daily Stock Requirements

Milk is one of the regularly required products and is
replenished daily.

Other products have different demand patterns depending
on customer requirements.

The shopkeeper considers the available quantity and expected
demand before ordering additional products.

### Same-Day Replenishment

The shop has established relationships with nearby wholesalers.

If the shopkeeper notices during the afternoon that a product
may run out before the evening, he can contact a supplier
and arrange additional stock.

This helps the shop continue serving customers throughout
the day.

### Festival Demand

During festivals, the shop keeps additional varieties of
sweets and chocolates.

Examples include:

- Rabdi
- Gulab jamun
- Larger chocolate gift packs
- Family celebration packs

The shopkeeper adjusts the available products according
to expected customer demand.

### Slow-Moving Products and Expiry

Some products sell quickly, while others remain in stock
for longer periods.

The shopkeeper explained that product freshness and valid
expiry dates are important.

Depending on the supplier arrangement, certain slow-moving
products may be returned.

This influenced my decision to include expiry monitoring
and supplier return reminders in the application.

### Customer Service and Trust

One thing I have personally experienced as a regular customer
is the effort the shopkeeper makes to arrange requested products.

When something is unavailable, he tries to arrange it through
his local supplier network.

Maintaining fresh products, providing friendly service and
ensuring regular availability help the shop retain customers.

## 6. What Surprised Me

Before visiting the shop for this assignment, I assumed that
restocking required orders to be placed several days in advance.

I was surprised to learn that the shopkeeper could contact
nearby wholesalers and arrange certain products on the same day.

For example, if he notices in the afternoon that stock may
be insufficient for evening customers, he can contact a
supplier directly.

This changed my understanding of how a neighbourhood shop
manages inventory.

A quick review of available quantities can support the
shopkeeper's existing decision-making process.

## 7. How the Observations Influenced StockMate

| Field Observation | Feature Implemented |
|---|---|
| Milk requires regular replenishment | Configurable stock targets |
| Products have different demand patterns | Demand levels |
| Stock may be available in storage | Reserve stock management |
| Festival demand increases | Festival mode |
| Product freshness is important | Expiry monitoring |
| Selected products may be returned | Supplier return reminders |
| Additional stock can be arranged quickly | Purchase list |
| Several products require updates | Bulk inventory editing |

## 8. Dataset Collection and Limitations

The initial dataset contains the following information.

- Product ID
- Product name
- Category
- Estimated visible stock
- Unit of measurement
- Observation date
- Source photograph

Each record includes a photograph reference so that the
observation can be traced back to the shop visit.

The dataset has the following limitations.

- Some products were partially hidden.
- Complete reserve stock could not be confirmed.
- Exact sales quantities were unavailable.
- Expiry dates were not verified for every product.
- Historical festival sales data was unavailable.

Additional stock quantities and demand settings entered
during application testing are stored separately from the
initial CSV observations.

These additional values are used to evaluate application
behaviour under different inventory conditions.

## 9. Photographic Evidence

The following photographs were collected during the shop
visit on 28 December 2026.

### Shop Front

![Shop Front](photos/shopfront.jpg)

### Inside the Shop

![Inside the Shop](photos/shopfrontinside.jpg)

### Front Counter

![Front Counter](photos/frontcounter.jpg)

### Dairy Products

![Dairy Products](photos/dairystock.jpg)

### Refrigerator and Beverages

![Refrigerator](photos/refrigerator.jpg)

### Chocolate Section

![Chocolate Section](photos/chocolates.jpg)

## 10. Key Takeaway

The visit helped me understand how a local shop manages
inventory through regular observation, supplier relationships
and familiarity with customer requirements.

I learned that product availability and customer trust are
closely connected.

These observations influenced the development of StockMate
as a practical inventory planning tool for everyday use.