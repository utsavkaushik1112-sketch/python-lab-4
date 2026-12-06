# Python Lab 4 Solutions

## 1. FPL19: NumPy Array Analyzer (`fpl19_numpy_analyzer.py`)

### Sample 1 (Standard positive integers)
**Input:**
```text
6
10 20 30 40 50 60
```
**Output:**
```text
Maximum: 60
Minimum: 10
Mean: 35.00
Odd-index elements: [20, 40, 60]
Array after adding 5: [15, 25, 35, 45, 55, 65]
```

### Sample 2 (Containing negative numbers and zero)
**Input:**
```text
5
-10 0 5 -20 15
```
**Output:**
```text
Maximum: 15
Minimum: -20
Mean: -2.00
Odd-index elements: [0, -20]
Array after adding 5: [-5, 5, 10, -15, 20]
```

### Sample 3 (Minimum size n = 2)
**Input:**
```text
2
7 8
```
**Output:**
```text
Maximum: 8
Minimum: 7
Mean: 7.50
Odd-index elements: [8]
Array after adding 5: [12, 13]
```

---

## 2. FPL20: Pandas Filtering and Sorting (`fpl20_pandas_filtering.py`)

### Sample 1 (Eligible students)
**Input:**
```text
4
Alice 85 90
Bob 55 80
Charlie 72 75
David 90 60
```
**Output:**
```text
Eligible Students:
Alice 85 90
Charlie 72 75
Total Eligible Count: 2
```

### Sample 2 (No eligible students)
**Input:**
```text
3
Eve 50 90
Frank 80 70
Grace 59 74
```
**Output:**
```text
No Eligible Students
```

### Sample 3 (Tied marks sorted alphabetically)
**Input:**
```text
4
Zara 80 85
Liam 80 90
Noah 95 80
Emma 80 78
```
**Output:**
```text
Eligible Students:
Noah 95 80
Emma 80 78
Liam 80 90
Zara 80 85
Total Eligible Count: 4
```

---

## 3. FPL21: Missing-Value Cleaning and Group Summary (`fpl21_missing_value_cleaning.py`)

### Sample 1 (Multiple categories with missing values)
**Input:**
```text
5
Electronics 100
Books 40
Electronics NA
Books 60
Electronics 200
```
**Output:**
```text
Missing values filled: 1
Category Averages:
Books: 50.00
Electronics: 150.00
```

### Sample 2 (No missing values)
**Input:**
```text
3
Food 25
Clothing 75
Food 35
```
**Output:**
```text
Missing values filled: 0
Category Averages:
Clothing: 75.00
Food: 30.00
```

### Sample 3 (Multiple missing values across categories)
**Input:**
```text
6
A 10
A NA
B 30
B NA
B 50
A 20
```
**Output:**
```text
Missing values filled: 2
Category Averages:
A: 15.00
B: 40.00
```
