tickets = []

def register_ticket(tickets):
    #Validate user input for requester name, issue description, and affected computers
    while True:
        #make sure the input is not empty or invalid characters
        name_of_requester = input("Requester name: ").strip()
        #check if the input contains at least one alphabetic character
        if not any(char.isalpha() for char in name_of_requester):
            print("Invalid requester name. Please try again.")
        else:
            break
    #Validate user input for issue description
    while True:
        #make sure the input is not empty or invalid characters
        issue_description = input("Issue description: ").strip()
        #check if the input contains at least one alphabetic character
        if not any(char.isalpha() for char in issue_description):
            print("Invalid issue description. Please try again.")
        else:
            break
    #Validate user input for affected computers
    while True:
        #make sure the input is a valid integer and greater than or equal to 0
        try:
            affected_computers = int(input("Affected computers: "))
            if affected_computers <= 0:
                print("Number of affected computers must be a positive integer. Please try again.")
            else:
                break
        #that except block will catch any ValueError exceptions that may occur if the user enters a non-integer value for affected computers. It will print an error message and prompt the user to enter a valid integer.
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
    #Register the ticket with validated inputs
    tickets.append({
        "name_of_requester": name_of_requester,
        "issue_description": issue_description,
        "affected_computers": affected_computers
    })
    #show confirmation message after successful registration
    print("Ticket registered successfully.")

#define function to list all tickets
def list_tickets(tickets): 
    #if there are no tickets, display a message
    if len(tickets) == 0:
        print("No tickets to display.")
    #else, display all tickets with their details
    else:
        for index, ticket in enumerate(tickets):
            print("--------------------")
            print(f"Ticket {index}:")
            print(f"Requester: {ticket['name_of_requester']}")
            print(f"Issue: {ticket['issue_description']}")
            print(f"Computers: {ticket['affected_computers']}")

#define function to remove a ticket by index  
def remove_ticket(tickets):
    if len(tickets) == 0:
        print("No tickets to remove.")
        return

    list_tickets(tickets)
    #this while loop will keep prompting the user for a valid index until they provide one or until they choose to exit the removal process
    while True: 
        try:
            index_to_remove = int(input("Enter the index of the ticket to remove: "))
            if 0 <= index_to_remove < len(tickets):
                tickets.pop(index_to_remove)
                print("Ticket removed.")
                break
            else:
                print("Invalid index. Please enter a valid index.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            
    

#define function to count the total number of tickets   
def count_tickets(tickets):
    return len(tickets)

#that's the main loop of the help desk system, which displays a menu and handles user input      
while True:
    print("\n===== HELP DESK SYSTEM =====")
    print("1. Register a ticket")
    print("2. List all tickets")
    print("3. Remove a ticket")
    print("4. Count tickets")
    print("5. Exit")

    option = input("Choose an option: ")

    #this section handles the user's menu selection and calls the appropriate function based on the option chosen
    if option == "1":
        register_ticket(tickets)  
    elif option == "2":
        list_tickets(tickets)
    elif option == "3":
        remove_ticket(tickets) 
    elif option == "4":
        total_tickets = count_tickets(tickets)
        #there was a missing print statement here to display the total number of tickets, so I added it
        print(f"Total tickets: {total_tickets}")
    elif option == "5":
        print("Goodbye!")
        break
    #if the user enters an invalid option, display an error message and prompt them to try again
    else:   
        print("Invalid option. Please try again.")
         





