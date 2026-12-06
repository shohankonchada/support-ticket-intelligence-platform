# Stores a new ticket of your own: ID, title, description, 
# category (e.g. "Database"), assigned team, confidence, resolved status.
# Prints the type of every variable.
# Prints one summary line with an f-string, 
# Ticket 205 [Database] -> DBA Team (92.0% confident).
# Has priority_text = "3" (a string). Convert it with int(), 
# add 1, and print the result. Then try priority_text + 1 without converting, 
# and tell me the error you get and why



# 1. Store a new support ticket

ticket_id = 205
title = "Database Connection Failure"
description = "Application is unable to connect to the production database."
category = "Database"
assigned_team = "DBA Team"
confidence = 92.0
resolved_status = False

# 2. Print the type of every variable

print("Variable Types:")

print("ticket_id:", type(ticket_id))
print("title:", type(title))
print("description:", type(description))
print("category:", type(category))
print("assigned_team:", type(assigned_team))
print("confidence:", type(confidence))
print("resolved_status:", type(resolved_status))

# 3. Print a summary using an f-string

print("\nTicket Summary:")

print(
    f"Ticket {ticket_id} [{category}] -> "
    f"{assigned_team} ({confidence}% confident)"
)

# 4. Convert priority_text from string to integer

priority_text = "3"

priority_number = int(priority_text)

result = priority_number + 1

print("\nPriority Calculation:")
print("Priority after adding 1:", result)

# Try adding a string and integer directly

try:
    print(priority_text + 1)

except TypeError as error:
    print("Error:", error)
    print("Reason: Cannot concatenate a string and an integer.")
