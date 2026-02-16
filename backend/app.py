from fastapi import FastAPI
from bmodel import Battery,Output
import pickle
import pandas as pd
from llm import explain_battery_health

app=FastAPI(title="Battery Health Degradation Prediction")

with open("model.pkl","rb") as f:
    model=pickle.load(f)

@app.post('/predict',response_model=Output)
def predict(data:Battery):
    age_years=data.age
    cycle_count=int(age_years*120)
    avg_temp_c={
        "Rare":30,
        "Sometimes":38,
        "Often":45
    }[data.heating]

    if data.fastchar=="Yes":
        charge_rate_c=3.0 
    else:
        charge_rate_c=1.5
 
    discharge_rate_c={
        "Light":1.6,
        "Normal":2.4,
        "Heavy":3.6
    }[data.usage]

    avg_voltage=3.9-(age_years*0.05)
    internal_resistance_mohm=80+(age_years*20)
    screen_on_hours=float(data.scrtime)
    
    if data.fastchar=="Yes":
        fast_charge_used=1
    else:
        fast_charge_used=0

    age_months=int(age_years*12)

    df=pd.DataFrame([{
        "cycle_count":cycle_count,
        "avg_temp_c":avg_temp_c,
        "charge_rate_c":charge_rate_c,
        "discharge_rate_c":discharge_rate_c,
        "avg_voltage":avg_voltage,
        "internal_resistance_mohm":internal_resistance_mohm,
        "screen_on_hours":screen_on_hours,
        "fast_charge_used":fast_charge_used,
        "age_months":age_months
    }])

    pred=model.predict(df)[0]
    battery_health=round(max(60.0,min(100.0,pred)),2)
    explanation=explain_battery_health(
        battery_health,
        age_years=data.age,
        usage=data.usage,
        heating=data.heating,
        fastchar=data.fastchar,
        scrtime=screen_on_hours
    )
    return {
        "battery_health_pct":battery_health,
        "explanation":explanation
    }
