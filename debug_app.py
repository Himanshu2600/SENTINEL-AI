import streamlit as st
import pandas as pd
import sqlite3
import joblib
import os
import plotly.express as px

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION & THEME
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Sentinel AI | Financial Shield",
    layout="wide",
    page_icon="🛡️",
    initial_sidebar_state="expanded"
)

# Custom CSS for "Glassmorphism" and Premium Aesthetics
st.markdown("""
    <style>
    /* Main Background with Dark Gradient */
    .stApp {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        color: #ffffff;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: rgba(0, 0, 0, 0.4);
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Card/Metric Styling */
    div[data-testid="stMetric"] {
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 20px;
        border-radius: 15px;
        backdrop-filter: blur(5px);
        transition: transform 0.2s;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-5px);
        border-color: #00d2ff;
    }
    
    /* Headings */
    h1, h2, h3 {
        color: #ffffff !important;
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 700;
        text-shadow: 0 0 10px rgba(0, 210, 255, 0.5);
    }
    
    /* Custom divider */
    hr {
        border-color: rgba(255, 255, 255, 0.2);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. PATHS & RESOURCES
# -----------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Handle path diff whether running from src/ or root
if os.path.basename(BASE_DIR) == 'src':
    DB_PATH = os.path.join(os.path.dirname(BASE_DIR), 'sql', 'fraud_detection.db')
    MODEL_PATH = os.path.join(os.path.dirname(BASE_DIR), 'models', 'fraud_detection_pipeline.pkl')
else:
    DB_PATH = os.path.join(BASE_DIR, 'sql', 'fraud_detection.db')
    MODEL_PATH = os.path.join(BASE_DIR, 'models', 'fraud_detection_pipeline.pkl')

# -----------------------------------------------------------------------------
# 3. DATA LOADING
# -----------------------------------------------------------------------------
@st.cache_data
def load_data():
    if not os.path.exists(DB_PATH):
        st.error(f"❌ Database not found at {DB_PATH}")
        return pd.DataFrame()
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql("SELECT * FROM transactions", conn)
    except Exception as e:
        df = pd.DataFrame()
    finally:
        conn.close()
    return df

@st.cache_resource
def load_model():
    if os.path.exists(MODEL_PATH):
        try:
            return joblib.load(MODEL_PATH)
        except:
            return None
    return None

# -----------------------------------------------------------------------------
# 4. MAIN APPLICATION
# -----------------------------------------------------------------------------
def main():
    # Sidebar Branding
    with st.sidebar:
        st.title("🛡️ SENTINEL AI")
        st.caption("Advanced Financial Defense System")
        st.divider()
        page = st.radio("Navigate", 
            ["🔍 Dashboard", "📊 Data Explorer", "🧠 Risk Engine", "🚀 Project Journey"],
            index=0
        )
        st.divider()
        st.info("System Status: 🟢 Online")

    df = load_data()
    model = load_model()

    if df.empty:
        st.warning("⚠️ No data available. check database path.")
        return

    # --- DASHBOARD HOME ---
    if page == "🔍 Dashboard":
        st.title("Executive Overview")
        st.markdown("Real-time surveillance of transaction streams.")

        # KPI ROW
        col1, col2, col3, col4 = st.columns(4)
        total_txns = len(df)
        fraud_txns = df[df['is_fraud'] == 1]
        fraud_rate = (len(fraud_txns) / total_txns) * 100
        
        col1.metric("Total Volume", f"{total_txns:,}", "Transactions")
        col2.metric("Threats Detected", f"{len(fraud_txns):,}", "Fraud Cases", delta_color="inverse")
        col3.metric("Risk Level", f"{fraud_rate:.2f}%", "Global Average")
        col4.metric("Prevented Loss", f"${fraud_txns['transaction_amount'].sum():,.0f}", "USD")

        st.markdown("---")
        
        # CHARTS ROW
        c1, c2 = st.columns([2, 1])
        
        with c1:
            st.subheader("🚨 Temporal Attack Pattern")
            if 'transaction_time' in df.columns:
                df['hour'] = pd.to_datetime(df['transaction_time']).dt.hour
                hourly = df.groupby('hour')['is_fraud'].sum().reset_index()
                fig = px.area(hourly, x='hour', y='is_fraud', 
                            title="Fraud Frequency by Hour",
                            color_discrete_sequence=['#FF4B4B'])
                fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font={'color': 'white'})
                st.plotly_chart(fig, use_container_width=True)
                
        with c2:
            st.subheader("🌍 Threat Origins")
            loc_fraud = df.groupby('location')['is_fraud'].sum().nlargest(5).reset_index()
            fig2 = px.pie(loc_fraud, values='is_fraud', names='location', 
                          title="Top High-Risk Regions",
                          color_discrete_sequence=px.colors.sequential.RdBu)
            fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", font={'color': 'white'})
            st.plotly_chart(fig2, use_container_width=True)

    # --- RISK ENGINE (PREDICTION) ---
    elif page == "🧠 Risk Engine":
        st.title("⚡ AI Risk Scoring Engine")
        st.markdown("Analyze pending transactions using Random Forest & Heuristic Logic.")
        
        with st.container():
            st.markdown("### Transaction Parameters")
            c1, c2, c3, c4 = st.columns(4)
            with c1: amt = st.number_input("Amount ($)", 0.0, 50000.0, 1500.0)
            with c2: time_hr = st.slider("Time (Hour)", 0, 23, 2, help="0 = Midnight, 12 = Noon")
            with c3: loc = st.selectbox("Location", df['location'].unique())
            with c4: intl = st.toggle("International Transfer?", value=True)
            
            c5, c6, c7, c8 = st.columns(4)
            with c5: age = st.number_input("Customer Age", 18, 100, 35)
            with c6: acc_age = st.number_input("Account Age (Months)", 0, 120, 2)
            with c7: prev_fraud = st.number_input("Past Fraud Flags", 0, 10, 0)
            with c8: chn = st.selectbox("Channel", df['transaction_channel'].unique())

            if st.button("🛡️ ANALYZE RISK", type="primary", use_container_width=True):
                # 1. Rules Check
                risk_score = 0
                flags = []
                if amt > 2000: risk_score+=30; flags.append("Large Amount")
                if time_hr < 5: risk_score+=25; flags.append("High-Risk Time Window")
                if intl: risk_score+=20; flags.append("Cross-Border")
                if acc_age < 3: risk_score+=15; flags.append("New Account")
                
                # 2. ML Prediction
                ml_prob = 0.0
                if model:
                    try:
                        # Construct input matching training format
                        input_vector = pd.DataFrame([{
                            'transaction_amount': amt, 'customer_age': age, 'account_age_months': acc_age,
                            'is_international': int(intl), 'previous_fraud_count': prev_fraud,
                            'transaction_frequency_last_24h': 5, 'hour': time_hr,
                            'transaction_type': 'Transfer', 'transaction_channel': chn,
                            'merchant_category': 'Unknown', 'location': loc, 'device_type': 'Mobile'
                        }])
                        ml_prob = model.predict_proba(input_vector)[0][1]
                    except: pass
                
                # VISUALIZE RESULT
                st.divider()
                r1, r2 = st.columns(2)
                
                with r1:
                    st.metric("Rule-Based Risk Score", f"{risk_score}/100", f"{len(flags)} Flags")
                    if flags: st.error(f"Flags: {', '.join(flags)}")
                    else: st.success("No Heuristic Flags")
                    
                with r2:
                    st.metric("AI Confidence Score", f"{ml_prob:.1%}", "Probability of Fraud")
                    if ml_prob > 0.7 or risk_score > 70:
                        st.error("🚫 TRANSACTION BLOCKED: HIGH RISK DETECTED")
                    elif ml_prob > 0.4:
                        st.warning("⚠️ MANUAL REVIEW REQUIRED")
                    else:
                        st.success("✅ TRANSACTION APPROVED")

    # --- DATA EXPLORER ---
    elif page == "📊 Data Explorer":
        st.title("Data Lake Explorer")
        st.dataframe(df.head(100), use_container_width=True, height=600)

    # --- PROJECT JOURNEY ---
    elif page == "🚀 Project Journey":
        st.title("Project Architecture & Insights")
        st.image("https://img.freepik.com/free-vector/gradient-network-connection-background_23-2148879890.jpg", use_container_width=True)
        st.markdown("""
        ### Core Hypotheses Verified
        1.  **Temporal Clustering**: Fraudsters prefer 12AM-4AM windows. * Verified by EDA.*
        2.  **Velocity Checks**: High frequency bursts are better indicators than amount alone.
        
        ### Architecture
        - **Ingestion**: Python Scripts -> SQLite
        - **Processing**: Pandas, Scikit-Learn
        - **Modeling**: Random Forest (Recall Optimized)
        - **Deployment**: Streamlit Cloud
        """)

if __name__ == "__main__":
    main()
