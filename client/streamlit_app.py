import streamlit as st
import requests

# Server address
SERVER = "https://findit-secure-lost-and-found.onrender.com"

# Page configuration
st.set_page_config(
    page_title="FindIt",
    page_icon="🔍",
    layout="wide"
)

# FindIt Light Elachi Green Theme
st.markdown("""
<style>
/* Date input box */
[data-testid="stDateInput"] input {
    background-color: #FFFFFF !important;
    color: #294B35 !important;
    -webkit-text-fill-color: #294B35 !important;
    border: 1px solid #8FB991 !important;
    border-radius: 10px !important;
}

/* Date input container */
[data-testid="stDateInput"] [data-baseweb="input"] {
    background-color: #FFFFFF !important;
}

/* Calendar popup */
[data-baseweb="popover"],
[data-baseweb="calendar"] {
    background-color: #FFFFFF !important;
    color: #294B35 !important;
}

/* Calendar days */
[data-baseweb="calendar"] button {
    background-color: #FFFFFF !important;
    color: #294B35 !important;
}

/* Calendar hover */
[data-baseweb="calendar"] button:hover {
    background-color: #DDEBDD !important;
}
/* Main page background */
.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #EDF4EB !important;
}

/* Header background */
[data-testid="stHeader"] {
    background-color: #EDF4EB !important;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #B8D2B5 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #DDEBDD;
}

[data-testid="stSidebar"] * {
    color: #315C45 !important;
}

/* Buttons */
.stButton > button {
    background-color: #A9C9A8;
    color: #24452F;
    border: 1px solid #C5DCC4;
    border-radius: 10px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #8FB991;
    color: white;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: white;
    border: 1px solid #C5DCC4;
    border-radius: 8px;
}

/* Forms */
[data-testid="stForm"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #DDEBDD;
}

/* Tabs */
/* Dashboard tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 15px;
    background-color: #E4EEE1;
    padding: 10px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    background-color: transparent;
    color: #527A5B;
    border-radius: 8px;
    padding: 10px 18px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background-color: #B8D2B5 !important;
    color: #315C45 !important;
}

.stTabs [data-baseweb="tab-highlight"] {
    background-color: #527A5B;
}

/* Make all normal text darker and readable */
.stApp p,
.stApp label,
.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stMarkdownContainer"] p {
    color: #294B35 !important;
}

/* Headings */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #315C45 !important;
}

/* Login and Register tabs */
.stTabs [data-baseweb="tab"] {
    color: #315C45 !important;
    font-weight: 600;
}

/* Input text */
.stTextInput input,
.stTextArea textarea {
    color: #294B35 !important;
}

/* Make all text clearly visible */
.stApp,
.stApp p,
.stApp span,
.stApp label,
.stApp div,
.stApp small {
    color: #294B35 !important;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #315C45 !important;
}

/* Subtitle */
.stApp [data-testid="stMarkdownContainer"] p {
    color: #315C45 !important;
    opacity: 1 !important;
}

/* Email and Password labels */
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p {
    color: #294B35 !important;
    opacity: 1 !important;
}

/* Login and Register tabs */
.stTabs [data-baseweb="tab"] {
    color: #315C45 !important;
    opacity: 1 !important;
}

/* Input text */
.stTextInput input {
    color: #294B35 !important;
}
/* Entire date entry box */
[data-testid="stDateInput"] div[data-baseweb="input"] {
    background-color: #FFFFFF !important;
    border: 1px solid #8FB991 !important;
    border-radius: 10px !important;
}

/* Date text */
[data-testid="stDateInput"] input {
    background-color: #FFFFFF !important;
    color: #294B35 !important;
    -webkit-text-fill-color: #294B35 !important;
    opacity: 1 !important;
}

/* Date icon */
[data-testid="stDateInput"] button {
    background-color: #FFFFFF !important;
    color: #294B35 !important;
}
</style>
""", unsafe_allow_html=True)



# Session state
if "user" not in st.session_state:
    st.session_state.user = None

if "token" not in st.session_state:
    st.session_state.token = None    

# Application title
st.title("🔍 FindIt")
st.subheader("Secure Lost and Found Management System")

st.write("Find your lost belongings easily and securely!")


