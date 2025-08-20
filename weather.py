import requests
import streamlit as st
st.title("Weather Report")
with st.form("Weather"):
    st.header("Enter the city name:")
    city="Hyderabad"
    def weather():
        city = st.text_input("")
        submit_button = st.form_submit_button("submit")
        temperature=0
        if len(city)>1:
            api_key = "033dbc926f9779e0fed6e538e1b57423"
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            response = requests.get(url)
            data = response.json()
            try:
                temperature = data["main"]["temp"]
            except:
                st.header("The City you entered doesnt exist in our record!") 
        if submit_button:
            if len(str(temperature))>1:
                st.header(f"In {city} temparture is {temperature}")    
    weather()

