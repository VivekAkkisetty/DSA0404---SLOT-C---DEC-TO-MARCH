# DSA0404 — Fundamentals of Data Science (Slot C)

**Student Name:** AKKISETTY VIVEK  
**Register Number:** 192425260  
**Course:** DSA0404 — Fundamentals of Data Science (Dec to March, Slot C)  
**Experiments Included:** Experiments 1 to 9

---

## Repository Structure

```text
DSA0404---SLOT-C---DEC-TO-MARCH/
├── README.md
├── requirements.txt
├── exp01_student_scores.py
├── exp02_average_price.py
├── exp03_house_price.py
├── exp04_quarterly_sales.py
├── exp05_fuel_efficiency.py
├── exp06_grocery_bill.py
├── exp07_order_analysis.py
├── exp08_top_products.py
├── exp09_property_analysis.py
├── data/
│   └── house_data.csv
├── outputs/
│   ├── exp01_student_scores.txt
│   ├── exp02_average_price.txt
│   ├── exp03_house_price.txt
│   ├── exp04_quarterly_sales.txt
│   ├── exp05_fuel_efficiency.txt
│   ├── exp06_grocery_bill.txt
│   ├── exp07_order_analysis.txt
│   ├── exp08_top_products.txt
│   └── exp09_property_analysis.txt
└── screenshots/
    ├── exp01_output.png
    ├── exp02_output.png
    ├── exp03_output.png
    ├── exp04_output.png
    ├── exp05_output.png
    ├── exp06_output.png
    ├── exp07_output.png
    ├── exp08_output.png
    └── exp09_output.png
```

---

## Repository Contents

| Exp. No. | Title | Source File | Dataset | Output File | Screenshot |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | Average score per subject | [exp01_student_scores.py](exp01_student_scores.py) | Built-in NumPy array | [outputs/exp01_student_scores.txt](outputs/exp01_student_scores.txt) | [exp01_output.png](screenshots/exp01_output.png) |
| 2 | Average price of products sold | [exp02_average_price.py](exp02_average_price.py) | Built-in NumPy array | [outputs/exp02_average_price.txt](outputs/exp02_average_price.txt) | [exp02_output.png](screenshots/exp02_output.png) |
| 3 | Average price of houses with more than four bedrooms | [exp03_house_price.py](exp03_house_price.py) | [data/house_data.csv](data/house_data.csv) | [outputs/exp03_house_price.txt](outputs/exp03_house_price.txt) | [exp03_output.png](screenshots/exp03_output.png) |
| 4 | Total sales and percentage increase | [exp04_quarterly_sales.py](exp04_quarterly_sales.py) | Built-in NumPy array | [outputs/exp04_quarterly_sales.txt](outputs/exp04_quarterly_sales.txt) | [exp04_output.png](screenshots/exp04_output.png) |
| 5 | Average fuel efficiency and improvement | [exp05_fuel_efficiency.py](exp05_fuel_efficiency.py) | Built-in NumPy array | [outputs/exp05_fuel_efficiency.txt](outputs/exp05_fuel_efficiency.txt) | [exp05_output.png](screenshots/exp05_output.png) |
| 6 | Grocery bill with discount and tax | [exp06_grocery_bill.py](exp06_grocery_bill.py) | Built-in lists | [outputs/exp06_grocery_bill.txt](outputs/exp06_grocery_bill.txt) | [exp06_output.png](screenshots/exp06_output.png) |
| 7 | Customer order analysis | [exp07_order_analysis.py](exp07_order_analysis.py) | Built-in DataFrame | [outputs/exp07_order_analysis.txt](outputs/exp07_order_analysis.txt) | [exp07_output.png](screenshots/exp07_output.png) |
| 8 | Top 5 most sold products | [exp08_top_products.py](exp08_top_products.py) | Built-in DataFrame | [outputs/exp08_top_products.txt](outputs/exp08_top_products.txt) | [exp08_output.png](screenshots/exp08_output.png) |
| 9 | Property data analysis | [exp09_property_analysis.py](exp09_property_analysis.py) | Built-in DataFrame | [outputs/exp09_property_analysis.txt](outputs/exp09_property_analysis.txt) | [exp09_output.png](screenshots/exp09_output.png) |

