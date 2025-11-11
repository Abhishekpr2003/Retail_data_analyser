# 🛍️ Retail Analytics Dashboard (with Dash, Plotly & Pandas)

## 📖 Overview
The **Retail Analytics Dashboard** is an interactive data visualization app built using **Python, Dash, Plotly, and Pandas**.  
It provides insightful analysis of retail data such as **sales, profit, revenue trends, and discount performance** — all within a sleek **glassmorphic dark-themed dashboard**.

This project helps you **track business KPIs**, visualize **trends and customer insights**, and analyze **profitability by category and gender** — all in real time.

---

## ✨ Features
- 📊 **Interactive Dash dashboard** powered by Plotly  
- 💰 Real-time metrics (Sales, Revenue, Profit, Profit Ratio)  
- 🎨 **Modern dark UI** with glassmorphism and hover animations  
- 🧮 Dynamic filters for **category-wise analysis**  
- 📈 Multi-chart layout for holistic business insights  
- 📋 Sortable & searchable **data table**  
- ⚙️ Export & Refresh buttons for quick actions  

---

## 🧠 How It Works
1. Loads and preprocesses your retail dataset (`reatail_dataset.xlsx`)
2. Computes derived metrics like:
   - Total Revenue = Quantity × Price per Unit  
   - Profit Ratio and Profit Margin  
3. Displays KPIs and charts using Dash components (`dcc.Graph`, `dash_table.DataTable`)
4. Provides dropdown filters for interactive analysis
5. All visuals update automatically when filters change

---

## 📊 Dashboard Components

### 1. KPI Cards
- 💰 Total Revenue  
- 📈 Total Sales  
- 💹 Total Profit  
- 🎯 Profit Ratio  

### 2. Visual Charts
| Chart | Description |
|-------|--------------|
| 📦 Revenue by Category | Total revenue by product category |
| ⚖️ Sales vs Profit | Compare sales and profit for each category |
| 📈 Monthly Sales Trend | Line chart showing sales performance over time |
| 🎁 Discount Impact | Scatter plot showing relationship between discount and profit |
| 📊 Profit Distribution | Histogram displaying distribution of profit values |
| 👥 Gender-wise Performance | Bar chart comparing sales and profit by gender |

### 3. Data Table
Interactive data table showing detailed transactions with:
- Filtering  
- Sorting  
- Conditional formatting (highlighting high/low profits)

---

## 🛠 Requirements

Install dependencies listed in your `requirements.txt` file:

```bash
pip install -r requirements.txt
```

Or manually install them:

```bash
pip install pandas numpy matplotlib seaborn plotly dash openpyxl
```

---

## ▶️ How to Run

1. Clone this repository or copy the project folder  
2. Ensure your dataset (`reatail_dataset.xlsx`) is placed in the same directory  
3. Run the app:

```bash
python retail_analyser.py
```

4. Open your browser and go to:  
   👉 **http://127.0.0.1:8050/**

---

## 💡 Customization Tips
- 🖤 Change the color palette → edit `color_discrete_sequence` values  
- 📆 Add more filters (e.g. Region, Year) → update the callback function  
- 📈 Integrate your own dataset by changing the file path in `file_path` variable  

---

## 🖼 UI Design Highlights
- **Dark mode + glass effect** (`rgba` transparency + `backdrop-filter: blur()`)  
- Smooth hover animations on KPI cards and charts  
- Custom scrollbar and dropdown styling using embedded CSS  

---

## 📚 Tech Stack
| Component | Library |
|------------|----------|
| Data Handling | Pandas, NumPy |
| Visualization | Plotly Express, Plotly Graph Objects |
| Dashboard Framework | Dash |
| Styling | HTML, CSS (Glassmorphism) |

---

## 🧑‍💻 Author
**Abhishek P R**  
Creative Data Visualization and Dashboard Developer  
🚀 *"Turning data into interactive insights with Python & Dash!"*

---

## Contact
gmail - abhishekpr811@gmail.com
github - Abhishekpr2003
linkedln - www.linkedin.com/in/abhishek-p-r-57081a228


## 🪄 Example Preview
When you run the app, the dashboard opens in your browser and displays:
- Dynamic KPI cards
- Interactive charts updating in real time
- A beautiful dark-glass UI layout

---

## 📎 Folder Structure
```
Retail_Analyser/
│
├── reatail_dataset.xlsx
├── retail_analyser.py
├── requirements.txt
└── README.md
```

---
