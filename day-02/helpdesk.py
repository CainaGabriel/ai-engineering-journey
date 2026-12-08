tickets = []

while True:
    print("\n===== HELP DESK SYSTEM =====")
    print("1. Register a ticket")
    print("2. List all tickets")
    print("3. Remove a ticket")
    print("4. Count tickets")
    print("5. Exit")

    option = input("Choose an option: ")

    if option == "1":
        name_of_requester = input("Requester name: ")
        issue_description = input("Issue description: ")
        affected_computers = int(input("Affected computers: "))

        tickets.append({"name_of_requester": name_of_requester,
                         "issue_description": issue_description,
                         "affected_computers": affected_computers})
        
    elif option == "2":
        if len(tickets) == 0:
            print("No tickets to display.")
        else:
            for index, ticket in enumerate(tickets):
                 print(f"Ticket {index}:")
                 print(f"Requester: {ticket['name_of_requester']}")
                 print(f"Issue: {ticket['issue_description']}")
                 print(f"Computers: {ticket['affected_computers']}")
            input("\nPress Enter to return to the menu...")

    elif option == "3":
        index_to_remove = int(input("Enter the index of the ticket to remove: "))
        if 0 <= index_to_remove < len(tickets):
            tickets.pop(index_to_remove)
            print("Ticket removed.")
        else:
            print("Invalid index.")

    elif option == "4":
        print(f"Total tickets: {len(tickets)}")
        input("\nPress Enter to return to the menu...")

    elif option == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")
