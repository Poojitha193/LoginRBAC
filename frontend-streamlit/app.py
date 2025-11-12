import streamlit as st
import requests
import json
from datetime import datetime

# API Configuration
API_BASE_URL = "http://localhost:8000"

def init_session_state():
    """Initialize session state variables"""
    if 'token' not in st.session_state:
        st.session_state.token = None
    if 'user' not in st.session_state:
        st.session_state.user = None
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False

def login(email: str, password: str) -> bool:
    """Authenticate user with backend"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/auth/login",
            json={"email": email, "password": password}
        )
        if response.status_code == 200:
            data = response.json()
            st.session_state.token = data["access_token"]
            # Fetch user details
            user_response = requests.get(
                f"{API_BASE_URL}/api/auth/me",
                headers={"Authorization": f"Bearer {st.session_state.token}"}
            )
            if user_response.status_code == 200:
                st.session_state.user = user_response.json()
                st.session_state.authenticated = True
                return True
        return False
    except Exception as e:
        st.error(f"Login failed: {str(e)}")
        return False

def logout():
    """Clear session state and log out user"""
    st.session_state.token = None
    st.session_state.user = None
    st.session_state.authenticated = False

def login_page():
    """Render login page"""
    st.title("P&L Analytics Login")
    
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Sign In")
        
        if submit:
            if email and password:
                with st.spinner("Signing in..."):
                    if login(email, password):
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error("Invalid credentials")
            else:
                st.error("Please enter both email and password")

def main():
    """Main application entry point"""
    init_session_state()
    
    if not st.session_state.authenticated:
        login_page()
    else:
        st.sidebar.title("Navigation")
        user = st.session_state.user
        st.sidebar.write(f"Welcome, {user['username']}")
        st.sidebar.write(f"Role: {user['role']}")
        
        # Add logout button to sidebar
        if st.sidebar.button("Sign Out"):
            logout()
            st.rerun()

if __name__ == "__main__":
    main()