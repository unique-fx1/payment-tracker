# All my bills:a list of dictionaries
bills = [
	{"name": "Rent", "amount": 1350.00, "due_day": 1, "category": "Housing"}, 
	{"name": "Car payment", "amount": 650.00, "due_day": 20, "category": "loan"},
	{"name": "Phone", "amount": 85.00, "due_day": 22, "category": "utilities"},
	{"name": "Credit Card", "amount": 2000.00, "due_day": 15, "category": "loan"},
	{"name": "Insurance", "amount": 900.00, "due_day": 29, "category": "utilities"},
]

total = 0

for bill in bills:
	print(f"{bill['name']}: ${bill['amount']:.2f}: due on day {bill['due_day']} {bill['category']}")
	total = total + bill["amount"]

	print(f"Monthly total: ${total:.2f}")
