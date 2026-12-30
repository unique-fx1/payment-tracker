def needs_reminder(bill, today):
	days_left = bill["due_day"] - today
	if bill["paid"]:
		return False
	if 0 <= days_left <= 3:
		return True
	return False

def is_overdue(bill, today):
	days_passed = today - bill["due_day"]
	if bill["paid"]:
		return False
	if days_passed >= 1:
		return True
	return False	

bills = [
	{"name": "Rent", "amount": 1350.00, "due_day": 1, "category": "Housing", "paid": True},
	{"name": "Car payment", "amount": 650.00, "due_day": 20, "category": "Loans", "paid": True},
	{"name": "phone", "amount": 85.00, "due_day": 22, "category": "utilities", "paid": False},

]

for bill in bills:
	if bill["paid"]:
		status = "PAID"

	else:
		staus = "UNPAID"
	print(f"{bill['name']}: ${bill['amount']:.2f} - {status}")


unpaid_total = 0
for bill in bills:
	if not bill["paid"]:
		unpaid_total = unpaid_total + bill["amount"]

print(f"Still to pay this month: ${unpaid_total:.2f}")


today = 25
print(f"\nReminders for day {today}:")
for bill in bills:
	if needs_reminder(bill, today):
		days_left = bill["due_day"] - today
		print(f" REMINDER: {bill['name']} ${bill['amount']:.2f} due in {days_left} days")

print(f"\nOverdue for day{today}:")
for bill in bills:
	if is_overdue(bill, today):
		days_passed = today - bill["due_day"]
		print(f" OVERDUE: {bill['name']} by {days_passed} days")
