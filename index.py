from fastapi import FastAPI

app = FastAPI()

customer_profile = [
    {"id": 1, "name": "John Doe", "city" : "delhi", "risk":"low"},
    {"id": 2, "name": "banny", "city" : "mumbai", "risk":"high"},
    {"id": 3, "name": "nina", "city" : "delhi", "risk":"low"},
    {"id": 4, "name": "adi Doe", "city" : "mumbai", "risk":"high"},
    {"id": 5, "name": "adi Doe", "city" : "delhi", "risk":"high"},
]
 

@app.get("/customer")
def get_customers(city: str = None, risk: str = None):
    filtered_customer = [
       customer for customer in customer_profile
       if customer["city"] == city and customer["risk"] == risk
    ]
    return {
        "city": city,
        "risk": risk,
        "filtered_customer": filtered_customer,
        "count": len(filtered_customer)
    }