---

## Setup & Execution

```bash
pip install -r requirements.txt
python3 exp01_student_scores.py
python3 exp02_average_price.py
python3 exp03_house_price.py
python3 exp04_quarterly_sales.py
python3 exp05_fuel_efficiency.py
python3 exp06_grocery_bill.py
python3 exp07_order_analysis.py
python3 exp08_top_products.py
python3 exp09_property_analysis.py
```

---

## Experiment 1: Average Score per Subject

- **File:** `exp01_student_scores.py`
- **Aim:** Compute the average score for each subject across multiple students using NumPy and identify the subject with the highest average score.
- **Input Data (4 students × 4 subjects):**

| Student | Math | Science | English | History |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 85 | 90 | 78 | 88 |
| 2 | 70 | 95 | 80 | 75 |
| 3 | 92 | 89 | 84 | 79 |
| 4 | 65 | 76 | 91 | 82 |

- **Run Command:**
  ```bash
  python3 exp01_student_scores.py
  ```

- **Structured Output:**

| Subject | Average Score |
| :--- | :---: |
| Math | 78.00 |
| Science | **87.50** |
| English | 83.25 |
| History | 81.00 |

- **Console Output:**
  ```text
  Experiment 1: Average score per subject
  AKKISETTY VIVEK - 192425260
  -------------------------------------------------------
  Math    : 78.00
  Science : 87.50
  English : 83.25
  History : 81.00
  Highest average subject: Science
  ```

- **Output Screenshot:**

![Experiment 1 Output](screenshots/exp01_output.png)

- **Result:** The average score per subject was calculated successfully. **Science** achieved the highest average score (**87.50**).

---

## Experiment 2: Average Price of Products Sold

- **File:** `exp02_average_price.py`
- **Aim:** Calculate the average sale price of each product (row-wise mean) and the overall average price across all sales using NumPy.
- **Input Data (3 products × 3 sales entries):**

| Product | Sale 1 | Sale 2 | Sale 3 |
| :---: | :---: | :---: | :---: |
| Product 1 | 120 | 135 | 128 |
| Product 2 | 250 | 240 | 260 |
| Product 3 | 90 | 95 | 100 |

- **Run Command:**
  ```bash
  python3 exp02_average_price.py
  ```

- **Structured Output:**

| Metric | Value |
| :--- | :---: |
| Product 1 Average Price | 127.67 |
| Product 2 Average Price | 250.00 |
| Product 3 Average Price | 95.00 |
| **Overall Average Price** | **157.56** |

- **Console Output:**
  ```text
  Experiment 2: Average price of products sold
  AKKISETTY VIVEK - 192425260
  -------------------------------------------------------
  [[120 135 128]
   [250 240 260]
   [ 90  95 100]]
  Average price of each product: [127.67 250.    95.  ]
  Overall average price: 157.56
  ```

- **Output Screenshot:**

![Experiment 2 Output](screenshots/exp02_output.png)

- **Result:** Row-wise averages (`[127.67, 250.00, 95.00]`) and the overall average price (**157.56**) were computed accurately.

---

## Experiment 3: Average Price of Houses with More Than Four Bedrooms

- **File:** `exp03_house_price.py`
- **Dataset:** `data/house_data.csv` (30 house records with columns: `bedrooms`, `sqft`, `price`)
- **Aim:** Load house data from a CSV file using NumPy, filter houses with more than 4 bedrooms (`bedrooms > 4`), and compute their average sale price.
- **Run Command:**
  ```bash
  python3 exp03_house_price.py
python3 exp04_quarterly_sales.py
python3 exp05_fuel_efficiency.py
python3 exp06_grocery_bill.py
python3 exp07_order_analysis.py
python3 exp08_top_products.py
python3 exp09_property_analysis.py
  ```

