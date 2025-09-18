import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Class Connect",
    page_icon="CC",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main > div {
        padding-top: 2rem;
    }
    
    .stButton > button {
        width: 100%;
        height: 3rem;
        border-radius: 0.5rem;
        font-weight: 600;
        font-size: 1rem;
        margin: 0.25rem 0;
    }
    
    .primary-button {
        background-color: #4F46E5 !important;
        color: white !important;
        border: none !important;
    }
    
    .primary-button:hover {
        background-color: #3730A3 !important;
    }
    
    .secondary-button {
        background-color: white !important;
        color: #374151 !important;
        border: 1px solid #D1D5DB !important;
    }
    
    .secondary-button:hover {
        background-color: #F9FAFB !important;
    }
    
    .app-header {
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .app-title {
        font-size: 2.5rem;
        font-weight: bold;
        color: #111827;
        margin-bottom: 0.5rem;
    }
    
    .app-subtitle {
        font-size: 1.1rem;
        color: #6B7280;
        margin-bottom: 2rem;
    }
    
    .app-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_view' not in st.session_state:
    st.session_state.current_view = 'login'

# Main app logic
def show_login():
    # Create centered container
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        # App header
        st.markdown("""
        <div class="app-header">
            <div class="app-icon">👥</div>
            <h1 class="app-title">Class Connect</h1>
            <p class="app-subtitle">Connect, collaborate, and succeed together</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Buttons
        if st.button("Get Started", key="get_started", help="Create your profile and find study groups"):
            st.session_state.current_view = 'profile_setup'
            st.rerun()
            
        if st.button("Demo Login", key="demo_login", help="Try the app with sample data"):
            st.session_state.current_view = 'dashboard'
            st.rerun()

def show_profile_setup():
    st.markdown("### Set Up Your Profile")
    st.write("Profile setup form will go here...")
    
    if st.button("← Back to Login"):
        st.session_state.current_view = 'login'
        st.rerun()

def show_dashboard():
    st.markdown("### Dashboard")
    st.write("Main dashboard will go here...")
    
    if st.button("← Back to Login"):
        st.session_state.current_view = 'login'
        st.rerun()

# Route to correct view
if st.session_state.current_view == 'login':
    show_login()
elif st.session_state.current_view == 'profile_setup':
    show_profile_setup()
elif st.session_state.current_view == 'dashboard':
    show_dashboard()