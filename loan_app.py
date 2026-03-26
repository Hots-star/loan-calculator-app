import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        principal = float(entry_principal.get())
        rate = float(entry_rate.get()) / 100 / 12
        time = int(entry_time.get()) * 12

        monthly_payment = principal * rate * (1 + rate)**time / ((1 + rate)**time - 1)

        result_label.config(text=f"Monthly Payment: KES {monthly_payment:.2f}")
    except:
        messagebox.showerror("Error", "Please enter valid numbers!")

root = tk.Tk()
root.title("Loan Calculator App")
root.geometry("300x300")
root.configure(bg="#f0f0f0")

tk.Label(root, text="Loan Calculator", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

tk.Label(root, text="Loan Amount", bg="#f0f0f0").pack()
entry_principal = tk.Entry(root)
entry_principal.pack(pady=5)

tk.Label(root, text="Interest Rate (%)", bg="#f0f0f0").pack()
entry_rate = tk.Entry(root)
entry_rate.pack(pady=5)

tk.Label(root, text="Loan Term (Years)", bg="#f0f0f0").pack()
entry_time = tk.Entry(root)
entry_time.pack(pady=5)

tk.Button(root, text="Calculate", bg="#4CAF50", fg="white", command=calculate).pack(pady=15)

result_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f0f0")
result_label.pack()

root.mainloop()