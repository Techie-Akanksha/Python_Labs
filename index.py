from fastapi import FastAPI

app = FastAPI()

customer_profile = {
    1 : {
            "name": "nikita", 
            "risk":"high",
            "score":0.12
    },
    2 : {
            "name": "pooja", 
            "risk":"medium",
            "score":0.93
        },
    3 : {
            "name": "prachi", 
            "risk":"low",
            "score":0.03
    }
}

@app.get("/customer/{customer_id}")
def get_customer_profile(customer_id: int):
    if customer_id not in customer_profile:
         return {"error": "Customer not found"}
    else:
        return {"customer_id": customer_id,
                #  "profile": customer_profile[customer_id]
                "name" : customer_profile[customer_id]["name"],
                "risk" : customer_profile[customer_id]["risk"], 
                "score" : customer_profile[customer_id]["score"]
                }

@app.get("/model/{model_name}/customer/{customer_id}")
def model_prediction(model_name:str, customer_id: int):
    return {
        "Model Name": model_name,
        "customer_id": customer_id,
        "prediction": "high_risk"
    }