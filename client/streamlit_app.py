import streamlit as st
import requests

# Server address
SERVER = "https://findit-secure-lost-and-found.onrender.com"

# Page configuration
st.set_page_config(
    page_title="Find It or Loose It ",
    page_icon="🔍",
    layout="wide"
)


# FindIt - Clean Blue Purple Theme
st.markdown("""
<style>

/* Main background */
.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #F3F5FC !important;
}

/* Header */
[data-testid="stHeader"] {
    background-color: #F3F5FC !important;
}

/* Main content width */
.block-container {
    max-width: 1100px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* Headings */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #24345C !important;
    font-weight: 700;
}

/* Normal text and labels */
.stApp p,
.stApp label,
.stApp [data-testid="stWidgetLabel"] p {
    color: #24345C !important;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #E8EFFD !important;
    color: #24345C !important;
    border: 1px solid #D8E1F5 !important;
    border-radius: 10px !important;
    min-height: 48px;
}

/* Input focus */
.stTextInput input:focus,
.stTextArea textarea:focus {
    border: 1px solid #7560E8 !important;
    box-shadow: 0 0 0 2px rgba(117, 96, 232, 0.15) !important;
}

/* Soft Sage Green Buttons */
.stButton > button {
    background: linear-gradient(100deg, #A8C9A5, #C1DCC0) !important;
    color: #24345C !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 48px;
    font-weight: 600 !important;
}

/* Button hover */
.stButton > button:hover {
    background: linear-gradient(100deg, #91B991, #AED0AC) !important;
    color: #24345C !important;
    border: none !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: transparent !important;
    gap: 20px;
}

.stTabs [data-baseweb="tab"] {
    color: #24345C !important;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #7055E8 !important;
}

/* Remove sidebar background */
[data-testid="stSidebar"] {
    background-color: #F3F5FC !important;
}
/* Rounded white login/register card */
/* FindIt authentication card */
.st-key-auth-card {
    width: 100%;
    box-sizing: border-box;
    background: #FFFFFF !important;
    border: none !important;
    border-radius: 24px !important;
    padding: 42px 54px !important;
    box-shadow: 0 12px 40px rgba(40, 55, 100, 0.08);
}

/* Card headings */
.st-key-auth-card h1 {
    font-size: 40px !important;
    margin-bottom: 25px !important;
}

.st-key-auth-card h2 {
    font-size: 27px !important;
    margin-bottom: 25px !important;
}

/* Space between form fields */
.st-key-auth-card [data-testid="stTextInput"] {
    margin-bottom: 22px;
}
/* Inline account link */
.st-key-auth-footer .stButton > button {
    background: transparent !important;
    color: #7055E8 !important;
    border: none !important;
    padding: 0 !important;
    min-height: 0 !important;
    text-align: left !important;
    font-weight: 600 !important;
}
.st-key-register-footer .stButton > button {
    background: transparent !important;
    color: #7055E8 !important;
    border: none !important;
    padding: 0 !important;
    min-height: 0 !important;
    text-align: left !important;
    font-weight: 600 !important;
}
/* All alert messages */
[data-testid="stAlert"] {
    background-color: #FFF4D6 !important;
    border: 1px solid #E8D49A !important;
    border-radius: 12px !important;
}

/* Alert text and icons */
[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] svg {
    color: #59451A !important;
    fill: #59451A !important;
}

/* Alert message text */
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    color: #59451A !important;
}
/* Force light warning and alert styling */
div[data-testid="stAlert"] {
    background: #FFF4D6 !important;
    border: 1px solid #E8D49A !important;
    border-radius: 12px !important;
}

div[data-testid="stAlert"] > div,
div[data-testid="stAlert"] [role="alert"] {
    background: #FFF4D6 !important;
    color: #59451A !important;
}

div[data-testid="stAlert"] * {
    color: #59451A !important;
}

div[data-testid="stAlert"] p {
    color: #59451A !important;
    font-weight: 600 !important;
}
/* Finder Contact Details Expander */
div[data-testid="stExpander"] details > summary {
    background-color: #E4EEE1 !important;
    color: #527A5B !important;
    border: 1px solid #C1DCC0 !important;
    border-radius: 10px !important;
}

div[data-testid="stExpander"] details > summary p,
div[data-testid="stExpander"] details > summary span {
    color: #527A5B !important;
    font-weight: 600 !important;
}

div[data-testid="stExpander"] details[open] > summary {
    background-color: #E4EEE1 !important;
}

/* Small red delete buttons */
.st-key-delete-lost button,
.st-key-delete-found button {
    background: #FCE8E8 !important;
    color: #B42318 !important;
    border: 1px solid #F2C6C6 !important;
    border-radius: 8px !important;
    width: 38px !important;
    min-height: 34px !important;
    height: 34px !important;
    padding: 0 !important;
    font-size: 16px !important;
}

.st-key-delete-lost button:hover,
.st-key-delete-found button:hover {
    background: #F8D5D5 !important;
    color: #991B1B !important;
}

/* Readable warning and error messages */
div[data-testid="stAlert"] {
    background: #FFF4D6 !important;
    border: 1px solid #E8D49A !important;
    border-radius: 12px !important;
}

div[data-testid="stAlert"] * {
    color: #59451A !important;
    font-weight: 600 !important;
}

/* Readable captions and comments */
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stCaptionContainer"] * {
    color: #526653 !important;
}

.stApp [data-testid="stMarkdownContainer"] p {
    color: #24345C !important;
}

</style>
""", unsafe_allow_html=True)




