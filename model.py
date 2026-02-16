import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score



df=pd.read_csv(r"C:\Users\acer\Downloads\mobile_battery_physical_dataset.csv")
df.isnull().sum()
X=df.drop("battery_health_pct",axis=1)
y=df["battery_health_pct"]

X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
)


model=RandomForestRegressor(
    n_estimators=300,
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=1,
    random_state=42,
    n_jobs=-1
)


model.fit(X_train,y_train)



import pickle

with open("model.pkl","wb") as f:
    pickle.dump(model,f)

print("Model Saved as model.pkl")
