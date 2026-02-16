import os
from groq import Groq

client=Groq(api_key=os.getenv("GROK_API_KEY"))

def explain_battery_health(
        health_pct:float,
        age_years:float,
        usage:str,
        heating:str,
        fastchar:str,
        scrtime:int
):
    prompt=f"""
You are explaining a battery health result to a phone user.

Battery health: {health_pct}%

Known factors:
- Phone age: {age_years} years
- Daily screen time: {scrtime} hours
- Fast charging used: {fastchar}
- Heating frequency: {heating}
- Usage type: {usage}

Explain:
- how these factors contributed to the result
- without guessing new causes
- in simple, reassuring language
- in 3–4 sentences max

Do NOT invent new reasons.
Do NOT change the percentage.
"""

    
    response=client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role":"user","content":prompt}],
        temperature=0.4
    )
    return response.choices[0].message.content