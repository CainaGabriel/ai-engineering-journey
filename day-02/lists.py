tickets = []

for i in range(3):
    name_of_requester = input("Requester name: ")
    issue_description = input("Issue description: ")
    affected_computers = int(input("Affected computers: "))

    tickets.append({"name_of_requester": name_of_requester,
                    "issue_description": issue_description,
                    "affected_computers": affected_computers})


print("All tickets:", tickets)

print("First ticket:", tickets[0])
print("Last ticket:", tickets[-1])

tickets.pop(1)
print("Tickets after removal:", tickets)

print("Updated tickets:", tickets)

print("Total tickets:", len(tickets))