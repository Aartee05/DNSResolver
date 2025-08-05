import socket
import tkinter as tk
from tkinter import ttk

# Function to resolve DNS
def resolve_dns():
    domain = domain_entry.get()
    try:
        ip = socket.gethostbyname(domain)
        result_var.set(ip)
    except socket.gaierror:
        result_var.set("❌ Invalid domain")

# Main window
app = tk.Tk()
app.title("DNS Resolver Tool")
app.geometry("500x200")
app.resizable(False, False)

# Style setup
style = ttk.Style()
style.theme_use('clam')
style.configure('TLabel', font=('Arial', 11))
style.configure('TButton', font=('Arial', 11))

# Frame for layout
frame = ttk.Frame(app, padding=20)
frame.pack(fill='both', expand=True)

# Labels and Entries in grid
ttk.Label(frame, text="Enter Domain Name:").grid(row=0, column=0, padx=10, pady=10, sticky='w')
domain_entry = ttk.Entry(frame, width=30)
domain_entry.grid(row=0, column=1, padx=10, pady=10)

ttk.Label(frame, text="IP Address:").grid(row=1, column=0, padx=10, pady=10, sticky='w')
result_var = tk.StringVar()
result_entry = ttk.Entry(frame, textvariable=result_var, width=30, state='readonly')
result_entry.grid(row=1, column=1, padx=10, pady=10)

# Button in the center below
resolve_button = ttk.Button(frame, text="Get IP Address", command=resolve_dns)
resolve_button.grid(row=2, column=0, columnspan=2, pady=15)

# Run the GUI loop
app.mainloop()
