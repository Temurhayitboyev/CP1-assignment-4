stock = {"racket": 5, "gloves": 6, "cap": 8, "bottle": 4}
def read_amount(text):
    text=text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount=int(text)
    if amount<1 or amount>6:
        raise ValueError("amount must be from 1 to 6")
    return amount


def sell(stock, product, amount):
    left=stock[product]
    if amount>left:
        raise ValueError(f"only {left} left")
    stock[product]=left-amount

def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'product: amount'")
    
    product = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, product, amount)
    
    return product, amount
sold={}
accepted=0
rejected=0

while True:
    sale=input("Enter a sale:")
    if sale.strip().lower() == "done":
        break
    try:
        product, amount = handle_line(stock, sale)
        sold[product] = sold.get(product, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        product_name = str(error).strip("'")
        print(f"{sale} -> unknown product '{product_name}'")

print(f"\nAccepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for prod, qty in sold.items():
        print(f"- {prod}: {qty}")

if sold:
    best_seller = max(sold, key=sold.get)
    print(f"Best seller: {best_seller}")
else:
    print("Best seller: none")

out_of_stock = [prod for prod, qty in stock.items() if qty == 0]
if not out_of_stock:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")







