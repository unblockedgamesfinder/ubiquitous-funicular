import streamlit as st
import pandas as pd
import plotly.express as px
import time

# 1. Page Configuration
st.set_page_config(
    page_title="Daniel Dahal - Pro Player",
    page_icon="⚽",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. Custom CSS for the "Cool" Factor
# This styles the title to be big and centers the text
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    h1 {
        text-align: center;
        color: #FFD700; /* Gold color for the name */
        font-family: 'Helvetica', sans-serif;
        font-size: 80px !important;
        text-shadow: 2px 2px 4px #000000;
        margin-bottom: 0px;
    }
    .subtitle {
        text-align: center;
        color: #ffffff;
        font-size: 30px;
        font-weight: 300;
        margin-top: -20px;
        margin-bottom: 40px;
        font-style: italic;
    }
    .stat-card {
        background-color: #262730;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Main Header UI
st.markdown("<h1>Daniel Dahal</h1>", unsafe_allow_html=True)
st.markdown('<p class="subtitle">The best soccer player in the world</p>', unsafe_allow_html=True)

st.divider()

# 4. Interactive Tabs UI
tab1, tab2, tab3 = st.tabs(["🔥 Player Profile", "📊 Career Stats", "📝 Contract"])

with tab1:
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Placeholder for an image (using a soccer emoji for now)
        st.markdown("""
            <div style="font-size: 150px; text-align: center; line-height: 1.5;">
            🏃‍♂️💨
            </div>
        """, unsafe_allow_html=True)
        
        if st.button("Cheer for Daniel! 📣", use_container_width=True):
            st.balloons()
            st.toast("The crowd goes wild! 🏟️")

    with col2:
        st.subheader("Attributes")
        # Create a Radar Chart (FIFA Style) using Plotly
        df = pd.DataFrame(dict(
            r=[99, 98, 95, 92, 97],
            theta=['Pace', 'Shooting', 'Passing', 'Dribbling', 'Physical']
        ))
        fig = px.line_polar(df, r='r', theta='theta', line_close=True, 
                            title="Player Attributes (0-99)")
        fig.update_traces(fill='toself', line_color='#FFD700')
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )
        st.plotly_chart(fig, use_container_width=True)

with tab2:
    # Displaying metrics in columns
    st.markdown("### Season 2025/2026")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Goals", "52", "+12")
    m2.metric("Assists", "28", "+5")
    m3.metric("Matches", "38", "100%")
    m4.metric("Trophies", "3", "🏆")
    
    st.progress(100, text="Ballon d'Or Probability")

with tab3:
    st.subheader("Contact Agent")
    with st.form("contact_form"):
        st.write("Send a transfer offer to Daniel Dahal")
        offer = st.slider("Transfer Offer ($ Millions)", 50, 500, 200)
        team = st.text_input("Interested Club")
        message = st.text_area("Message")
        
        submitted = st.form_submit_button("Submit Offer")
        if submitted:
            if offer < 250:
                st.error(f"Offer of ${offer}M is too low for the G.O.A.T! 😤")
            else:
                st.success(f"Offer sent to Daniel! See you at {team}! 🤝")
                st.snow()

# Footer
st.markdown("---")
st.caption("© 2026 Daniel Dahal Official Brand. Powered by Python.")