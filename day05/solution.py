def is_valid(ticket, contract):
    required = contract["required"]
     for field in required:
        if field not in ticket:
            return False

        value = ticket[field]

        if value is None or value == "":
            return False

        if isinstance(value, str) and value.strip() == "":
            return False

    
    if ticket["category"] not in contract["category"]:
        return False

    
    if ticket["priority"] not in contract["priority"]:
        return False

    return True
    raise NotImplementedError

def validate_tickets(tickets, contract):
    valid_ids = []
    quarantined_ids = []

    for ticket in tickets:
        # Handle missing or empty ID
        ticket_id = ticket.get("id")

        if ticket_id is None or ticket_id == "":
            quarantined_ids.append("<no-id>")
            continue

        # Validate ticket
        if is_valid(ticket, contract):
            valid_ids.append(ticket_id)
        else:
            quarantined_ids.append(ticket_id)

    
    return (sorted(valid_ids), sorted(quarantined_ids))

    
    raise NotImplementedError
