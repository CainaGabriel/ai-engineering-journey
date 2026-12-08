request_name = input("Requester name: ")
issue_description = input("Issue description: ")
affected_computers = int(input("Affected computers: "))
estimated_hours = float(input("Estimated hours: "))
hourly_rate = float(input("Hourly rate: "))
total_cost = estimated_hours * hourly_rate

print("--Support Ticket--")
print(f"Requester: {request_name}")
print(f"Issue: {issue_description}")
print(f"Affected Computers: {affected_computers}")
print(f"Estimated Hours: {estimated_hours}")
print(f"Hourly Rate: ${hourly_rate:.2f}")
print(f"Estimated total cost: ${total_cost:,.2f}")

if affected_computers < 5:
    print("Low priority ticket")
elif affected_computers >= 5 and affected_computers <= 19:
    print("Medium priority ticket")
elif affected_computers >= 20 and affected_computers <= 99:
    print("High priority ticket")
else:
    print("Critical priority ticket")


if total_cost >= 1000:
    print("Approval required.")
else:
    print("Automatically approved.")