#To store the transaction details
transactions = []


#To add any expense made
def add_transaction(args):
    if len(args) != 3:
        print("❌ Use: add <type> <category> <amount>")
        return
    t_type, category, amount = args
    if t_type not in ("income", "expense", "investment"):
        print("❌ Type must be income, expense, or investment.")
        return
    try:
        amount = float(amount)
    except ValueError:
        print("❌ Amount must be a number.")
        return
    transactions.append({"type": t_type, "category": category, "amount": amount})
    print(f"✅ Added {t_type}: {category} ({amount})")


#To view added expense
def view_transactions(args):
    if len(args) != 1 or args[0] not in ("all", "income", "expense", "investment"):
        print("❌ Use: view all | view income | view expense | view investment")
        return
    view_type = args[0]
    filtered = transactions if view_type == "all" else [t for t in transactions if t["type"] == view_type]
    if not filtered:
        print(f"⚠️ No {view_type} records found.")
    else:
        print(f"\n📊 {view_type.upper()} RECORDS:")
        for i, t in enumerate(filtered, 1):
            print(f"{i}. {t['category']} — {t['amount']}")


#To show overall expenses
def show_summary(args=None):
    income = sum(t["amount"] for t in transactions if t["type"] == "income")
    expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    invest = sum(t["amount"] for t in transactions if t["type"] == "investment")
    balance = income - expense - invest
    print("\n💰 SUMMARY:")
    print(f"Total Income: {income}")
    print(f"Total Expense: {expense}")
    print(f"Total Investment: {invest}")
    print(f"Net Balance: {balance}")

def exit_program(args=None):
    print("👋 Exiting portfolio tracker. Goodbye!")
    exit()

# Hashmap to map commands for easier and faster execution
commands = {
    "add": add_transaction,
    "view": view_transactions,
    "summary": show_summary,
    "exit": exit_program,
}


while True:
    command_input = input("\nEnter command: ").strip().lower().split()
    if not command_input:
        continue
    cmd, *args = command_input
    if cmd in commands:
        commands[cmd](args)
    else:
        print("❓ Unknown command. Try: add/view/summary/exit")
