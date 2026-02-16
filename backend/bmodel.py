from pydantic import BaseModel

class Battery(BaseModel):
    age:float
    scrtime:int
    fastchar:str
    heating:str
    usage:str
   
class Output(BaseModel):
    battery_health_pct:float
    explanation:str

