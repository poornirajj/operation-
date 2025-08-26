import os

INVOICE_DIR = "invoices"

def ensure_dir():
    if not os.path.exists(INVOICE_DIR):
        os.makedirs(INVOICE_DIR)

def generate_invoice(invoice_id, customer_name, order_items):
    ensure_dir()
    filename = os.path.join(INVOICE_DIR, f"invoice_{invoice_id}.txt")
    total = sum(item['price'] * item['quantity'] for item in order_items)

    with open(filename, "w") as f:
        f.write(f"Invoice ID: {invoice_id}\n")
        f.write(f"Customer: {customer_name}\n")
        f.write("-" * 30 + "\n")
        f.write(f"{'Item':20} {'Qty':>5} {'Price':>10}\n")
        f.write("-" * 30 + "\n")
        for item in order_items:
            f.write(f"{item['name']:20} {item['quantity']:>5} {item['price'] * item['quantity']:>10.2f}\n")
        f.write("-" * 30 + "\n")
        f.write(f"{'Total':>27}: {total:.2f}\n")
    print(f"Invoice saved as {filename}")

# Example usage
if __name__ == "__main__":
    invoice_id = input("Enter invoice ID: ").strip()
    customer_name = input("Enter customer name: ").strip()
    
    order_items = []
    while True:
        item_name = input("Enter item name (or press Enter to finish): ").strip()
        if not item_name:
            break
        try:
            quantity = int(input("Enter quantity: "))
            price = float(input("Enter price per item: "))
        except ValueError:
            print("Invalid input. Please enter numeric values for quantity and price.")
            continue
        order_items.append({"name": item_name, "quantity": quantity, "price": price})

    if order_items:
        generate_invoice(invoice_id, customer_name, order_items)
    else:
        print("No items entered. Invoice not generated.")
