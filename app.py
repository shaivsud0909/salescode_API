from pydantic import BaseModel
from typing import List
from fastapi import FastAPI
import uuid
import json

app = FastAPI()

class SalesSchema(BaseModel):
    amount: float
    region: str
    sales_person_id: str
    customer_name: str
    customer_phone: str
    product_name: str
    quantity: int
    payment_mode: str
    remarks: str



def generate_sales_code(region: str) -> str:
    return f"SALE-{region.upper()}-2026-{uuid.uuid4().hex[:6].upper()}"

#write
@app.post("/sales_code")
def fun(data: List[SalesSchema]):
    res = []
    saved = []

    for sale in data:
        sales_code = generate_sales_code(sale.region)

       
        record = sale.dict()
        record["sales_code"] = sales_code
        record["status"] = "CREATED"
        saved.append(record)

        # response
        res.append({
            "sales_code": sales_code,
            "status": "CREATED"
        })

    
    with open("res.json", "w") as f:
        json.dump(saved, f,indent=2)

    return res

#read
@app.get("/sales_code/{sales_code}")
def get_sales(sales_code:str):
    with open("res.json", "r") as f:
        data = json.load(f)
    for sale in data:
        if sale["sales_code"] == sales_code:
            return sale
    return "no sale found"    
