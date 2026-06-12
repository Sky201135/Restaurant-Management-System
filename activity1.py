import tkinter as tk
from tkinter import messagebox, ttk


class RestaurantManagementSystem:

    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management System")

        # Menu items with USD prices
        self.menu_items = {
            "FRIES MEAL": 2,
            "LUNCH MEAL": 3,
            "BURGER MEAL": 3,
            "PIZZA MEAL": 4,
            "CHEESE BURGER MEAL": 2.5,
            "DRINKS": 1,
        }

        self.exchange_rate = 82  # USD → BDT

        # Background setup
        self.setup_background(root)

        # Main frame on top of canvas
        frame = ttk.Frame(root, padding=20)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        ttk.Label(
            frame,
            text="Restaurant Management System",
            font=("Arial", 24, "bold"),
        ).grid(row=0, columnspan=3, padx=10, pady=10)

        self.menu_labels = {}
        self.menu_quantities = {}

        # Menu items with entry fields
        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(
                frame,
                text=f"{item} - ${price}",
                font=("Arial", 12),
            )
            label.grid(row=i, column=0, padx=10, pady=5, sticky="w")
            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry

        # Currency dropdown
        self.currency_var = tk.StringVar()
        ttk.Label(frame, text="Currency:", font=("Arial", 12)).grid(
            row=len(self.menu_items) + 1, column=0, padx=10, pady=5, sticky="w"
        )

        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            state="readonly",
            width=18,
            values=["USD", "BDT"],
        )
        currency_dropdown.grid(
            row=len(self.menu_items) + 1, column=1, padx=10, pady=5
        )
        currency_dropdown.current(0)
        self.currency_var.trace_add("write", self.update_prices)

        # Order button
        order_button = ttk.Button(frame, text="Place Order", command=self.place_order)
        order_button.grid(
            row=len(self.menu_items) + 2, columnspan=3, padx=10, pady=10
        )

    def setup_background(self, root):
        bg_width, bg_height = 600, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack(fill="both", expand=True)

        try:
            original_image = tk.PhotoImage(file="background.png")
            # Safe subsample factors
            x_factor = max(1, original_image.width() // bg_width)
            y_factor = max(1, original_image.height() // bg_height)
            resized_image = original_image.subsample(x_factor, y_factor)

            canvas.create_image(0, 0, anchor=tk.NW, image=resized_image)
            canvas.image = resized_image  # keep reference
        except Exception as e:
            print("Background image not found, using plain background:", e)
            canvas.create_rectangle(0, 0, bg_width, bg_height, fill="lightgray")

    def update_prices(self, *args):
        currency = self.currency_var.get()
        symbol = "$" if currency == "USD" else "৳"
        rate = 1 if currency == "USD" else self.exchange_rate

        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item} - {symbol}{price:.2f}")

    def place_order(self):
        total_cost = 0
        order_lines = []
        currency = self.currency_var.get()
        symbol = "$" if currency == "USD" else "৳"
        rate = self.exchange_rate if currency == "BDT" else 1

        for item, quantity_entry in self.menu_quantities.items():
            quantity = quantity_entry.get()
            if quantity.isdigit() and int(quantity) > 0:
                quantity = int(quantity)
                price = self.menu_items[item] * rate
                cost = price * quantity
                total_cost += cost
                order_lines.append(f"{item:<20} x {quantity:<3} = {symbol}{cost:.2f}")

        if total_cost > 0:
            order_summary = "Order Summary:\n\n" + "\n".join(order_lines)
            order_summary += f"\n\nTotal Cost: {symbol}{total_cost:.2f}"
            messagebox.showinfo("Order Placed", order_summary)
        else:
            messagebox.showwarning("No Items", "Please enter quantity for at least one item.")


if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantManagementSystem(root)
    root.mainloop()