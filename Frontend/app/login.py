import streamlit as st
import requests

BASE_URL = "http://localhost:8000/user"

def login():
    st.subheader("Login")

    username = st.text_input("Username", key="login_username")
    password = st.text_input("Password", type="password", key="login_password")

    if st.button("Login"):
        if not username or not password:
            st.error("Please enter both username and password.")
            return None

        try:
            response = requests.post(
                f"{BASE_URL}/login",
                json={"username": username, "password": password}
            )

            if response.status_code == 200:
                data = response.json()
                st.success(data.get("message", "Login successful!"))
                return data  # {"message": ..., "username": ...}
            elif response.status_code == 401:
                st.error(response.json().get("detail", "Unauthorized."))
            else:
                st.error(f"Unexpected error: {response.text}")
        except Exception as e:
            st.error(f"Error: {str(e)}")
    return None


def signup():
    st.subheader("Sign Up")

    username = st.text_input("New Username", key="signup_username")
    password = st.text_input("New Password", type="password", key="signup_password")

    if st.button("Sign Up"):
        if not username or not password:
            st.error("Please enter both username and password.")
            return None

        try:
            response = requests.post(
                f"{BASE_URL}/create",
                json={"username": username, "password": password}
            )

            if response.status_code == 200:
                data = response.json()
                st.success(data.get("message", "User created successfully!"))
                return data  # {"user_id": ..., "session_id": ..., "message": ...}
            elif response.status_code == 400:
                st.error(response.json().get("detail", "User already exists."))
            else:
                st.error(f"Unexpected error: {response.text}")
        except Exception as e:
            st.error(f"Error: {str(e)}")
    return None
