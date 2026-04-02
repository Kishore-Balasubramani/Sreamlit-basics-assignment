# Sreamlit-basics-assignment

#  Sales Summary Streamlit App

##  Overview

This project is a simple **interactive Streamlit web application** that displays a sales dataset and allows users to filter data by category. It is designed for non-technical users to easily explore and visualize sales information.

---

##  Features

* Displays a **hardcoded sales dataset**
* Allows filtering by **product category** using a sidebar dropdown
* Shows filtered data in a **table format**
* Visualizes sales using a **line chart**

---

##  Technologies Used

* Python
* Streamlit
* Pandas

---

##  Project Structure

```
sales_app.py   # Main Streamlit application
README.md      # Project documentation
```

---

##  How to Run the App

### 1. Install dependencies

```bash
pip install streamlit pandas
```

### 2. Run the app

```bash
streamlit run sales_app.py
```

### 3. Open in browser

The app will automatically open in your default browser.

---

##  Dataset Description

The dataset is **hardcoded** and contains the following columns:

| Column   | Description                  |
| -------- | ---------------------------- |
| Product  | Name of the product          |
| Category | Product category             |
| Sales    | Sales amount (numeric value) |

---

##  Functionality

### Task 1

* Displays title and description
* Creates and shows dataset
* Filters data based on selected category

### Task 2

* Moves filter to **sidebar**
* Displays filtered data
* Adds **line chart** for sales visualization

---

##  Example Categories

* Electronics
* Clothing
* Footwear

---

##  Output

* Filtered table of products
* Sales trend line chart for selected category

---

##  Author

Kishore Balasubramani

---

##  Conclusion

This app demonstrates how to build a simple interactive dashboard using Streamlit, making it easier to share insights with non-technical users.
