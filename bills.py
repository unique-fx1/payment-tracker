# All my bills:a list of dictionaries
bills = [
	{"name": "Rent", "amount": 1350.00, "due_day": 1}, 
	{"name": "Car payment", "amount": 650.00, "due_day": 20},
	{"name": "Phone", "amount": 85.00, "due_day": 22},
]

total = 0

for bill in bills:
	print(f"{bill['name']}: ${bill['amount']:.2f}: due on day {bill['due_day']}")
	total = total + bill["amount"]

	print(f"Monthly total: ${total:.2f}")
