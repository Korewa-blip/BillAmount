# Program to calculate customer due amount after paying a bill

total_bill = float(input("Enter the total bill amount: "))
amount_paid = float(input("Enter the amount paid by the customer: "))

due_amount = total_bill - amount_paid

if due_amount > 0:
    print(f"Customer still owes: ${due_amount:.2f}")
elif due_amount < 0:
    print(f"Customer overpaid by: ${-due_amount:.2f}")
else:
    print("Bill is fully paid. No due amount.")
