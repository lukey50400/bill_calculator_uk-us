import tkinter as tk
import customtkinter as ctk

# Set up the GUI
ctk.set_appearance_mode("dark")
root = ctk.CTk()
root.title("Bill Calculator")
root.geometry("400x600")

try:
    root.iconbitmap("images/callogo.ico")
except:
    pass

# Register validation function
def validate_number(text):
    if text == "":
        return True
    try:
        float(text)
        return True
    except ValueError:
        return False

def validate_integer(text):
    if text == "":
        return True
    try:
        int(text)
        return True
    except ValueError:
        return False

vcmd_float = (root.register(validate_number), '%P')
vcmd_int = (root.register(validate_integer), '%P')

# Variables
country_var = ctk.StringVar(value="UK")
bill_var = ctk.StringVar()
tip_var = ctk.StringVar()
people_var = ctk.StringVar()
result_var = ctk.StringVar(value="Results will appear here")

def calculate():
    try:
        bill = float(bill_var.get()) if bill_var.get() else 0
        people = int(people_var.get()) if people_var.get() else 0
        
        if bill <= 0 or people <= 0:
            result_var.set("Please enter positive numbers")
            return
        
        if country_var.get() == "UK":
            # UK version - add tip if provided
            tip_amount = float(tip_var.get()) if tip_var.get() else 0
            if tip_amount < 0:
                result_var.set("Tip cannot be negative")
                return
            total = bill + tip_amount
            per_person = total / people
            result_var.set(f"Total: £{total:.2f}\nPer person: £{per_person:.2f}")
        else:
            # US version - calculate tip percentage
            tip_percent = float(tip_var.get()) if tip_var.get() else 0
            if tip_percent < 0:
                result_var.set("Tip percentage cannot be negative")
                return
            tip_amount = (tip_percent / 100) * bill
            total = bill + tip_amount
            per_person = total / people
            result_var.set(f"Total: ${total:.2f}\nPer person: ${per_person:.2f}")
    except ValueError:
        result_var.set("Please enter valid numbers")

def update_tip_section(*args):
    # Clear existing tip widgets
    for widget in tip_frame.winfo_children():
        widget.destroy()
    
    if country_var.get() == "UK":
        # UK - Just show tip amount field
        ctk.CTkLabel(tip_frame, text="Tip Amount (optional):").pack(pady=5)
        ctk.CTkEntry(tip_frame, textvariable=tip_var, placeholder_text="Enter tip amount", validate="key", validatecommand=vcmd_float).pack(pady=5)
    else:
        # US - Always show tip percentage
        ctk.CTkLabel(tip_frame, text="Tip %:").pack(pady=5)
        ctk.CTkEntry(tip_frame, textvariable=tip_var, placeholder_text="Enter tip %", validate="key", validatecommand=vcmd_float).pack(pady=5)



# Title
ctk.CTkLabel(root, text="Bill Calculator", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=20)

# Country selection
ctk.CTkLabel(root, text="Country:").pack(pady=5)
country_menu = ctk.CTkOptionMenu(root, values=["UK", "US"], variable=country_var, command=update_tip_section)
country_menu.pack(pady=5)

# Bill amount (numbers only)
ctk.CTkLabel(root, text="Bill Amount:").pack(pady=5)
ctk.CTkEntry(root, textvariable=bill_var, placeholder_text="Enter bill", validate="key", validatecommand=vcmd_float).pack(pady=5)

# Tip section (changes based on country)
tip_frame = ctk.CTkFrame(root)
tip_frame.pack(pady=10)

# Number of people (integers only)
ctk.CTkLabel(root, text="Number of People:").pack(pady=5)
ctk.CTkEntry(root, textvariable=people_var, placeholder_text="Enter people", validate="key", validatecommand=vcmd_int).pack(pady=5)

# Calculate button
ctk.CTkButton(root, text="Calculate", command=calculate, height=40).pack(pady=20)

# Results
ctk.CTkLabel(root, textvariable=result_var, font=ctk.CTkFont(size=14)).pack(pady=10)

# Initialize tip section
country_var.trace('w', update_tip_section)
update_tip_section()

root.mainloop()