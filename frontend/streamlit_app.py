import streamlit as st
import requests

st.title("MOBILE HEALTH BATTERY DEGRADATION PREDICTION")

age=st.slider("How old is your phone ?",0.1,5.0,2.0)
scrtime=st.slider("How often do you use your phone everyday?",1,24,6)
fastchar=st.radio("Does you use fast charging for your phone ?",["Yes","No"])
heating=st.selectbox("How often does your phone heat?",["Rare","Sometimes","Often"])
usage=st.selectbox("Usage Type:",["Light","Normal","Heavy"])

if st.button("Predict My Battery Health"):
    payload={
        "age":age,
        "scrtime":scrtime,
        "fastchar":fastchar,
        "heating":heating,
        "usage":usage
    }

    res=requests.post("http://127.0.0.1:8000/predict",json=payload)

    if(res.status_code==200):
        st.success(f"Battery Health: {res.json()['battery_health_pct']}%")
        health=res.json()["battery_health_pct"]
        if(health>=85):
            st.info("Excellent Condition")
            st.write(res.json()["explanation"])
        elif(health>=75):
            st.info("Good Condition")
            st.write(res.json()["explanation"])
        elif(health>=65):
            st.info("Fair Condition")
            st.write(res.json()["explanation"])
        else:
            st.info("Poor Condition")
            st.write(res.json()["explanation"])
    else:   
        st.error("API Error")