- **Structured Output:**

| Metric | Value |
| :--- | :---: |
| Total Houses | 30 |
| Houses with > 4 Bedrooms | 18 |
| **Average Sale Price (> 4 Bedrooms)** | **362223.5** |

- **Console Output:**
  ```text
  Experiment 3: Average price of houses with more than four bedrooms
  AKKISETTY VIVEK - 192425260
  -------------------------------------------------------
  Total houses: 30
  Houses with more than 4 bedrooms: 18
  Their average sale price: 362223.5
  ```

- **Output Screenshot:**

![Experiment 3 Output](screenshots/exp03_output.png)

- **Result:** Out of **30** total houses, **18** have more than 4 bedrooms, with an average sale price of **362223.5**.

---

## Experiment 4: Total Sales and Percentage Increase

- **File:** `exp04_quarterly_sales.py`
- **Aim:** Calculate the total annual sales across four quarters using NumPy and compute the percentage increase from Q1 to Q4.
- **Input Data (Quarterly Sales):**

| Quarter | Q1 | Q2 | Q3 | Q4 |
| :--- | :---: | :---: | :---: | :---: |
| Sales | 150000 | 175000 | 190000 | 225000 |

- **Run Command:**
  ```bash
  python3 exp04_quarterly_sales.py
  ```

- **Structured Output:**

| Metric | Value |
| :--- | :---: |
| Total Sales for the Year | **740000** |
| Increase from Q1 to Q4 | **50.00%** |

- **Console Output:**
  ```text
  Experiment 4: Total sales and percentage increase
  AKKISETTY VIVEK - 192425260
  -------------------------------------------------------
  Quarterly sales: [150000 175000 190000 225000]
  Total sales for the year: 740000
  Increase from Q1 to Q4: 50.00%
  ```

- **Output Screenshot:**

![Experiment 4 Output](screenshots/exp04_output.png)

- **Result:** Total sales for the year amounted to **740000**, representing a **50.00%** increase from Q1 (`150000`) to Q4 (`225000`).

---

## Experiment 5: Average Fuel Efficiency and Improvement

- **File:** `exp05_fuel_efficiency.py`
- **Aim:** Compute the average fuel efficiency across five car models (in mpg) using NumPy and calculate the percentage improvement between two selected models (defaults: Model 1 to Model 4).
- **Input Data (Fuel Efficiency in mpg):**

| Car Model | Model 1 | Model 2 | Model 3 | Model 4 | Model 5 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Efficiency (mpg) | 25 | 30 | 28 | 35 | 40 |

- **Run Command:**
  ```bash
  python3 exp05_fuel_efficiency.py
python3 exp06_grocery_bill.py
python3 exp07_order_analysis.py
python3 exp08_top_products.py
python3 exp09_property_analysis.py
  ```
  *(Press Enter at both prompts to use the default values: old model `1`, new model `4`.)*

- **Structured Output:**

| Metric | Value |
| :--- | :---: |
| Average Fuel Efficiency | **31.6 mpg** |
| Old Model Selected (Default) | Model 1 (25 mpg) |
| New Model Selected (Default) | Model 4 (35 mpg) |
| **Improvement (Model 1 → Model 4)** | **40.00%** |

- **Console Output:**
  ```text
  Experiment 5: Average fuel efficiency and improvement
  AKKISETTY VIVEK - 192425260
  -------------------------------------------------------
  Fuel efficiency of models: [25 30 28 35 40]
  Average: 31.6 mpg
  Old car model number (1-5) [1]: 
  New car model number (1-5) [4]: 
  Improvement from model 1 to model 4: 40.00%
  ```

- **Output Screenshot:**

![Experiment 5 Output](screenshots/exp05_output.png)

