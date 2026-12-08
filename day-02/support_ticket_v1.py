request_name = "John"
issue_description = "Network failure"
affected_computers = 5
estimated_hours = 2.5
hourly_rate = 80


print(str("--Support Ticket--"))
print(str("Requester: ") + request_name)
print(str("Issue: ") + issue_description)
print(str("Affected Computers: ") + str(affected_computers))
print(str("Estimated Hours: ") + str(estimated_hours))
print(str("Hourly Rate: $") + str(hourly_rate))
print(str("Estimated total cost: $") + str(estimated_hours * hourly_rate))