if st.session_state.user:

    user = st.session_state.user

        # Sidebar
    with st.sidebar:
        st.markdown("# 🌿 FindIt")
        st.markdown("---")

        st.markdown("### User Profile")
        st.write(f"👤 {user['username']}")

        st.markdown("---")
        st.caption("Secure Lost and Found Management")

    st.markdown(f"""
<div style="
    background: linear-gradient(135deg, #B8D2B5, #EDF4EB);
    padding: 30px;
    border-radius: 15px;
    margin-bottom: 25px;
">
    <h1 style="color: #315C45; margin-bottom: 8px;">
        Welcome to FindIt 🌿
    </h1>
    <h3 style="color: #527A5B;">
        Hello, {user['username']}!
    </h3>
    <p style="color: #405C46; font-size: 17px;">
        Lost something? Found something? Let's help reunite it with its owner.
    </p>
</div>
""", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs([
        "Report Lost Item",
        "Report Found Item",
        "View Items"
    ])

    # LOST ITEM FORM
    with tab1:

        st.markdown("""
<div style="background-color:#E4EEE1; padding:18px; border-radius:12px;">
    <h3 style="color:#527A5B;">📦 Report a Lost Item</h3>
    <p style="color:#526653;">Provide details about the item you lost.</p>
</div>
""", unsafe_allow_html=True)

        lost_name = st.text_input("Item Name", key="lost_name")
        lost_desc = st.text_area("Description", key="lost_desc")
        lost_location = st.text_input("Lost Location", key="lost_location")
        lost_date = st.date_input("Lost Date", key="lost_date")

        if st.button("Submit Lost Item"):

            if not lost_name or not lost_location:
                st.warning("Please fill the required fields.")

            else:
                data = {
                    "user_id": user["user_id"],
                    "item_name": lost_name,
                    "description": lost_desc,
                    "location": lost_location,
                    "date": str(lost_date)
                }

                try:
                    response = requests.post(
                        SERVER + "/lost",
                        json=data,
                        headers={
                            "Authorization": st.session_state.token
                        },
                        timeout=5
                    )

                    if response.status_code == 201:
                        st.success(response.json()["message"])
                    else:
                        st.error(response.json()["message"])

                except requests.exceptions.RequestException:
                    st.error("Server connection failed.")

    # FOUND ITEM FORM
    with tab2:

        st.markdown("""
<div style="background-color:#E4EEE1; padding:18px; border-radius:12px;">
    <h3 style="color:#527A5B;">🎒 Report a Found Item</h3>
    <p style="color:#526653;">Help someone recover their missing belongings.</p>
</div>
""", unsafe_allow_html=True)

        found_name = st.text_input("Item Name", key="found_name")
        found_desc = st.text_area("Description", key="found_desc")
        found_location = st.text_input("Found Location", key="found_location")
        found_date = st.date_input("Found Date", key="found_date")

        if st.button("Submit Found Item"):

            if not found_name or not found_location:
                st.warning("Please fill the required fields.")

            else:
                data = {
                    "user_id": user["user_id"],
                    "item_name": found_name,
                    "description": found_desc,
                    "location": found_location,
                    "date": str(found_date)
                }

                try:
                    response = requests.post(
                        SERVER + "/found",
                        json=data,
                        headers={
                            "Authorization": st.session_state.token
                        },
                        timeout=5
                    )
                    if response.status_code == 201:
                        st.success(response.json()["message"])
                    else:
                        st.error(response.json()["message"])

                except requests.exceptions.RequestException:
                    st.error("Server connection failed.")

    # VIEW ITEMS
    with tab3:

        st.markdown("""
<div style="background-color:#E4EEE1; padding:18px; border-radius:12px;">
    <h3 style="color:#527A5B;">📋 Reported Items</h3>
    <p style="color:#526653;">
        Browse the items reported by users on FindIt.
    </p>
</div>
""", unsafe_allow_html=True)

        if st.button("Refresh Items"):

            try:
                response = requests.get(
                    SERVER + "/items",
                    headers={
                        "Authorization": st.session_state.token
                    },
                    timeout=60
                )

                if response.status_code == 200:

                    data = response.json()

                    st.markdown("### 🔴 Lost Items")
                    if data["lost_items"]:
                        st.dataframe(data["lost_items"], use_container_width=True)
                    else:
                        st.info("No lost items reported yet.")

                    st.markdown("### 🟢 Found Items")
                    if data["found_items"]:
                        st.dataframe(data["found_items"], use_container_width=True)
                    else:
                        st.info("No found items reported yet.")

            except requests.exceptions.RequestException as e:
                    st.error(f"Connection Error: {e}")

    if st.button("Logout"):
        st.session_state.user = None
        st.session_state.token = None 
        st.rerun()

else:

    tab1, tab2 = st.tabs(["Login", "Register"])

    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #B8D2B5, #EDF4EB);
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 20px;
    ">
        <h2 style="color:#315C45;">Welcome to FindIt 🌿</h2>
        <p style="color:#405C46;">
            Your trusted platform for lost and found belongings.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # LOGIN
    with tab1:
        st.subheader("Login to FindIt")

        email = st.text_input("Email", key="login_email")
        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login"):
            try:
                response = requests.post(
                    SERVER + "/login",
                    json={
                        "email": email,
                        "password": password
                    },
                    timeout=60
                )

                if response.status_code == 200:
                    result = response.json()

                    st.session_state.user = result["user"]
                    st.session_state.token = result["token"]

                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error(response.json()["message"])

            except requests.exceptions.RequestException as e:
                st.error(f"Login Connection Error: {e}")

    # REGISTER
   
    # REGISTER
    with tab2:
        st.subheader("Create a FindIt Account")

        reg_username = st.text_input("Username", key="reg_username")
        reg_email = st.text_input("Email", key="reg_email")
        reg_password = st.text_input(
            "Password",
            type="password",
            key="reg_password"
        )
        reg_confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="reg_confirm"
        )

        if st.button("Register"):
            if not reg_username.strip() or not reg_email.strip() or not reg_password or not reg_confirm_password:
                st.warning("Please fill all fields.")

            elif reg_password != reg_confirm_password:
                st.error("Passwords do not match!")

            elif len(reg_password) < 8:
                st.warning("Password must contain at least 8 characters.")

            else:
                try:
                    response = requests.post(
                        SERVER + "/register",
                        json={
                            "username": reg_username.strip(),
                            "email": reg_email.strip(),
                            "password": reg_password
                        },
                        timeout=60
                    )

                    if response.status_code == 201:
                        st.success("Registration successful! Please login.")
                    else:
                        st.error(response.json()["message"])

                except requests.exceptions.RequestException as e:
                    st.error(f"Connection Error: {e}")
