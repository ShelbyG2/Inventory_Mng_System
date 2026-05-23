# inventory_ui.py
import streamlit as st
import requests
import pandas as pd
import tempfile
from PIL import Image as PILImage
from datetime import datetime
import os
from datetime import timedelta
import extra_streamlit_components as stx

#API_BASE_URL = "https://inventory-backend-knf8.onrender.com"
API_BASE_URL = "http://127.0.0.1:8000"


# ==== CUSTOM CSS ===
def bimtech_custom_css():
    """Apply modern, professional CSS styling"""
    st.markdown("""
    <style>
    /* COLOR PALETTE */
    :root {
        --primary-color: #2563eb;
        --primary-hover: #1d4ed8;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
        --bg-primary: #ffffff;
        --bg-secondary: #f8fafc;
        --text-primary: #0f172a;
        --text-secondary: #64748b;
        --border-color: #e2e8f0;
        --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
        --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1);
        --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1);
    }
    
    /* Global Styles */
    .main {
        background: var(--bg-secondary);
    }

    /* Card Component */
    .modern-card {
        background: white;
        border-radius: 12px;
        padding: 24px;
        box-shadow: var(--shadow-sm);
        border: 1px solid var(--border-color);
        margin-bottom: 16px;
        transition: all 0.2s ease;
    }

    .modern-card:hover {
        box-shadow: var(--shadow-md);
        transform: translateY(-2px);
    }

    /* Metric Cards */
    div[data-testid="metric-container"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 12px;
        padding: 20px;
        box-shadow: var(--shadow-md);
        border: none;
    }

    div[data-testid="metric-container"] > div {
        color: white !important;
    }
    
    div[data-testid="metric-container"] label {
        color: rgba(255, 255, 255, 0.9) !important;
        font-weight: 600;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 8px;
        font-weight: 500;
        padding: 0.5rem 1rem;
        border: none;
        transition: all 0.2s ease;
        box-shadow: var(--shadow-sm);
    }
    
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: var(--shadow-md);
    }
    
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-hover) 100%);
    }
    
    /* Forms - FIXED CSS */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > div,
    .stNumberInput > div > div > input,
    .stTextArea > div > div > textarea {
        border-radius: 8px;
        border: 2px solid var(--border-color);
        padding: 10px 12px;
        transition: all 0.2s ease;
    }
    
    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div > div:focus,
    .stNumberInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--primary-color);
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
    }
    
    /* Tables */
    .dataframe {
        border: none !important;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: var(--shadow-sm);
    }
    
    .dataframe thead tr th {
        background: var(--bg-secondary) !important;
        color: var(--text-primary) !important;
        font-weight: 600;
        padding: 12px 16px !important;
        border: none !important;
    }
    
    .dataframe tbody tr:hover {
        background-color: rgba(37, 99, 235, 0.05) !important;
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
    }
    
    section[data-testid="stSidebar"] .stRadio > label {
        color: white !important;
        font-weight: 600;
    }
    
    section[data-testid="stSidebar"] .stRadio > div {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 8px;
        padding: 8px;
    }
    
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: rgba(255, 255, 255, 0.9);
    }
    
    /* Alerts */
    .stAlert {
        border-radius: 8px;
        border-left: 4px solid;
        padding: 16px;
        margin: 16px 0;
    }
    
    /* Loading Spinner */
    .stSpinner > div {
        border-color: var(--primary-color) !important;
    }
    
    /* Header */
    .app-header {
        background: white;
        padding: 24px;
        border-radius: 12px;
        box-shadow: var(--shadow-sm);
        margin-bottom: 24px;
        border-left: 4px solid var(--primary-color);
    }
    
    /* Status Badges */
    .status-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.875rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .status-success {
        background: rgba(16, 185, 129, 0.1);
        color: var(--success-color);
    }
    
    .status-warning {
        background: rgba(245, 158, 11, 0.1);
        color: var(--warning-color);
    }
    
    .status-danger {
        background: rgba(239, 68, 68, 0.1);
        color: var(--danger-color);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        padding: 8px;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 12px 24px;
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: white;
        box-shadow: var(--shadow-sm);
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)


# ===================================================
# 1. API Helper with Token and Error Handling
# ===================================================
def api_call(endpoint, method='GET', data=None, files=None):
    token = st.session_state.get('token')
    headers = {}
    if token:
        headers['Authorization'] = f"Bearer {token}"
    
    if data and not files:
        headers['Content-Type'] = 'application/json'

    try:
        url = f"{API_BASE_URL}{endpoint}"
        response = requests.request(method, url, headers=headers, json=data, files=files)
        
        # Only raise for status if it's a server error, not auth errors
        if response.status_code >= 500:
            response.raise_for_status()
            
        # Handle different status codes
        if response.status_code == 204:
            return {"detail": "success"}
        elif response.status_code == 401:
            st.error("Session expired. Please login again.")
            logout()
            return None
        elif response.status_code == 403:
            st.error("You don't have permission for this action.")
            return None
        elif response.status_code >= 400:
            # Don't stop the app, just return None
            error_detail = response.json().get("detail", "Unknown error")
            st.error(f"API Error: {error_detail}")
            return None

        return response.json()
        
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend server. Make sure it's running on port 8000.")
        return None
    except requests.exceptions.RequestException as e:
        st.error(f"Network error: {e}")
        return None
    except Exception as e:
        st.error(f"Unexpected error: {e}")
        return None

# ===================================================
# COOKIE MANAGER 
# ===================================================
def get_cookie_manager():
    if "cookie_manager" not in st.session_state:
        st.session_state["cookie_manager"] = stx.CookieManager()
    return st.session_state["cookie_manager"]

# === INITIALIZE STATE VARIABLES ===
if 'token' not in st.session_state:
    st.session_state['token'] = None
if 'user_role' not in st.session_state:
    st.session_state['user_role'] = None
if 'username' not in st.session_state:
    st.session_state['username'] = None

# ===================================================
# COOKIE AUTO LOGIN CHECKER
# ===================================================
def check_saved_login():
    """Checks for an existing token in browser cookies and restores session."""
    cookie_manager = get_cookie_manager()
    
    # Wait for the cookie manager component to finish rendering/loading
    if not cookie_manager:
        return

    # If the user isn't in session state but a cookie exists, restore them
    if not st.session_state['token']:
        saved_token = cookie_manager.get('bimtech_auth_token')
        if saved_token:
            # Verify token against backend to make sure it hasn't expired
            try:
                user_response = requests.get(
                    f"{API_BASE_URL}/me",
                    headers={'Authorization': f"Bearer {saved_token}"}
                )
                if user_response.status_code == 200:
                    user_data = user_response.json()
                    st.session_state['token'] = saved_token
                    st.session_state['user_role'] = user_data['role']
                    st.session_state['username'] = user_data['username']
                    st.rerun()
                else:
                    # Stale or invalid cookie, clean it out
                    cookie_manager.delete('bimtech_auth_token')
            except Exception:
                pass # Backend unreachable, fallback gracefully to login screen

# ===================================================
# 2. Authentication UI
# ===================================================
def login_screen():
    cookie_manager = get_cookie_manager()

    left_space, center_form, right_space = st.columns([1,2,1])
    
    with center_form:
        st.image("bimtech-logo.jpg", use_container_width=True)
        st.markdown('<div style="margin-top: 4rem;"></div>', unsafe_allow_html=True)
        st.title("BIMTECH Inventory Management System")
        st.subheader("Sign In")

        with st.form("login_form"):
            username = st.text_input("Username", value="")
            password = st.text_input("Password", type="password", value="")
            remember_me = st.checkbox("Keep me logged in (Uses cookies)", value=False)
            submitted = st.form_submit_button("Login", type="primary")
        
            if submitted:
                if not username or not password:
                    st.error("Please fill in both fields.")
                    return

                login_data = {
                    'username': username,
                    'password': password,
                    'grant_type': 'password'
                }
            
                try:
                    response = requests.post(
                        f"{API_BASE_URL}/token",
                        data=login_data,
                        headers={'Content-Type': 'application/x-www-form-urlencoded'}
                    )
                
                    if response.status_code == 200:
                        token_data = response.json()
                        access_token = token_data['access_token']
                    
                        # Fetch profile info
                        user_response = requests.get(
                            f"{API_BASE_URL}/me",
                            headers={'Authorization': f"Bearer {access_token}"}
                        )
                    
                        if user_response.status_code == 200:
                            user_data = user_response.json()
                        
                            # Commit to runtime state
                            st.session_state['token'] = access_token
                            st.session_state['user_role'] = user_data['role']
                            st.session_state['username'] = user_data['username']
                        
                            # Commit to persistent browser cookie if checked
                            if remember_me:
                                # Expires in 7 days
                                cookie_manager.set(
                                    'bimtech_auth_token', 
                                    access_token, 
                                    max_age=int(timedelta(days=7).total_seconds())
                                )
                        
                            st.success("Login successful!")
                            st.rerun()
                        else:
                            st.error("Failed to fetch user permissions configuration.")
                    else:
                        error_detail = response.json().get("detail", "Credentials invalid")
                        st.error(f"Login failed: {error_detail}")
                
                except Exception as e:
                    st.error(f"Connection error: {e}")

# ===================================================
#   LOGOUT FUNCTIONALITY
# ===================================================
def logout():
    cookie_manager = get_cookie_manager()
    
    # 1. Safely clear cookie from browser storage ONLY if it exists
    try:
        # Check if cookie exists in the manager's current dict to prevent KeyErrors
        if cookie_manager.get('bimtech_auth_token') is not None:
            cookie_manager.delete('bimtech_auth_token')
    except Exception:
        # Fallback catch-all to guarantee a crash here never blocks a user logout
        pass
    
    # 2. Reset app internal runtime state variables
    st.session_state['token'] = None
    st.session_state['user_role'] = None
    st.session_state['username'] = None
    
    # 3. Clean out cached table data scopes so old data doesn't leak
    if "users_dataframe" in st.session_state:
        del st.session_state["users_dataframe"]
    if "items_dataframe" in st.session_state:
        del st.session_state["items_dataframe"]
        
    st.rerun()

# ===================================================
#   DASHBOARD
# ===================================================
def dashboard():
    # Logo Header
    try:
        logo_path = os.path.join(os.path.dirname(__file__), "bimtech-logo.jpg")
        letterhead = PILImage.open(logo_path)
        
        col1, col2 = st.columns([1, 3])
        with col1:
            st.image(letterhead, width='stretch')
        with col2:
            st.title("BIMTECH Inventory Management System")
            st.write(f"User: {st.session_state.get('user_role', 'User')}")
            
    except Exception as e:
        # Fallback header without logo
        st.title("BIMTECH Inventory Management System")

    st.sidebar.title("Navigation")
    
    # User info
    st.sidebar.write(f"Logged in as: **{st.session_state.get('user_role', 'Unknown')}**")


    if st.sidebar.button("Logout"):
        logout()
        return

    # Navigation
    pages = ["Inventory Overview", "Add/Receive Stock", "Issue Stock", "Transaction History", "Delivery Note"]
    
    # Only show Admin Tools for admin users
    if st.session_state.get('user_role') == 'admin':
        pages.append("Admin Tools")
    
    page = st.sidebar.radio("Go to", pages)
    
    if page == "Inventory Overview":
        inventory_overview()
    elif page == "Add/Receive Stock":
        add_or_receive_stock()
    elif page == "Issue Stock":
        issue_stock()
    elif page == "Transaction History":
        transaction_history()
    elif page == "Delivery Note":
        delivery_note_section()
    elif page == "Admin Tools":
        admin_tools()

# ===================================================
#   NAVIGATE TO THE INVENTORY
# ===================================================
def inventory_overview():
    st.header("Inventory Overview")
    
    # Fetch Data with better error handling
    st.write(" Loading inventory data...")
    items = api_call("/items")
    
    if items is None:
        st.error("""
        Failed to load inventory data. Possible reasons:
        - Backend server is not running
        - Authentication token expired
        - Network connection issue
        
        Try these fixes:
        1. Make sure your FastAPI backend is running: `uvicorn backend:app --reload`
        2. Check if you can access: http://127.0.0.1:8000/docs
        3. Try logging out and back in
        """)
        return
        
    if not items:  # Empty list
        st.info("No items in inventory. Add some items first!")
        return

    # Calculate Metrics
    df = pd.DataFrame(items)
    df['Total Value'] = df['unit_cost'] * df['quantity_in_stock']
    low_stock_df = df[df['quantity_in_stock'] <= df['min_stock']]
    
    # Display metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Items", len(df))
    col2.metric("Low Stock Items", len(low_stock_df), delta_color="inverse")
    col3.metric("Total Inventory Value", f"Ksh{df['Total Value'].sum():,.2f}")

    st.subheader("Current Stock List")
    
    # Low Stock Warning
    if not low_stock_df.empty:
        st.warning(f"🚨 {len(low_stock_df)} items are at or below minimum stock threshold!")
        st.dataframe(low_stock_df[['item_id', 'item_name', 'quantity_in_stock', 'min_stock']], hide_index=True)
    
    # Main Inventory Table with styling
    def highlight_low_stock(row):
        if row['quantity_in_stock'] <= row['min_stock']:
            return ['background-color: #ffcccc'] * len(row)
        else:
            return [''] * len(row)
    
    display_df = df[['item_id', 'item_name', 'quantity_in_stock', 'min_stock', 'unit_cost', 'Total Value']].copy()
    styled_df = display_df.style.apply(highlight_low_stock, axis=1)
    
    st.dataframe(
        styled_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            'unit_cost': st.column_config.NumberColumn("Unit Cost", format="Ksh%.2f"),
            'Total Value': st.column_config.NumberColumn("Total Value", format="Ksh%.2f"),
        }
    )
    
    # ---- PDF DOWNLOAD SECTION ----
    st.markdown("---")
    st.subheader("Generate PDF Reports")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Quick Reports**")
        if st.button("Download Full Inventory PDF", type="primary"):
            with st.spinner("Generating PDF report..."):
                download_pdf_report()
        
        if st.button("🚨 Low Stock Alert PDF"):
            with st.spinner("Generating low stock report..."):
                download_pdf_report(low_stock_only=True)
    
    with col2:
        st.write("**Custom Item Report**")
        item_ids = [item['item_id'] for item in items]
        selected_item = st.selectbox("Select Item", [""] + item_ids)
        
        if st.button("Generate Item Report") and selected_item:
            with st.spinner(f"Generating report for {selected_item}..."):
                download_pdf_report(item_id=selected_item)

# ===================================================
#   ADDITION OF NEW STOCK
# ===================================================
def add_or_receive_stock():
    st.header("Add New Item or Receive Stock")
    st.info("If the Item ID exists, the quantity will be added. If new, the item will be created.")
    
    with st.form("add_item_form"):
        item_id = st.text_input("Item ID (e.g., SP001)", help="Unique identifier for the part.")
        item_name = st.text_input("Item Name")
        unit_cost = st.number_input("Unit Cost", min_value=0.01, format="%.2f")
        quantity = st.number_input("Quantity to Add/Initial Stock", min_value=1, step=1)
        min_stock = st.number_input("Minimum Stock Threshold", value=0, min_value=0, step=1)  # FIXED: was st.number_number
        
        submitted = st.form_submit_button("Submit")
        
        if submitted:
            if not item_id or not item_name:
                st.error("Item ID and Name are required")
                return
                
            payload = {
                "item_id": item_id,
                "item_name": item_name,
                "unit_cost": unit_cost,
                "quantity": quantity,
                "min_stock": min_stock
            }
            result = api_call("/items", method="POST", data=payload)
            if result:
                st.success(f"Item {item_id} saved/stock received successfully!")
                if "items_dataaframe" in st.session_state:
                    del st.session_state["items_dataframe"]
                st.rerun()

# ===================================================
#   ALERT LOW STOCK
# ===================================================
def issue_stock():
    st.header("Issue Stock (Stock Out)")
    
    items_data = api_call("/items")
    if items_data is None:
        st.error("Failed to load items")
        return
        
    item_ids = [item['item_id'] for item in items_data]
    
    with st.form("issue_stock_form"):
        item_id = st.selectbox("Select Item ID", options=item_ids)
        quantity = st.number_input("Quantity to Issue", min_value=1, step=1)
        issued_to = st.text_input("Issued To")
        branch = st.text_input("Branch/Department")
        note = st.text_area("Note (Optional)")

        submitted = st.form_submit_button("Issue Stock")
        
        if submitted:
            payload = {
                "item_id": item_id,
                "action_type": "Issue",
                "quantity": quantity,
                "issued_to": issued_to,
                "branch": branch,
                "note": note
            }
            result = api_call("/transactions", method="POST", data=payload)
            if result:
                st.success(f"Successfully issued {quantity} units of {item_id}.")
                st.rerun()

# ===================================================
#   GENERATE NEW STOCK
# ===================================================
def delivery_note_section():
    st.header("📄 Delivery Note Generator")
    
    # Get available branches for filtering
    try:
        locations_response = api_call("/report/locations")
        if locations_response:
            branches = locations_response.get("branches", [])
        else:
            branches = []
    except:
        branches = []
    
    # Debug: Show what branches are available
    if not branches:
        st.warning("No branches found in the system. Make sure you have issued some items with branch information.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Filter by branch (location)
        st.subheader("Filter by Branch/Location")
        selected_branch = st.selectbox(
            "Select Branch", 
            [""] + branches,
            key="delivery_branch",
            help="Choose the branch/location where items were delivered"
        )
        
        # Date range
        st.subheader("Date Range")
        col1a, col2a = st.columns(2)
        with col1a:
            start_date = st.date_input("Start Date", datetime.now() - timedelta(days=30))
        with col2a:
            end_date = st.date_input("End Date", datetime.now())
    
    with col2:
        # Simple info
        st.subheader("Delivery Information")
        if selected_branch:
            st.info(f"Generating delivery note for: **{selected_branch}**")
        else:
            st.info("Generating delivery note for all branches")
        
        st.info("""
        **The PDF will include:**
        - List of items delivered to this branch
        - Who received each item (Issued To)
        - Branch information
        - Signature lines for physical signing
        """)
    
    # Generate delivery note button
    if st.button("Generate Delivery Note PDF", type="primary"):
        # Prepare filter data - use branch field
        filter_data = {
            "branch": selected_branch if selected_branch else None,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat()
        }
        
        # Signature data - receiver name not needed since it comes from transactions
        signature_data = {
            "receiver_name": ""  # Leave blank since receiver names are in the table
        }
        
        try:
            token = st.session_state.get('token')
            headers = {'Authorization': f'Bearer {token}'}
            
            # Generate delivery note
            response = requests.post(
                f"{API_BASE_URL}/report/delivery-note",
                json={
                    "filter_data": filter_data,
                    "signature_data": signature_data
                },
                headers=headers
            )
            
            if response.status_code == 200:
                # Save the PDF
                pdf_content = response.content
                
                # Create download button
                st.success("Delivery note generated successfully!")
                
                st.download_button(
                    label="📥 Download Delivery Note PDF",
                    data=pdf_content,
                    file_name=f"delivery_note_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                    mime="application/pdf"
                )
                
                # Show preview
                st.subheader("Preview Information")
                if selected_branch:
                    st.info(f"• Branch: {selected_branch}")
                else:
                    st.info("• All branches")
                st.info(f"• Period: {start_date} to {end_date}")
                st.info("• Shows both 'Issued To' and 'Branch' information")
                st.info("• Signature lines for issuer and receiver")
                
            else:
                error_detail = "Unknown error"
                try:
                    error_detail = response.json().get("detail", str(response.status_code))
                except:
                    error_detail = str(response.status_code)
                st.error(f"❌ Failed to generate delivery note: {error_detail}")
                
                # Show troubleshooting help
                if "No issued items found" in error_detail:
                    st.info("💡 **Tip:** Make sure you have issued some items to this branch with the 'Issue Stock' form.")
                
        except Exception as e:
            st.error(f"Error generating delivery note: {str(e)}")

# ===================================================
#   VIEW TRANSACTION HISTORY
# ===================================================
def transaction_history():
    st.header("Recent Transactions")
    
    transactions = api_call("/transactions?limit=100")
    if transactions is None:
        st.error("Failed to load transactions")
        return
        
    if transactions:
        df = pd.DataFrame(transactions)
        # Clean up date format
        df['date'] = pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d %H:%M')
        st.dataframe(
            df[['date', 'item_id', 'action_type', 'quantity', 'issued_to', 'branch', 'created_by', 'note']],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No transactions found.")

def download_pdf_report(item_id=None, low_stock_only=False, include_transactions=True, transaction_limit=50):
    """Download PDF report with filters"""
    token = st.session_state.get('token')
    
    if not token:
        st.error("Please login first")
        return
        
    try:
        # Build query parameters
        params = {}
        if item_id:
            params['item_id'] = item_id
        if low_stock_only:
            params['low_stock_only'] = 'true'
        if not include_transactions:
            params['include_transactions'] = 'false'
        if transaction_limit:
            params['transaction_limit'] = transaction_limit
        
        st.write(f"🔄 Generating PDF report with parameters: {params}")
        
        response = requests.get(
            f"{API_BASE_URL}/export/pdf", 
            headers={'Authorization': f"Bearer {token}"},
            params=params
        )
        
        if response.status_code == 200:
            # Get filename from content-disposition header or generate one
            content_disposition = response.headers.get('content-disposition', '')
            if 'filename=' in content_disposition:
                filename = content_disposition.split('filename=')[-1].strip('"')
            else:
                # Generate filename based on filters
                current_date = datetime.now().strftime('%Y-%m-%d')

                if item_id:
                    filename = f"Item_Report_{item_id}_{current_date}.pdf"
                elif low_stock_only:
                    filename = f"Low_Stock_Report_{current_date}.pdf"
                else:
                    filename = f"Inventory_Report_{current_date}.pdf"
            
            # Create download button
            st.download_button(
                label="⬇️ Click to Download PDF",
                data=response.content,
                file_name=filename,
                mime="application/pdf",
                key=f"pdf_download_{item_id or 'full'}_{datetime.now().timestamp()}"  # Unique key
            )
            st.success("✅ PDF generated successfully! Click the download button above.")
        else:
            error_detail = "Unknown error"
            try:
                error_detail = response.json().get("detail", str(response.status_code))
            except:
                error_detail = str(response.status_code)
            st.error(f" Failed to generate PDF: {error_detail}")
        
    except requests.exceptions.ConnectionError:
        st.error(" Cannot connect to backend server. Make sure it's running.")
    except Exception as e:
        st.error(f" Unexpected error: {e}")

# ===================================================
#   ADMINISTRATORS TOOLS
# ===================================================
def admin_tools():
    st.header(" Admin Tools")
    
    tab1, tab2, tab3 = st.tabs(["User Management", " Delete Items", " System Info"])
    
    with tab1:
        user_management()
    
    with tab2:
        delete_items()
    
    with tab3:
        system_info()

def user_management():
    st.subheader("User Management")
    
    # 1. ADD NEW USER SECTION
    st.write("### Add New User")
    with st.form("add_user_form", clear_on_submit=True):
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            new_username = st.text_input("Username")
        with col2:
            new_password = st.text_input("Password", type="password")
        with col3:
            new_role = st.selectbox("Role", ["user", "admin"])
        
        if st.form_submit_button("Add User", type="primary"):
            if new_username and new_password:
                payload = {
                    "username": new_username,
                    "password": new_password,
                    "role": new_role
                }
                result = api_call("/users", method="POST", data=payload)
                if result:
                    st.success(f"User {new_username} created successfully!")
                    # Clear local cache to force a fresh fetch
                    if "users_dataframe" in st.session_state:
                        del st.session_state["users_dataframe"]
                    st.rerun()
            else:
                st.error("Username and password are required")
    
    st.markdown("---")
    
    # 2. BATCH DATA MANAGEMENT GRID
    st.write("### Existing Users Management Grid")
    st.info("💡 You can update multiple roles or check 'Delete User' columns simultaneously. Click save or commit below.")

    # Fetch users from the backend API if not already cached in state
    if "users_dataframe" not in st.session_state:
        raw_users = api_call("/users")
        if raw_users:
            # Build the tracking DataFrame with a default interactive checkbox column
            df_users = pd.DataFrame(raw_users)
            df_users["Delete User"] = False
            # Ensure proper UI order
            if "username" in df_users.columns and "role" in df_users.columns:
                st.session_state["users_dataframe"] = df_users[["username", "role", "Delete User"]]
            else:
                st.session_state["users_dataframe"] = pd.DataFrame(columns=["username", "role", "Delete User"])
        else:
            st.session_state["users_dataframe"] = pd.DataFrame(columns=["username", "role", "Delete User"])

    working_df = st.session_state["users_dataframe"]

    if working_df.empty:
        st.info("No existing users found.")
        return

    # Render the consolidated grid
    edited_df = st.data_editor(
        working_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "username": st.column_config.TextColumn(
                "Username", 
                help="Unique identity key (Read Only)", 
                disabled=True
            ),
            "role": st.column_config.SelectboxColumn(
                "System Access Role",
                help="Select access privileges tier",
                options=["user", "admin"],
                required=True
            ),
            "Delete User": st.column_config.CheckboxColumn(
                "Delete User?",
                help="Check to mark this user account for permanent removal",
                default=False
            )
        },
        key="user_management_grid"
    )

    # 3. SINGLE-ACTION CONTROL BAR
    current_username = st.session_state.get('username')
    
    # Determine what records have adjustments compared against our session source 
    has_changes = not edited_df.equals(working_df)
    
    col_save, col_del, col_reset = st.columns([1, 1, 2])
    
    with col_save:
        if st.button("💾 Save Role Changes", use_container_width=True, disabled=not has_changes, type="primary"):
            # Isolate rows where roles changed, ignoring self-modifications
            updates_applied = 0
            for idx, row in edited_df.iterrows():
                original_row = working_df.iloc[idx]
                if row["role"] != original_row["role"]:
                    if row["username"] == current_username:
                        st.warning("⚠️ Skipping role self-modification to prevent accidental lockout.")
                        continue
                    
                    # Target API modification route
                    result = api_call(f"/users/{row['username']}/role", method="PUT", data={"role": row["role"]})
                    if result:
                        updates_applied += 1
            
            if updates_applied > 0:
                st.success(f"Successfully updated access tiers for {updates_applied} users!")
            # Flush state cache to refresh against the database
            del st.session_state["users_dataframe"]
            st.rerun()

    with col_del:
        # Check if any deletion flags are set
        items_to_delete = edited_df[edited_df["Delete User"] == True]["username"].tolist()
        
        # Prevent self-deletion
        if current_username in items_to_delete:
            st.error("You cannot mark your own account for deletion.")
            items_to_delete.remove(current_username)
            
        delete_btn_label = f"Delete Selected ({len(items_to_delete)})" if items_to_delete else "🗑️ Delete Selected"
        
        if st.button(delete_btn_label, use_container_width=True, disabled=len(items_to_delete) == 0, type="secondary"):
            deletions_applied = 0
            for target_user in items_to_delete:
                result = api_call(f"/users/{target_user}", method="DELETE")
                if result:
                    deletions_applied += 1
            
            if deletions_applied > 0:
                st.success(f"Permanently purged {deletions_applied} user accounts from system database.")
            del st.session_state["users_dataframe"]
            st.rerun()

    with col_reset:
        if st.button("Reset Discarded Edits", use_container_width=False, disabled=not has_changes):
            del st.session_state["users_dataframe"]
            st.rerun()

def delete_items():
    st.subheader("Delete Items & Inventory Control")
    st.warning("Items can only be safely deleted if they have no attached transaction history.")
    
    # 1. BATCH DATA BUFFER FETCHING
    if "items_dataframe" not in st.session_state:
        items = api_call("/items")
        if items:
            df_items = pd.DataFrame(items)
            
            # Pre-calculate transaction statuses for every item to avoid row-by-row API calls during render
            has_txns_list = []
            txn_counts = []
            
            for item_id in df_items['item_id']:
                transactions = api_call(f"/transactions/{item_id}")
                count = len(transactions) if transactions else 0
                txn_counts.append(count)
                has_txns_list.append(count > 0)
                
            df_items["Txn Count"] = txn_counts
            df_items["Has Txns"] = has_txns_list
            df_items["Flag For Deletion"] = False
            
            st.session_state["items_dataframe"] = df_items[[
                "item_id", "item_name", "quantity_in_stock", "min_stock", "Txn Count", "Has Txns", "Flag For Deletion"
            ]]
        else:
            st.session_state["items_dataframe"] = pd.DataFrame()

    working_df = st.session_state["items_dataframe"]

    if working_df.empty:
        st.info("No inventory items found in the database.")
        return

    # 2. CONSOLIDATED INVENTORY EDIT EDITOR GRID
    edited_df = st.data_editor(
        working_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "item_id": st.column_config.TextColumn("Item ID", disabled=True),
            "item_name": st.column_config.TextColumn("Item Name", disabled=True),
            "quantity_in_stock": st.column_config.NumberColumn("Stock Qty", disabled=True),
            "min_stock": st.column_config.NumberColumn("Min Alert Threshold", disabled=True),
            "Txn Count": st.column_config.NumberColumn("Active Transactions", disabled=True),
            "Has Txns": st.column_config.CheckboxColumn("Protected (Has History)", disabled=True),
            "Flag For Deletion": st.column_config.CheckboxColumn(
                "Delete?",
                help="Mark item for absolute removal from system (Only selectable if Active Transactions is 0)"
            )
        },
        key="items_management_grid"
    )

    # 3. SINGLE-ACTION CONTROL RUNTIME
    has_changes = not edited_df.equals(working_df)
    
    col_del, col_reset = st.columns([1, 3])
    
    with col_del:
        # Extract items marked for deletion
        marked_rows = edited_df[edited_df["Flag For Deletion"] == True]
        
        # Enforce business logic directly inside the UI check state
        invalid_deletions = marked_rows[marked_rows["Has Txns"] == True]
        valid_deletions = marked_rows[marked_rows["Has Txns"] == False]["item_id"].tolist()
        
        btn_label = f"Purge Selected ({len(valid_deletions)})" if valid_deletions else "🗑️ Purge Selected"
        
        # Display blocking errors if user attempts a locked action
        if not invalid_deletions.empty:
            st.error(f"Cannot delete item(s): {', '.join(invalid_deletions['item_id'])}. Clear their transactions first!")
            execute_disabled = True
        else:
            execute_disabled = len(valid_deletions) == 0

        if st.button(btn_label, use_container_width=True, disabled=execute_disabled, type="secondary"):
            deletions_applied = 0
            for item_to_purge in valid_deletions:
                result = api_call(f"/items/{item_to_purge}", method="DELETE")
                if result:
                    deletions_applied += 1
            
            if deletions_applied > 0:
                st.success(f"Successfully purged {deletions_applied} catalog item descriptions.")
                
            # Flush cache states to enforce fresh read pulls on next refresh
            if "items_dataframe" in st.session_state:
                del st.session_state["items_dataframe"]
            st.rerun()

    with col_reset:
        if st.button("Reset Changes", disabled=not has_changes):
            if "items_dataframe" in st.session_state:
                del st.session_state["items_dataframe"]
            st.rerun()
            
    st.markdown("---")
    st.write("### Transaction Management & Auditing")
    manage_transactions()

def show_item_transactions(item_id):
    """Show transactions for a specific item with delete options"""
    st.write(f"#### Transactions for {item_id}")
    
    transactions = api_call(f"/transactions/{item_id}")
    if transactions:
        df = pd.DataFrame(transactions)
        for _, txn in df.iterrows():
            col1, col2, col3, col4, col5 = st.columns([2, 1, 2, 2, 1])
            with col1:
                st.write(f"**{txn['date']}**")
            with col2:
                st.write(f"**{txn['action_type']}**")
            with col3:
                st.write(f"Qty: {txn['quantity']}")
            with col4:
                st.write(f"By: {txn.get('created_by', 'Unknown')}")
            with col5:
                if st.button("", key=f"del_txn_{txn['id']}"):
                    result = api_call(f"/transactions/{txn['id']}", method="DELETE")
                    if result:
                        st.success("Transaction deleted!")
                        st.rerun()
    else:
        st.info("No transactions found for this item")

def manage_transactions():
    """Manage all transactions with filtering and bulk operations"""
    st.write("#### All Transactions")
    
    # Filter options
    col1, col2 = st.columns(2)
    with col1:
        filter_type = st.selectbox("Filter by type", ["All", "Receive", "Issue"])
    with col2:
        limit = st.number_input("Show last N transactions", min_value=10, max_value=500, value=100)
    
    # Fetch transactions
    transactions = api_call(f"/transactions?limit={limit}")
    
    if transactions:
        # Apply filters
        if filter_type != "All":
            transactions = [t for t in transactions if t['action_type'] == filter_type]
        
        st.write(f"Showing {len(transactions)} transactions")
        
        # Display transactions with delete options
        for txn in transactions:
            col1, col2, col3, col4, col5, col6 = st.columns([2, 1, 1, 2, 2, 1])
            with col1:
                st.write(f"**{txn['date'].split('T')[0] if 'T' in txn['date'] else txn['date']}**")
            with col2:
                st.write(f"`{txn['item_id']}`")
            with col3:
                st.write(f"**{txn['action_type']}**")
            with col4:
                st.write(f"Qty: {txn['quantity']}")
            with col5:
                st.write(f"By: {txn.get('created_by', 'Unknown')}")
            with col6:
                if st.button("Delete", key=f"del_all_txn_{txn['id']}", type="secondary"):
                    result = api_call(f"/transactions/{txn['id']}", method="DELETE")
                    if result:
                        st.success("Transaction deleted!")
                        st.rerun()
    else:
        st.info("No transactions found")

def system_info():
    st.subheader("System Information")
    
    # Basic system info
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Backend Status**")
        try:
            response = requests.get(f"{API_BASE_URL}/")
            if response.status_code == 200:
                st.success("Online")
            else:
                st.error("Offline")
        except:
            st.error("❌ Unreachable")
    
    with col2:
        st.write("**Database**")
        items = api_call("/items")
        users = api_call("/users")
        
        if items is not None and users is not None:
            st.write(f"Items: {len(items)}")
            st.write(f"Users: {len(users)}")
        else:
            st.write("Data unavailable")
    
    # Quick stats
    st.markdown("---")
    st.write("**Quick Actions**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Refresh All Data"):
            st.rerun()
    
    with col2:
        if st.button("Generate System Report"):
            download_pdf_report()

def main():
    st.set_page_config(
                       page_title="BIMTECH Inventory Management System", 
                       layout="wide")

    # === LOAD CUSTOM CSS ===
    bimtech_custom_css()

    # === CHECK SAVED LOGIN ===
    check_saved_login()

    if st.session_state['token'] is None:
        login_screen()
    else:
        dashboard()

if __name__ == "__main__":
    main()
