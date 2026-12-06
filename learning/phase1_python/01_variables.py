# 01_variables.py - one IT support ticket stored in variables

ticket_id = 101                     # int
title = "VPN not connecting"        # str
priority = 2                        # int
confidence = 0.87                   # float
is_resolved = False                 # bool

print("Ticket ID:", ticket_id)
print("Title:", title)
print("Priority:", priority)
print("Confidence:", confidence)
print("Resolved?", is_resolved)

# type() tells you the data type of a value
print(type(ticket_id))
print(type(title))
print(type(confidence))
print(type(is_resolved))

# f-string: put variables inside text with { }
summary = f"Ticket {ticket_id}: {title} (priority {priority})"
print(summary)

confidence_percent = confidence * 100
print(f"Model confidence: {confidence_percent:.1f}%")