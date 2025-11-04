#!/usr/bin/env python3
import random
def mock_model_api(input_data):
    return {"recommendation": random.choice(["Action A","Action B"]), "confidence": round(random.uniform(0.4,0.99),2)}
if __name__=="__main__":
    print(mock_model_api({}))