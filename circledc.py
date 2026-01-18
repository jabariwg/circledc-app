import streamlit as st
import pandas as pd
import random
import uuid
from datetime import datetime, timedelta

st.set_page_config(page_title="CIRCLE-DC App", layout="wide", page_icon="♻️")

# ==========================================
# 1. BACKEND SIMULATION (The "Engine")
# ==========================================

# Configuration
REGIONS = ["US-East (Ashburn)", "US-West (Santa Clara)", "EU-Central (Frankfurt)", "APAC (Singapore)"]
COMPANY_TYPES = ["Hyperscaler", "Colocation Provider", "Enterprise Banking", "AI Startup"]
COMPANY_NAMES = ["TerraSystems", "GreenCloud", "NexusLabs", "OrbitCompute", "StrataData", "EcoFlow", "GlobalNet", "FutureLogic"]
CATEGORIES = {
    "Compute": ["GPU H100 SXM", "CPU Sapphire Rapids", "DDR5 64GB DIMM", "100Gb SmartNIC"],
    "Liquid Cooling (TCS)": ["Coolant (PG25)", "Manifold (Vertical)", "Cold Plate (Copper)", "CDU Unit"],
    "Power": ["3kW Titanium PSU", "Li-Ion BBU Shelf", "Bus Bar (Copper)", "Lead-Acid Battery"],
    "Storage": ["NVMe SSD 8TB", "Helium HDD 20TB", "Tape Cartridge LTO-9"],
    "Rack Infra": ["OCP Open Rack V3", "Cable Management Arm", "Rear Door Heat Exchanger"]
}

class Asset:
    def __init__(self, name, category, condition, region, owner):
        self.id = str(uuid.uuid4())[:6]
        self.name = name
        self.category = category
        self.condition = condition
        self.region = region
        self.owner = owner
        self.qty = random.randint(5, 500) if "Coolant" in name else random.randint(1, 50)
        self.carbon_saved = random.randint(50, 2000) # kg CO2e
        self.listing_date = datetime.now() - timedelta(days=random.randint(0, 30))

class ConsortiumBackend:
    def __init__(self):
        self.members = []
        self.listings = []
        self.user_company = "TerraSystems"
        self.user_region = "US-East (Ashburn)"
        self._initialize_data()

    def _initialize_data(self):
        # Generate 100 Fake Member Companies
        for i in range(100):
            name = f"{random.choice(COMPANY_NAMES)} {random.randint(100,999)}"
            c_type = random.choice(COMPANY_TYPES)
            region = random.choice(REGIONS)
            self.members.append({"name": name, "type": c_type, "region": region})
            
            # Generate Random Inventory for them
            for _ in range(random.randint(1, 5)):
                cat = random.choice(list(CATEGORIES.keys()))
                item = random.choice(CATEGORIES[cat])
                cond = random.choice(["New (Open Box)", "Refurbished (Grade A)", "Recycle (Scrap)", "Needs Lab Test"])
                self.listings.append(Asset(item, cat, cond, region, name))

    def get_listings(self, category_filter=None):
        if category_filter:
            return [x for x in self.listings if x.category == category_filter]
        return self.listings

    def add_listing(self, name, category, qty, condition):
        new_asset = Asset(name, category, condition, self.user_region, self.user_company)
        new_asset.qty = qty
        self.listings.insert(0, new_asset)
        return new_asset

# Initialize Session State
if 'backend' not in st.session_state:
    st.session_state.backend = ConsortiumBackend()

backend = st.session_state.backend

# ==========================================
# 2. FRONTEND UI (The "Interface")
# ==========================================

# --- SIDEBAR: PROFILE ---
with st.sidebar:
    st.title("♻️ CIRCLE-DC")
    st.markdown("### User Profile")
    st.write(f"**User:** Alex (Ops Lead)")
    st.write(f"**Org:** {backend.user_company}")
    st.write(f"**Region:** {backend.user_region}")
    st.divider()
    
    st.markdown("### Network Pulse")
    col1, col2 = st.columns(2)
    col1.metric("Members", "100")
    col2.metric("Listings", len(backend.listings))
    st.metric("Consortium CO2e Saved", "12,450 Tons", "+5%")
    
    st.info("🚛 **Logistics Alert:** Next 'Milk Run' pickup in your region is **Tuesday**.")

# --- MAIN DASHBOARD ---
st.title("Consortium Resource Engine")
st.markdown("Select an asset category to view circular services, compliance checks, and marketplace listings.")

# Top Navigation Tabs
tabs = st.tabs(["🏠 Dashboard", "💧 Liquid Cooling (TCS)", "💻 Compute & Silicon", "⚡ Power & Energy", "📦 Storage"])

