# Session 1: Learning the Basics of Excel

## Session Objective

Develop a foundational understanding of Microsoft Excel and its applications in data management, analysis, and reporting.

## 1. Excel Fundamentals

**What is Excel?** Excel is a digital spreadsheet program that helps you organize information in a grid of rows and columns, do math automatically, and turn numbers into charts. 

- Cells: Individual boxes in the grid where you type text, numbers, or dates.
- Cell references: Addresses that identify cells, such as A1, B3, and C10.
- Rows: Horizontal groups of cells identified by numbers.
- Columns: Vertical groups of cells identified by letters.
- Ranges: Groups of cells, such as B2:B10.

---

## 2. Excel Tables

A structured object that groups related data into rows and columns. Its benefits include:

- Built-in sorting and filtering
- Automatic expansion when adjacent records are added
- Automatic propagation of calculated-column formulas.
- Table-based formulas and charts can expand with new data. PivotTables generally require a refresh.

---

## 3. Excel Functions

Predefined operations used in formulas to perform calculations, evaluate conditions, and retrieve information. Excel formulas begin with an equals sign (`=`).

### SUM

adds numbers, cell references, ranges, and constants together.

**Example:** `=SUM(B2:B10)`

### SUMIF

sums values in a range that meet a single condition.

**Syntax:** `=SUMIF(range, criteria, [sum_range])`

**Example:** `=SUMIF(A2:A10, "Apples", B2:B10)` sums values in B2:B10 where A2:A10 equals "Apples".

### IF

tests a condition and returns one value if it is TRUE and another if it is FALSE

**Syntax:** `=IF(logical_test, value_if_true, [value_if_false])`

**Example:** `=IF(C2>B2, "Over Budget", "Within Budget")` compares actuals (C2) against budget (B2).

### AVERAGE

calculates the arithmetic mean of numbers by adding them up and dividing by the count of numeric values.

**Example:** `=AVERAGE(B2:B10)`

### COUNT

counts how many cells in a range contain numeric values.

**Example:** `=COUNT(A1:A10)`

### COUNTA

counts nonempty cells.

### COUNTIF

counts the number of cells in a range that meet a single condition

**Syntax:** `=COUNTIF(range, criteria)`

**Example:** `=COUNTIF(A2:A10, B1)` counts cells matching the value in cell B1

### XLOOKUP

searches a range or array for a match and returns the corresponding item for a second range.

**Syntax:** `=XLOOKUP(lookup_value, lookup_array, return_array, [if_not_found], [match_mode], [search_mode])`
- lookup_value: The value you want to search for
- lookup_array: the row or column containing the value you are trying to find
- return_array: The row or column containing the data you want returned from the value if it was found
