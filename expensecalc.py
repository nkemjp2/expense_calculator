#Expense Calculator
# This program calculates the total expenses from a list of individual expense amounts.
expenses = []
def add_expense(amount):
    """Add an expense amount to the expenses list."""
    expenses.append(amount)

def total_expenses():
    """Calculate the total of all expenses."""
    return sum(expenses)
if __name__ == "__main__":
    print("Expense Calculator (type \"done\" to finish)\n")
    while True: 
        entry = input("Enter an expense amount: ")
        if entry.lower() == "done":
            break
        try:
            add_expense(float(entry))
        except ValueError:
            print("Invalid input. Please enter a number.")


    print("\nExpenses Entered:")
    print(f"\nTotal Expenses: ${total_expenses():.2f}")
                     

