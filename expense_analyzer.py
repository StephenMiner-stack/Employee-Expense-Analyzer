#expense_analyzer.py
#Employee Expense Analyzer

# Step 1: Store Expense Data
expenses = [
    {
     "id":101,
     "employee": "Alex Johnson",
     "category": "Travel",
     "amount": 427.50
    },
    {
     "id": 102,
     "employee":"Sarah Martinez",
     "category": "Meals",
     "amount": 63.25
    },
    {
    "id":103, 
    "employee":"Michael Chen",
    "category":"Software",
    "amount": 842.99
    },
    {
    "id":104,
    "employee": "Jessica Williams",
    "category": "Office Supplies",
    "amount": 118.40
    },
    {
    "id":105,
    "employee": "David Thompson",
    "category": "Travel",
    "amount": 1275.00
    },
    {
    "id":106,
    "employee": "Emily Rodriguez",
    "category": "Training",
    "amount": 289.75
    },
    {
    "id":107,
    "employee":"Daniel Brown",
    "category": "Meals",
    "amount": 146.80
    },
    {
  "id":108,
 "employee":"Olivia Patel",
 "category": "Software",
 "amount": 374.50
   },
   {
 "id":109,
 "employee": "James Wilson",
 "category": "Office Supplies",
 "amount": 52.99
 },
 {
 "id":110,
 "employee": "Sophia Davis",
 "category": "Travel",
 "amount": 693.35
},
 ]

# Step 2: Set the monthly budget 
monthly_budget = 5000 

# Step 3: Calculate total expenses
total_expenses = 0 

for expense in expenses: 
    total_expenses += expense["amount"]

# Step 4: Calculate Spending by category
category_totals = {
    "Travel":0, 
    "Meals": 0, 
    "Software":0, 
    "Office Supplies":0,
    "Training":0
}

for expense in expenses: 
    category = expense["category"]
    category_totals[category] += expense["amount"]

# Step 5: Find high-value expenses
high_expenses = []

for expense in expenses: 
    if expense["amount"] >= 500: 
        high_expenses.append(expense)

# Step 6: Calculate remaining Budget 
remaining_budget = monthly_budget - total_expenses

# Step 7: Generate a recommendatio 
if remaining_budget < 0:
    recommendation = "Spending has exceeded the monthly budget."

elif remaining_budget <= 500: 
    recommendation = (
        "Spending is approaching the monthly budget."
        "Monitor expenses closely."
    )

else: 
    recommendation = "Spending is within the monthly budget."

# Step 8: Display the report 
print("========================")
print("EMPLOYEE EXPENSE REPORT")
print("=======================")

print("\nTotal Expenses: $", round(total_expenses, 2))
print("Monthly Budget: $", round(monthly_budget, 2))
print("Remaining Budget: $", round(remaining_budget,2))

# Step 9: Displaying spending by category 
print("\nSpending by Category:")

for category, total in category_totals.items():
    print(category + ": $", round(total, 2))

# Step 10: Display high-value expenses 
print("\nHigh-Value Expneses:")

for expense in high_expenses:
    print(
        "Expense #" , expense["id"],
        "| Employee:", expense["employee"],
        "|  Category:", expense["category"],
        "| Amount: $", round(expense["amount"], 2)

    )

# Step 11: Display the number of high-value expenses 
print("\nNumber of High-Value Expenses:", len(high_expenses))

# Step 12: Display the recommendation 
print("\nRecommendation:")
print(recommendation)