- **Result:** The average fuel efficiency is **31.6 mpg**, and upgrading from **Model 1** (`25 mpg`) to **Model 4** (`35 mpg`) yields a **40.00%** improvement.

---

## Experiment 6: Grocery Bill with Discount and Tax

- **File:** `exp06_grocery_bill.py`
- **Aim:** Compute a grocery bill subtotal from item prices and quantities, apply a discount percentage, and calculate the final payable total after tax.
- **Input Data:**

| Item | Unit Price | Quantity | Line Total |
| :--- | :---: | :---: | :---: |
| Item 1 | 40.0 | 2 | 80.0 |
| Item 2 | 25.0 | 4 | 100.0 |
| Item 3 | 120.0 | 1 | 120.0 |

- **Run Command:**
  ```bash
  python3 exp06_grocery_bill.py
  ```
  *(Press Enter at both prompts to use the defaults: Discount `10%`, Tax `5%`.)*

- **Structured Output:**

| Metric | Value |
| :--- | :---: |
| Subtotal | 300.0 |
| After Discount (10%) | 270.0 |
| **Total with Tax (5%)** | **283.5** |

- **Console Output:**
  ```text
  Experiment 6: Grocery bill with discount and tax
  AKKISETTY VIVEK - 192425260
  -------------------------------------------------------
  Discount % [10]: 
  Tax % [5]: 
  Subtotal       : 300.0
  After discount : 270.0
  Total with tax : 283.5
  ```

- **Output Screenshot:**

![Experiment 6 Output](screenshots/exp06_output.png)

- **Result:** From a subtotal of **300.0**, applying a **10%** discount brings it to **270.0**, and adding **5%** tax produces a final total of **283.5**.

---

## Experiment 7: Customer Order Analysis

- **File:** `exp07_order_analysis.py`
- **Aim:** Analyze customer order records using a Pandas DataFrame to compute orders per customer, average quantity per product, and the earliest/latest order dates.
- **Input Data (6 orders):**

| customer_id | order_date | product_name | order_quantity |
| :---: | :---: | :--- | :---: |
| 1 | 2026-01-05 | Pen | 5 |
| 2 | 2026-01-08 | Book | 2 |
| 1 | 2026-02-10 | Pen | 3 |
| 3 | 2026-02-15 | Bag | 1 |
| 2 | 2026-03-01 | Book | 4 |
| 1 | 2026-03-20 | Bag | 2 |

- **Run Command:**
  ```bash
  python3 exp07_order_analysis.py
python3 exp08_top_products.py
python3 exp09_property_analysis.py
  ```

- **Structured Output:**

| Analysis | Result |
| :--- | :--- |
| Orders per Customer | Customer 1: **3**, Customer 2: **2**, Customer 3: **1** |
| Avg. Quantity per Product | Bag: **1.5**, Book: **3.0**, Pen: **4.0** |
| Earliest Order Date | **2026-01-05** |
| Latest Order Date | **2026-03-20** |

- **Console Output:**
  ```text
  Experiment 7: Customer order analysis
  AKKISETTY VIVEK - 192425260
  -------------------------------------------------------
     customer_id order_date product_name  order_quantity
  0            1 2026-01-05          Pen               5
  1            2 2026-01-08         Book               2
  2            1 2026-02-10          Pen               3
  3            3 2026-02-15          Bag               1
  4            2 2026-03-01         Book               4
  5            1 2026-03-20          Bag               2

  Orders per customer:
   customer_id
  1    3
  2    2
  3    1
  dtype: int64

  Average quantity per product:
   product_name
  Bag     1.5
  Book    3.0
  Pen     4.0
  Name: order_quantity, dtype: float64

  Earliest order: 2026-01-05
  Latest order  : 2026-03-20
  ```

- **Output Screenshot:**

![Experiment 7 Output](screenshots/exp07_output.png)

