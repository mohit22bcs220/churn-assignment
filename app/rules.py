def compute_risk(data):
    tickets_30 = data.tickets_last_30_days
    tickets_7 = data.tickets_last_7_days

    # Rule 1
    if tickets_30 > 5:
        return "HIGH"

    # Rule 2
    if data.monthly_charge_increase and tickets_30 >= 3:
        return "MEDIUM"

    # Rule 3
    if data.contract_type == "Month-to-Month" and data.complaint_ticket:
        return "HIGH"

    return "LOW"