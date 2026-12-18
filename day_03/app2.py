import streamlit as st
import requests
import os
from dotenv import load_dotenv 
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
st.set_page_config(page_title="Weather App", page_icon=":sunny:", layout="wide")
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "logged_out" not in st.session_state:
    st.session_state.logged_out = False

if not st.session_state.logged_in:

    if st.session_state.logged_out:
        st.success("Thank you for using our Weather App!")

        if st.button("Login Again"):
            st.session_state.logged_out = False
            st.rerun()

    else:
        st.title("Login Form")

        username = st.text_input("Enter Username")
        password = st.text_input("Enter Password", type="password")

        if st.button("Login"):

            if username and password and username == password:

                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()

            else:
                st.error("Invalid Username or Password")


# WEATHER PAGE
else:

    st.title("Weather Application")

    st.write("Welcome", st.session_state.username)

    city = st.text_input("Enter City Name")

    if st.button("Get Weather"):

        if not API_KEY:
            st.error("API Key not found. Check your .env file.")

        elif city:

            url = "https://api.openweathermap.org/data/2.5/weather"

            params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            }

            try:
                response = requests.get(
                    url,
                    params=params,
                    timeout=15
                )

                if response.status_code == 200:

                    data = response.json()

                    st.subheader(f"Weather in {city}")

                    st.write(
                        "Temperature:",
                        data["main"]["temp"],
                        "°C"
                    )

                    st.write(
                        "Feels Like:",
                        data["main"]["feels_like"],
                        "°C"
                    )

                    st.write(
                        "Humidity:",
                        data["main"]["humidity"],
                        "%"
                    )

                    st.write(
                        "Weather:",
                        data["weather"][0]["description"]
                    )

                    st.write(
                        "Wind Speed:",
                        data["wind"]["speed"],
                        "m/s"
                    )

                else:
                    st.error("City not found or API request failed.")

            except requests.exceptions.RequestException as e:
                st.error(f"Network Error: {e}")

        else:
            st.warning("Please enter a city name.")

    # LOGOUT
    if st.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.logged_out = True
        st.rerun()