- **Result:** Customer **1** placed the most orders (**3**), **Pen** had the highest average quantity per order (**4.0**), and orders spanned from **2026-01-05** to **2026-03-20**.

---

## Experiment 8: Top 5 Most Sold Products

- **File:** `exp08_top_products.py`
- **Aim:** Aggregate monthly product sales using Pandas `groupby`, sort in descending order, and identify the top 5 most sold products.
- **Run Command:**
  ```bash
  python3 exp08_top_products.py
  ```

- **Structured Output:**

| Rank | Product | Total Quantity Sold |
| :---: | :--- | :---: |
| 1 | **USB** | **42** |
| 2 | Mouse | 25 |
| 3 | Keyboard | 8 |
| 4 | Headset | 6 |
| 5 | Laptop | 5 |

- **Console Output:**
  ```text
  Experiment 8: Top 5 most sold products
  AKKISETTY VIVEK - 192425260
  -------------------------------------------------------
  Top 5 products sold in the past month:
  product
  USB         42
  Mouse       25
  Keyboard     8
  Headset      6
  Laptop       5
  Name: quantity, dtype: int64
  ```

- **Output Screenshot:**

![Experiment 8 Output](screenshots/exp08_output.png)

- **Result:** **USB** was the top-selling product (**42** units), followed by **Mouse** (**25**), **Keyboard** (**8**), **Headset** (**6**), and **Laptop** (**5**).

---

## Experiment 9: Property Data Analysis

- **File:** `exp09_property_analysis.py`
- **Aim:** Analyze property listings in a Pandas DataFrame to find average listing price per location, count properties with more than 4 bedrooms, and identify the largest property by area.
- **Input Data (6 properties):**

| property_id | location | bedrooms | area_sqft | listing_price |
| :---: | :--- | :---: | :---: | :---: |
| 101 | Chennai | 3 | 1200 | 6500000 |
| 102 | Bangalore | 5 | 2800 | 18000000 |
| 103 | Chennai | 6 | 3500 | 22000000 |
| 104 | Hyderabad | 2 | 900 | 4000000 |
| 105 | Bangalore | 4 | 1800 | 11000000 |
| 106 | Hyderabad | 5 | 2600 | 14000000 |

- **Run Command:**
  ```bash
  python3 exp09_property_analysis.py
  ```

- **Structured Output:**

| Analysis | Result |
| :--- | :--- |
| Avg. Listing Price — Bangalore | **14500000.0** |
| Avg. Listing Price — Chennai | **14250000.0** |
| Avg. Listing Price — Hyderabad | **9000000.0** |
| Properties with > 4 Bedrooms | **3** |
| Largest Property | ID **103** — Chennai, 6 bedrooms, **3500 sqft**, **22000000** |

- **Console Output:**
  ```text
  Experiment 9: Property data analysis
  AKKISETTY VIVEK - 192425260
  -------------------------------------------------------
     property_id   location  bedrooms  area_sqft  listing_price
  0          101    Chennai         3       1200        6500000
  1          102  Bangalore         5       2800       18000000
  2          103    Chennai         6       3500       22000000
  3          104  Hyderabad         2        900        4000000
  4          105  Bangalore         4       1800       11000000
  5          106  Hyderabad         5       2600       14000000

  Average price per location:
   location
  Bangalore    14500000.0
  Chennai      14250000.0
  Hyderabad     9000000.0
  Name: listing_price, dtype: float64

  Properties with more than 4 bedrooms: 3

  Largest property:
   property_id           103
  location          Chennai
  bedrooms                6
  area_sqft            3500
  listing_price    22000000
  Name: 2, dtype: object
  ```

- **Output Screenshot:**

![Experiment 9 Output](screenshots/exp09_output.png)

- **Result:** **Bangalore** has the highest average listing price (**14500000.0**), **3** properties have more than 4 bedrooms, and the largest property is ID **103** in **Chennai** (**3500 sqft**, **22000000**).
