expenses = []

def register_expense(expenses):
    #Validate user input for expense description and amount
    while True:
        #make sure the input is not empty or invalid characters
        description = input("Expense description: ").strip()
        #check if the input contains at least one alphabetic character
        if not any(char.isalpha() for char in description):
            print("Invalid expense description. Please try again.")
        else:
            break
    #Validate user input for expense amount
    while True:
        #make sure the input is a valid float and greater than or equal to 0
        try:
            amount = float(input("Expense amount: "))
            if amount <= 0:
                print("Expense amount must be a positive number. Please try again.")
            else:
                break
        #that except block will catch any ValueError exceptions that may occur if the user enters a non-numeric value for expense amount. It will print an error message and prompt the user to enter a valid number.
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    #Validate user input for expense category
    while True:
        category = input("Expense category: ").strip()
        if not category:
            print("Invalid expense category. Please try again.")
        else:
            break
    #Register the expense with validated inputs

    expenses.append({
        "description": description,
        "category": category,
        "amount": amount
    })
    #show confirmation message after successful registration
    print("Expense registered successfully.")

#define function to list all expenses
def list_expenses(expenses): 
    #if there are no expenses, display a message
    if len(expenses) == 0:
        print("No expenses to display.")
    #else, display all expenses with their details
    else:
        for index, expense in enumerate(expenses):
            print("--------------------")
            print(f"Expense {index}:")
            print(f"Description: {expense['description']}")
            print(f"Category: {expense['category']}")
            print(f"Amount: ${expense['amount']:.2f}")

#define function to remove an expense by index  
def remove_expense(expenses):
    if len(expenses) == 0:
        print("No expenses to remove.")
        return

    list_expenses(expenses)
    #this while loop will keep prompting the user for a valid index until they provide one or until they choose to exit the removal process
    while True: 
        try:
            index_to_remove = int(input("Enter the index of the expense to remove: "))
            if 0 <= index_to_remove < len(expenses):
                expenses.pop(index_to_remove)
                print("Expense removed.")
                break
            else:
                print("Invalid index. Please enter a valid index.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            
    

#define function to count the total number of expenses   
def calculate_total_expenses(expenses):
    return sum(expense["amount"] for expense in expenses)

#that's the main loop of the expense tracker, which displays a menu and handles user input      
while True:
    print("\n===== Expense Tracker =====")
    print("1. Register expense")
    print("2. List all expenses")
    print("3. Remove an expense")
    print("4. Calculate total expenses")
    print("5. Exit")

    option = input("Choose an option: ")

    #this section handles the user's menu selection and calls the appropriate function based on the option chosen
    if option == "1":
        register_expense(expenses)  
    elif option == "2":
        list_expenses(expenses)
    elif option == "3":
        remove_expense(expenses) 
    elif option == "4":
        total_expenses = calculate_total_expenses(expenses)
        #there was a missing print statement here to display the total amount of expenses, so I added it
        print(f"Total expenses: ${total_expenses:.2f}")
    elif option == "5":
        print("Goodbye!")
        break
    #if the user enters an invalid option, display an error message and prompt them to try again
    else:   
        print("Invalid option. Please try again.")
         