# Session state
if "user" not in st.session_state:
    st.session_state.user = None

if "token" not in st.session_state:
    st.session_state.token = None    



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

        lost_image = st.file_uploader(
            "Upload Item Image (Optional)",
            type=["png", "jpg", "jpeg", "webp"],
            key="lost_image"
        )

        if lost_image:
            st.image(
                lost_image,
                caption="Lost Item Image Preview",
                width=250
            )

        lost_location = st.text_input("Lost Location", key="lost_location")
        lost_date = st.date_input("Lost Date", key="lost_date")

        if st.button("Submit Lost Item"):

            if not lost_name or not lost_location:
                st.warning("Please fill the required fields.")

            else:

                data = {
                    "item_name": lost_name,
                    "description": lost_desc,
                    "location": lost_location,
                    "date": str(lost_date)
                }

                files = None

                if lost_image:
                    files = {
                        "image": (
                            lost_image.name,
                            lost_image.getvalue(),
                            lost_image.type
                        )
                    }

                try:
                    response = requests.post(
                        SERVER + "/lost",
                        data=data,
                        files=files,
                        headers={
                            "Authorization": st.session_state.token
                        },
                        timeout=60
                    )

                    if response.status_code == 201:
                        st.success(response.json()["message"])
                    else:
                        st.error(
                            response.json().get(
                                "message",
                                "Unable to report lost item."
                            )
                        )

                except requests.exceptions.RequestException:
                    st.error("Server connection failed.")

   
    with tab2:

        st.markdown("""
<div style="background-color:#E4EEE1; padding:18px; border-radius:12px;">
    <h3 style="color:#527A5B;">🎒 Report a Found Item</h3>
    <p style="color:#526653;">Help someone recover their missing belongings.</p>
</div>
""", unsafe_allow_html=True)

        found_name = st.text_input("Item Name", key="found_name")
        found_desc = st.text_area("Description", key="found_desc")

        found_image = st.file_uploader(
            "Upload Item Image (Optional)",
            type=["png", "jpg", "jpeg", "webp"],
            key="found_image"
        )

        if found_image:
            st.image(
                found_image,
                caption="Found Item Image Preview",
                width=250
            )

        found_location = st.text_input("Found Location", key="found_location")
        found_date = st.date_input("Found Date", key="found_date")

        if st.button("Submit Found Item"):

            if not found_name or not found_location:
                st.warning("Please fill the required fields.")

            else:

                data = {
                    "item_name": found_name,
                    "description": found_desc,
                    "location": found_location,
                    "date": str(found_date)
                }

                files = None

                if found_image:
                    files = {
                        "image": (
                            found_image.name,
                            found_image.getvalue(),
                            found_image.type
                        )
                    }

                try:
                    response = requests.post(
                        SERVER + "/found",
                        data=data,
                        files=files,
                        headers={
                            "Authorization": st.session_state.token
                        },
                        timeout=60
                    )

                    if response.status_code == 201:
                        st.success(response.json()["message"])
                    else:
                        st.error(
                            response.json().get(
                                "message",
                                "Unable to report found item."
                            )
                        )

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

        if "findit_items" not in st.session_state:
            st.session_state.findit_items = None

        if "finder_contacts" not in st.session_state:
            st.session_state.finder_contacts = {}

        # REFRESH ITEMS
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
                    st.session_state.findit_items = response.json()
                    st.session_state.finder_contacts = {}
                    st.success("Items refreshed successfully!")

                else:
                    st.error("Unable to retrieve items.")

            except requests.exceptions.RequestException as e:
                st.error(f"Connection Error: {e}")

        # DISPLAY ITEMS
        if st.session_state.findit_items is not None:

            data = st.session_state.findit_items

            # LOST ITEMS
            st.markdown("### 🔴 Lost Items")

            if data["lost_items"]:

                for item in data["lost_items"]:

                    with st.container(border=True):

                        col1, col2, col3 = st.columns([1, 2, 0.25])

                        with col1:
                            if item.get("image_path"):
                                image_url = (
                                    SERVER + "/uploads/" + item["image_path"]
                                )
                                st.image(image_url, width="stretch")
                            else:
                                st.caption("No image uploaded")

                        with col2:
                            st.markdown(f"**📦 {item['item_name']}**")

                            st.write(
                                item.get("description")
                                or "No description provided."
                            )

                            st.caption(
                                f"📍 {item['location']}  |  📅 {item['date']}"
                            )

                            st.caption("Status: Lost")

                        # DELETE LOST ITEM
                        with col3:
                            with st.container(key=f"delete-lost-{item['item_id']}"):
                                if st.button(
                                    "🗑️",
                                    key=f"delete_lost_{item['item_id']}",
                                    help="Delete this lost item"
                                ):

                                    try:
                                        delete_response = requests.delete(
                                            SERVER + f"/lost/{item['item_id']}",
                                            headers={
                                                "Authorization": st.session_state.token
                                            },
                                            timeout=60
                                        )

                                        if delete_response.status_code == 200:

                                            st.session_state.findit_items["lost_items"] = [
                                                x for x in st.session_state.findit_items["lost_items"]
                                                if x["item_id"] != item["item_id"]
                                            ]

                                            st.success("Lost item deleted successfully!")
                                            st.rerun()

                                        else:
                                            st.error(
                                                delete_response.json().get(
                                                    "message",
                                                    "Unable to delete item."
                                                )
                                            )

                                    except requests.exceptions.RequestException:
                                        st.error("Server connection failed.")

            else:
                st.info("No lost items reported yet.")

            # FOUND ITEMS
            st.markdown("### 🟢 Found Items")

            if data["found_items"]:

                for item in data["found_items"]:

                    found_id = item["found_id"]

                    with st.container(border=True):

                        col1, col2, col3 = st.columns([1, 2, 0.25])

                        with col1:
                            if item.get("image_path"):
                                image_url = (
                                    SERVER + "/uploads/" + item["image_path"]
                                )
                                st.image(image_url, width="stretch")
                            else:
                                st.caption("No image uploaded")

                        with col2:
                            st.markdown(f"**🎒 {item['item_name']}**")

                            st.write(
                                item.get("description")
                                or "No description provided."
                            )

                            st.caption(
                                f"📍 {item['location']}  |  📅 {item['date']}"
                            )

                            st.caption(
                                f"Status: {item.get('status', 'Available')}"
                            )

                            # CONTACT FINDER
                            if st.button(
                                "Contact Finder",
                                key=f"contact_{found_id}"
                            ):

                                try:
                                    contact_response = requests.get(
                                        SERVER + f"/found/{found_id}/contact",
                                        headers={
                                            "Authorization": st.session_state.token
                                        },
                                        timeout=60
                                    )

                                    if contact_response.status_code == 200:
                                        st.session_state.finder_contacts[found_id] = (
                                            contact_response.json()
                                        )

                                    else:
                                        st.error(
                                            contact_response.json().get(
                                                "message",
                                                "Unable to retrieve contact details."
                                            )
                                        )

                                except requests.exceptions.RequestException as e:
                                    st.error(f"Connection Error: {e}")

                        # DELETE FOUND ITEM
                        with col3:
                            with st.container(key=f"delete-found-{found_id}"):
                                if st.button(
                                    "🗑️",
                                    key=f"delete_found_{found_id}",
                                    help="Delete this found item"
                                ):

                                    try:
                                        delete_response = requests.delete(
                                            SERVER + f"/found/{found_id}",
                                            headers={
                                                "Authorization": st.session_state.token
                                            },
                                            timeout=60
                                        )

                                        if delete_response.status_code == 200:

                                            st.session_state.findit_items["found_items"] = [
                                                x for x in st.session_state.findit_items["found_items"]
                                                if x["found_id"] != found_id
                                            ]

                                            st.session_state.finder_contacts.pop(
                                                found_id, None
                                            )

                                            st.success("Found item deleted successfully!")
                                            st.rerun()

                                        else:
                                            st.error(
                                                delete_response.json().get(
                                                    "message",
                                                    "Unable to delete item."
                                                )
                                            )

                                    except requests.exceptions.RequestException:
                                        st.error("Server connection failed.")

                        # FINDER CONTACT DETAILS
                        if found_id in st.session_state.finder_contacts:

                            contact = st.session_state.finder_contacts[found_id]

                            with st.expander(
                                "Finder Contact Details",
                                expanded=True
                            ):
                                st.write(f"**Username:** {contact['username']}")
                                st.write(f"**Email:** {contact['email']}")

            else:
                st.info("No found items reported yet.")

        else:
            st.info("Click Refresh Items to load the latest reports.")

    if st.button("Logout"):
        st.session_state.user = None
        st.session_state.token = None 
        st.rerun()