# --- TAB 1: DASHBOARD ---
with tabs[0]:
    st.subheader("Your Action Items")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.error("🔴 **Compliance Risk**")
        st.write("200L Glycol in Row 4 expires in 14 days.")
        st.button("Resolve Issue", key="d1")
    with c2:
        st.success("🟢 **Marketplace Match**")
        st.write("Your request for 'H100 SXM' was found at Member-88.")
        st.button("View Offer", key="d2")
    with c3:
        st.warning("🟡 **Pending Manifest**")
        st.write("Shipment #4022 waiting for driver signature.")
        st.button("Sign Digital Manifest", key="d3")
    
    st.divider()
    st.subheader("Global Marketplace Ticker")
    # Quick view of recent items
    df_all = pd.DataFrame([vars(x) for x in backend.listings[:10]])
    st.dataframe(df_all[['name', 'condition', 'region', 'qty', 'owner']], hide_index=True, width="stretch")

# --- TAB 2: LIQUID COOLING (Focus Area) ---
with tabs[1]:
    st.markdown("## 💧 Liquid Cooling Management")
    st.markdown("Manage fluids, loops, and manifolds. Prioritize **reuse** and **purification** over disposal.")
    
    # 1. Service Menu (The "Metro Style" Buttons)
    st.subheader("🛠️ Select Service Workflow")
    sc1, sc2, sc3, sc4 = st.columns(4)
    
    with sc1:
        st.info("🧪 **Lab Analysis**")
        st.caption("Test fluid viability.")
        st.button("Request Test Kit ($150)")
        
    with sc2:
        st.success("🏦 **Fluid Banking**")
        st.caption("Deposit surplus fluid.")
        st.button("Deposit to Reserve")
        
    with sc3:
        st.warning("♻️ **Filtration Service**")
        st.caption("On-site dialysis truck.")
        st.button("Schedule Truck")
        
    with sc4:
        st.error("☠️ **Hazmat Disposal**")
        st.caption("Certified destruction.")
        st.button("Create Manifest")

    st.divider()

    # 2. The Exchange (Marketplace)
    st.subheader("🛒 Consortium Exchange: Liquid Cooling")
    
    # Filter for Liquid Cooling items
    liquid_items = backend.get_listings("Liquid Cooling (TCS)")
    df_liquid = pd.DataFrame([vars(x) for x in liquid_items])
    
    # Marketplace View
    col_list, col_add = st.columns([3, 1])
    
    with col_list:
        st.write(f"Found {len(liquid_items)} listings in network.")
        
        # Display as a clean table
        # Highlight "Local" items
        df_liquid['Local Pickup?'] = df_liquid['region'].apply(lambda x: "✅ YES" if x == backend.user_region else "✈️ Freight")
        
        st.dataframe(
            df_liquid[['name', 'qty', 'condition', 'owner', 'region', 'Local Pickup?']], 
            hide_index=True, 
            width="stretch"
        )

    with col_add:
        st.markdown("### ➕ List Surplus")
        with st.form("add_liquid"):
            item_name = st.selectbox("Item Type", CATEGORIES["Liquid Cooling (TCS)"])
            qty = st.number_input("Quantity / Liters", min_value=1, value=100)
            cond = st.selectbox("Condition", ["Refurbished (Grade A)", "Used - Needs Filter", "Hazardous-Wet"])
            submitted = st.form_submit_button("Post to Network")
            if submitted:
                backend.add_listing(item_name, "Liquid Cooling (TCS)", qty, cond)
                st.toast(f"Listed {qty}x {item_name} successfully!", icon="✅")
                st.rerun()

# --- TAB 3: COMPUTE (Simplified) ---
with tabs[2]:
    st.markdown("## 💻 Compute & Silicon")
    st.write("Secure wipe and resell high-value compute assets.")
    
    # Simulated metrics for compute
    m1, m2, m3 = st.columns(3)
    m1.metric("Avg H100 Resale Price", "$28,000", "+2%")
    m2.metric("Consortium Demand", "Very High", "Critical")
    m3.metric("Your Inventory Value", "$145,000")
    
    st.divider()
    
    # Compute Marketplace
    compute_items = backend.get_listings("Compute")
    df_compute = pd.DataFrame([vars(x) for x in compute_items])
    st.dataframe(df_compute[['name', 'qty', 'condition', 'region', 'owner']], hide_index=True, width="stretch")

# --- TAB 4: POWER (Safety Focus) ---
with tabs[3]:
    st.markdown("## ⚡ Power & Energy Storage")
    st.error("⚠️ **Safety Notice:** Lithium-Ion Batteries require DOT Class 9 certification for shipping.")
    
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("### Available Services")
        st.button("🔋 Grid Storage Repurposing (Second Life)")
        st.button("🔥 Pyrometallurgy Recycling (Smelting)")
    
    with col_b:
        st.markdown("### Logistics")
        st.button("📦 Order Fire-Proof Crates")
        st.button("🚛 Book Hazmat Carrier")

# --- FOOTER ---
st.divider()
st.caption("CIRCLE-DC Prototype v0.1 | Powered by Consortium Logic | © 2025 Open Sustainability Standard")