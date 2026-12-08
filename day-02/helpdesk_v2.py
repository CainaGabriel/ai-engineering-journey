tickets = []

def register_ticket(tickets):
    tickets.append({
        "name_of_requester": input("Requester name: "), 
        "issue_description": input("Issue description: "),
        "affected_computers": int(input("Affected computers: "))    
        })

def list_tickets(tickets): 
    if len(tickets) == 0:
        print("No tickets to display.")
    else:
        for index, ticket in enumerate(tickets):
            print("--------------------")
            print(f"Ticket {index}:")
            print(f"Requester: {ticket['name_of_requester']}")
            print(f"Issue: {ticket['issue_description']}")
            print(f"Computers: {ticket['affected_computers']}")
    
def remove_ticket(tickets):
    index_to_remove = int(input("Enter the index of the ticket to remove: "))
    if 0 <= index_to_remove < len(tickets):
        tickets.pop(index_to_remove)
        print("Ticket removed.")
    else:
        print("Invalid index.")
    
def count_tickets(tickets):       
    return len(tickets)
      
while True:
    print("\n===== HELP DESK SYSTEM =====")
    print("1. Register a ticket")
    print("2. List all tickets")
    print("3. Remove a ticket")
    print("4. Count tickets")
    print("5. Exit")

    option = input("Choose an option: ")

    if option == "1":
        register_ticket(tickets)  
    elif option == "2":
        list_tickets(tickets)
    elif option == "3":
        remove_ticket(tickets) 
    elif option == "4":
        total_tickets = count_tickets(tickets)
        print(f"Total tickets: {total_tickets}")
    elif option == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")    





