# DSA0404 — Fundamentals of Data Science (Slot C)

**Student Name:** AKKISETTY VIVEK  
**Register Number:** 192425260  
**Course:** DSA0404 — Fundamentals of Data Science (Dec to March, Slot C)  
**Experiments Included:** Experiments 1 to 5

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
├── data/
│   └── house_data.csv
├── outputs/
│   ├── exp01_student_scores.txt
│   ├── exp02_average_price.txt
│   ├── exp03_house_price.txt
│   ├── exp04_quarterly_sales.txt
│   └── exp05_fuel_efficiency.txt
└── screenshots/
    ├── exp01_output.png
    ├── exp02_output.png
    ├── exp03_output.png
    ├── exp04_output.png
    └── exp05_output.png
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

---

## Setup & Execution

```bash
pip install -r requirements.txt
python3 exp01_student_scores.py
python3 exp02_average_price.py
python3 exp03_house_price.py
python3 exp04_quarterly_sales.py
python3 exp05_fuel_efficiency.py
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
