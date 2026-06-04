# 📈 Stock Portfolio Tracker

A simple command-line Python app that calculates the total value of your stock portfolio based on predefined stock prices and your input quantities — then saves the result to a text file.

---

## 🚀 Features

- 📊 Tracks 5 major stocks: **AAPL, TSLA, META, NVDA, MSFT**
- 💬 Interactively prompts you to enter the quantity for each stock
- 🧮 Calculates total investment value automatically
- 💾 Saves the result to `protfolio.txt`

---

## 📁 Project Structure

```
Stock-Portfolio/
├── Stock-protfolio.py   # Main Python script
└── protfolio.txt        # Output file (auto-generated after running)
```

---

## 🛠️ How to Run

### Requirements
- Python 3.x installed

### Steps

1. **Clone or download** this repository
2. Open a terminal in the project folder
3. Run the script:

```bash
python Stock-protfolio.py
```

4. Enter the quantity for each stock when prompted:

```
-------STOCK PROTFOLIO TRACKER-----
ENTER QUANITIY OF AAPL: 10
ENTER QUANITIY OF TSLA: 5
ENTER QUANITIY OF META: 8
ENTER QUANITIY OF NVDA: 20
ENTER QUANITIY OF MSFT: 3
```

5. Output:

```
Total Investment Value: 5550 $
Protfolio saved to protfolio.txt
```

---

## 🧠 How It Works

Stock prices are stored in a dictionary:

```python
stock_prices = {
    "AAPL": 150,
    "TSLA": 200,
    "META": 175,
    "NVDA": 100,
    "MSFT": 400
}
```

The script loops through each stock, asks for a quantity, and multiplies it by the price:

```python
for stock in stock_prices:
    quantity = int(input(f"ENTER QUANITIY OF {stock}:"))
    investment = quantity * stock_prices[stock]
    total_investment += investment
```

The final total is printed and saved to `protfolio.txt`.

---

## ⚙️ Technologies Used

| Technology | Purpose                        |
|------------|--------------------------------|
| Python 3   | Core logic & file handling     |
| Dictionary | Storing stock prices           |
| File I/O   | Saving portfolio to .txt file  |

---

## 📌 Current Stock Prices (Hardcoded)

| Stock | Price (USD) |
|-------|-------------|
| AAPL  | $150        |
| TSLA  | $200        |
| META  | $175        |
| NVDA  | $100        |
| MSFT  | $400        |

> ⚠️ Prices are hardcoded and do not reflect real-time market values. Update the `stock_prices` dictionary manually to change them.

---

## 🔮 Possible Improvements

- Fetch **live stock prices** using an API (e.g. Yahoo Finance, Alpha Vantage)
- Add more stocks dynamically
- Show a **per-stock breakdown** in the output
- Save results in **CSV or JSON** format instead of plain text
- Add a **GUI** using Tkinter or a web interface

---

## 📄 License

This project is open source and free to use for learning purposes.
