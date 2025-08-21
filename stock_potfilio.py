import tkinter as tk
from tkinter import messagebox, filedialog

# 📌 Hardcoded stock prices
prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130
}

portfolio = {}

# Function to add stock to portfolio
def add_stock():
    stock = stock_entry.get().upper()
    qty = qty_entry.get()

    if stock not in prices:
        messagebox.showerror("Error", f"{stock} not available!\nChoose from: {', '.join(prices.keys())}")
        return
    
    if not qty.isdigit():
        messagebox.showerror("Error", "Quantity must be a number!")
        return

    qty = int(qty)
    portfolio[stock] = portfolio.get(stock, 0) + qty
    
    update_summary()
    stock_entry.delete(0, tk.END)
    qty_entry.delete(0, tk.END)

# Function to update portfolio summary
def update_summary():
    summary_text.delete(1.0, tk.END)
    total = 0
    summary_text.insert(tk.END, "📊 Portfolio Summary:\n\n")
    
    for stock, qty in portfolio.items():
        value = prices[stock] * qty
        summary_text.insert(tk.END, f"{stock} - {qty} shares → ${value}\n")
        total += value
    
    summary_text.insert(tk.END, f"\n💰 Total Investment Value: ${total}")

# Function to save portfolio to file
def save_to_file():
    if not portfolio:
        messagebox.showwarning("Warning", "Portfolio is empty!")
        return
    
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text File", "*.txt")])
    if file_path:
        with open(file_path, "w") as f:
            f.write("📊 Portfolio Summary:\n\n")
            total = 0
            for stock, qty in portfolio.items():
                value = prices[stock] * qty
                f.write(f"{stock} - {qty} shares → ${value}\n")
                total += value
            f.write(f"\n💰 Total Investment Value: ${total}")
        messagebox.showinfo("Success", f"Portfolio saved as {file_path}")

# ----------------- GUI -------------------
root = tk.Tk()
root.title("📊 Stock Portfolio Tracker")
root.geometry("500x500")
root.configure(bg="#1e1e1e")

# Title
title_label = tk.Label(root, text="📊 Stock Portfolio Tracker", font=("Arial", 16, "bold"), bg="#1e1e1e", fg="white")
title_label.pack(pady=10)

# Input frame
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(pady=10)

tk.Label(frame, text="Stock Symbol:", bg="#1e1e1e", fg="white").grid(row=0, column=0, padx=5, pady=5)
stock_entry = tk.Entry(frame)
stock_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame, text="Quantity:", bg="#1e1e1e", fg="white").grid(row=1, column=0, padx=5, pady=5)
qty_entry = tk.Entry(frame)
qty_entry.grid(row=1, column=1, padx=5, pady=5)

# Buttons
add_btn = tk.Button(root, text="➕ Add Stock", command=add_stock, bg="#4CAF50", fg="white", width=15)
add_btn.pack(pady=5)

save_btn = tk.Button(root, text="💾 Save to File", command=save_to_file, bg="#2196F3", fg="white", width=15)
save_btn.pack(pady=5)

# Summary area
summary_text = tk.Text(root, height=15, width=55, bg="#2d2d2d", fg="white", font=("Consolas", 10))
summary_text.pack(pady=10)

root.mainloop()
