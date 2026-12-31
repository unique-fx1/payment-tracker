import json
import os


FILE = "bills.json"


def load_bills():
	if not os.path.exists(FILE):
		return[]
	with open(FILE, "r") as f:
		return json.load(f)

def save_bills(bills):
	with open(FILE, "w") as f:
		json.dump(bills, f, indent=4)


def add_bill(bills):
	name = input("Bill name: ")
	try:
		amount = float(input("amount: "))
	except ValueError:
		print("amount must be a number, like 650 or 85.50")
		return
	try:
		due_day = int(input("Due day (1-31): "))
	except ValueError:
		print("Due day must be a whole number")
		return	
	category = input ("category: ")
	bills.append ({
		"name": name,
		"amount": amount,
		"due_day": due_day,
		"category": category,
		"paid": False,
	})
	save_bills(bills)
	print(f"Saved {name}.")
	

def show_bills(bills):
	if len(bills) == 0:
		print("No bills yet.")
		return
	total = 0
	for bill in bills:
		print(f"{bill['name']} ({bill['category']}): ${bill['amount']:.2f} due on day {bill['due_day']}")
		total = total + bill["amount"]
	print(f"Monthly total: ${total:.2f}")


bills = load_bills()
add_bill(bills)
show_bills(bills)
