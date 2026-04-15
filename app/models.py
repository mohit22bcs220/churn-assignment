from pydantic import BaseModel

class CustomerData(BaseModel):
    customer_id: str
    contract_type: str
    monthly_charge_increase: bool
    complaint_ticket: bool
    tickets_last_7_days: int
    tickets_last_30_days: int