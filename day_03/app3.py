
import streamlit as st
import pandas as pd
import os
from datetime import datetime

# --------------------------------
# 1. Create CSV files if not exist
# --------------------------------

if not os.path.exists("users.csv"):
    pd.DataFrame(
        columns=["userid", "username", "password"]
    ).to_csv("users.csv", index=False)

if not os.path.exists("userfiles.csv"):
    pd.DataFrame(
        columns=["userid", "csv_file_name", "datetime"]
    ).to_csv("userfiles.csv", index=False)


# --------------------------------
# 2. Page Configuration
# --------------------------------

st.set_page_config(page_title="User CSV Application")

st.title("User Management System")


# --------------------------------
# 3. Initialize Session State
# --------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# --------------------------------
# 4. Sidebar Menu
# --------------------------------

if not st.session_state.logged_in:

    menu = st.sidebar.radio(
        "Menu",
        ["Home", "Login", "Register"]
    )

else:

    menu = st.sidebar.radio(
        "Menu",
        ["Explore CSV", "See History", "Logout"]
    )


# --------------------------------
# 5. Home Page
# --------------------------------

if menu == "Home":

    st.header("Welcome!")
    st.write("Please Login or Register to continue.")


# --------------------------------
# 6. Register Page
# --------------------------------

elif menu == "Register":

    st.header("User Registration")

    username = st.text_input("Enter Username")
    password = st.text_input(
        "Enter Password",
        type="password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password"
    )

    if st.button("Register"):

        if not username or not password:
            st.error("All fields are required.")

        elif password != confirm_password:
            st.error("Passwords do not match.")

        else:
            users = pd.read_csv("users.csv")

            if username in users["username"].values:
                st.error("Username already exists.")

            else:
                new_user = pd.DataFrame([{
                    "userid": username,
                    "username": username,
                    "password": password
                }])

                users = pd.concat(
                    [users, new_user],
                    ignore_index=True
                )

                users.to_csv("users.csv", index=False)

                st.success("Registration Successful!")
                st.info("Now go to Login page.")


# --------------------------------
# 7. Login Page
# --------------------------------

elif menu == "Login":

    st.header("User Login")

    username = st.text_input("Username")
    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        users = pd.read_csv("users.csv")

        user = users[
            (users["username"] == username) &
            (users["password"] == password)
        ]

        if not user.empty:

            st.session_state.logged_in = True
            st.session_state.username = username

            st.success("Login Successful!")
            st.rerun()

        else:
            st.error("Invalid Username or Password")


# --------------------------------
# 8. Explore CSV Page
# --------------------------------

elif menu == "Explore CSV":

    st.header("Explore CSV")

    st.write(
        "Welcome",
        st.session_state.username
    )

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.subheader("CSV Data")
            st.dataframe(df)

            if st.button("Save Upload History"):

                history = pd.read_csv("userfiles.csv")

                new_record = pd.DataFrame([{
                    "userid": st.session_state.username,
                    "csv_file_name": uploaded_file.name,
                    "datetime": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                }])

                history = pd.concat(
                    [history, new_record],
                    ignore_index=True
                )

                history.to_csv(
                    "userfiles.csv",
                    index=False
                )

                st.success("Upload History Saved!")

        except Exception as e:
            st.error(f"Error: {e}")


# --------------------------------
# 9. See History Page
# --------------------------------

elif menu == "See History":

    st.header("CSV Upload History")

    history = pd.read_csv("userfiles.csv")

    user_history = history[
        history["userid"] == st.session_state.username
    ]

    if user_history.empty:

        st.info("No upload history found.")

    else:

        st.dataframe(
            user_history,
            use_container_width=True
        )


# --------------------------------
# 10. Logout
# --------------------------------

elif menu == "Logout":

    st.session_state.logged_in = False
    st.session_state.username = ""

    st.success("Thank you! You have logged out.")

    st.rerun()