else:
    # Choose Login or Register page
    if "auth_page" not in st.session_state:
        st.session_state.auth_page = "login"

    # Center the authentication card
    _, center, _ = st.columns([1, 1.2, 1])

    with center:
        with st.container(key="auth-card", border=True):

            # FindIt heading
            st.markdown(
                "<h1 style='color:#24345C; margin-bottom:5px;'>FindIt</h1>",
                unsafe_allow_html=True
            )

            # ---------------- LOGIN PAGE ----------------
            if st.session_state.auth_page == "login":

                st.markdown("## Login to Your Account")

                email = st.text_input(
                    "Email",
                    key="login_email"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    key="login_password"
                )

                if st.button("Login", use_container_width=True):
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

                            st.rerun()

                        else:
                            st.error(response.json()["message"])

                    except requests.exceptions.RequestException as e:
                        st.error(f"Login Connection Error: {e}")

                # Register link
                with st.container(key="auth-footer"):

                    col1, col2 = st.columns([0.85, 1.15])

                    with col1:
                        st.markdown("New user?")

                    with col2:
                        if st.button(
                            "Create an account",
                            key="go_register"
                        ):
                            st.session_state.auth_page = "register"
                            st.rerun()

            # ---------------- REGISTER PAGE ----------------
            else:

                st.markdown("## Create Your Account")

                reg_username = st.text_input(
                    "Username",
                    key="reg_username"
                )

                reg_email = st.text_input(
                    "Email",
                    key="reg_email"
                )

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

                if st.button(
                    "Create Account",
                    use_container_width=True
                ):

                    if (
                        not reg_username.strip()
                        or not reg_email.strip()
                        or not reg_password
                        or not reg_confirm_password
                    ):
                        st.warning("Please fill all fields.")

                    elif reg_password != reg_confirm_password:
                        st.error("Passwords do not match!")

                    elif len(reg_password) < 8:
                        st.warning(
                            "Password must contain at least 8 characters."
                        )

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
                                st.success(
                                    "Registration successful! Please login."
                                )

                                st.session_state.auth_page = "login"
                                st.rerun()

                            else:
                                st.error(response.json()["message"])

                        except requests.exceptions.RequestException as e:
                            st.error(f"Connection Error: {e}")

                # Back to login link
                with st.container(key="register-footer"):

                    col1, col2 = st.columns([1.2, 0.8])

                    with col1:
                        st.markdown("Already have an account?")

                    with col2:
                        if st.button("Login", key="go_login"):
                            st.session_state.auth_page = "login"
                            st.rerun()
