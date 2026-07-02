import streamlit as st
import requests

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="AI Email Assistant",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------
# CUSTOM CSS
# -------------------------------------------------
st.markdown("""
<style>
/* Base Font and Background Overrides */
html, body, [class*="css"] {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
}

.stApp {
    background-color: #FFFFFF !important;
}

.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
    max-width: 1200px;
}

/* Sidebar Styling: Deep Dark Minimalist */
section[data-testid="stSidebar"] {
    background-color: #111827 !important; /* Premium Dark Gray/Black */
    border-right: 1px solid #1F2937;
}

section[data-testid="stSidebar"] * {
    color: #E5E7EB !important;
}

/* Sidebar Custom List Items */
.feature-tag {
    display: flex;
    align-items: center;
    padding: 8px 12px;
    background-color: #1F2937;
    border-radius: 8px;
    margin-bottom: 8px;
    font-size: 14px;
}

/* Header Adjustments */
.header-container {
    margin-bottom: 2rem;
    padding-bottom: 1.5rem;
    border-bottom: 1px solid #E5E7EB;
}

.header-container h1 {
    font-size: 28px !important;
    font-weight: 700 !important;
    color: #111827 !important;
    margin: 0 0 4px 0 !important;
}

.header-container p {
    font-size: 15px !important;
    color: #6B7280 !important;
    margin: 0 !important;
}

/* Text Inputs, Textareas, and Selectboxes */
div[data-baseweb="textarea"], div[data-baseweb="input"], div[data-baseweb="select"] {
    border-radius: 8px !important;
    border: 1px solid #E5E7EB !important;
    background-color: #FAFAFA !important;
}

textarea, input {
    background-color: #FAFAFA !important;
    color: #111827 !important;
}

/* Premium Minimalist Button */
.stButton>button {
    width: 100%;
    height: 44px;
    border: none !important;
    border-radius: 8px !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    background-color: #2563EB !important; /* Clean Blue Action Button */
    color: white !important;
    transition: background-color 0.2s ease;
    margin-top: 10px;
}

.stButton>button:hover {
    background-color: #1D4ED8 !important;
    color: white !important;
}

/* Metrics Dashboard Cards */
div[data-testid="stMetric"] {
    background-color: #F9FAFB !important;
    border: 1px solid #F3F4F6 !important;
    padding: 14px !important;
    border-radius: 8px !important;
    box-shadow: none !important;
}

div[data-testid="stMetricLabel"] {
    color: #6B7280 !important;
    font-size: 12px !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

div[data-testid="stMetricValue"] {
    color: #111827 !important;
    font-size: 20px !important;
    font-weight: 600 !important;
}

/* Styled Alert/Status Boxes */
.stAlert {
    border-radius: 8px !important;
    border: 1px solid #E5E7EB !important;
}
            /* Text Area Styling */

.stTextArea textarea{
    color:#111827 !important;
    font-size:15px !important;
    font-weight:500 !important;
    line-height:1.7 !important;
    background:#FFFFFF !important;
}

/* Disabled textarea */

textarea:disabled{
    color:#111827 !important;
    -webkit-text-fill-color:#111827 !important;
    opacity:1 !important;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
with st.sidebar:
    st.write("")
    # Mimicking the round/clean agent icons in typingmind
    st.markdown("""
    <div style='display: flex; align-items: center; gap: 12px; margin-bottom: 25px;'>
        <img src="https://cdn-icons-png.flaticon.com/512/561/561127.png" width="40"/>
        <h2 style='margin:0; font-size: 20px; font-weight:600; color:white;'>AI Workspace</h2>
    </div>
    """, unsafe_allow_html=True)

    st.write("### AI Capabilities")
    st.markdown('<div class="feature-tag"> Email Classification</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-tag"> Priority Detection</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-tag"> Sentiment Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-tag"> Intelligence Summary</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.write("### Engine Status")
    st.info("""
    • Llama 3.1 
    • LangChain 
    • Groq API Acceleration
    """)

# -------------------------------------------------
# HEADER (Minimalist Clean Text Style)
# -------------------------------------------------
st.markdown("""
<div class="header-container">
    <h1>AI Email Assistant</h1>
    <p>Context-aware smart agent engine for professional communication analysis and generation.</p>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------
# INPUT SECTION
# -------------------------------------------------
left, right = st.columns([2, 1])

with left:
    st.markdown("### ✉ Compose Input")
    subject = st.text_input(
        "Subject Line",
        placeholder="e.g., Partnership Proposal Discussion"
    )
    body = st.text_area(
        "Email Body Context",
        height=240,
        placeholder="Paste your inbound or target email copy here..."
    )

with right:
    st.markdown("### ⚙ Configuration")
    tone = st.selectbox(
        "Agent Output Tone",
        ["Professional", "Friendly", "Formal", "Apologetic", "Confident", "Thankful"]
    )
    st.write("")
    generate = st.button("Generate Smart Reply")

# -------------------------------------------------
# API CALL & RESPONSE INTERFACE
# -------------------------------------------------
if generate:
    if subject.strip() == "" or body.strip() == "":
        st.warning("Please populate both the Subject and Email Body parameters before parsing.")
    else:
        payload = {
            "subject": subject,
            "body": body,
            "tone": tone
        }
        
        with st.spinner("Agent running workflows..."):
            # Replace with your actual live production API endpoints if deployed
            response = requests.post(
                "http://127.0.0.1:8000/generate",
                json=payload
            )

        if response.status_code == 200:
            data = response.json()
            st.success("Analysis complete.")
            
            st.markdown("### Metadata Analysis")
            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("Category Intent", data.get("category", "General"))
            with c2:
                st.metric("Priority Flag", data.get("priority", "Normal"))
            with c3:
                sentiment = data.get("sentiment", "Neutral")
                st.metric("Sentiment Polarity", sentiment)

            st.write("")
            
            # Split Layout for output
            out_left, out_right = st.columns([1.2, 1])
            with out_left:
                st.markdown("### Smart Summary")
                st.text_area(
                    "Extracted Core Context",
                    value=data.get("summary", ""),
                    height=150,
                    disabled=True
                )
            with out_right:
                st.markdown("### Strategic Insights")
                st.info(f"""
                **Classification Matrix:** Structure labeled as *{data.get("category","unassigned")}*.
                
                **Urgency Parameters:** Tracked priority indices flag this as *{data.get("priority","normal")} urgency*.
                """)

            st.write("")
            st.markdown("### ✉ Draft Output Generation")
            draft = data.get("draft", "")
            st.text_area(
                "Editable Generation Result",
                value=draft,
                height=240
            )

            # Clean Download Triggers
            st.download_button(
                "Download Assistant Generation (.txt)",
                data=draft,
                file_name="AI_Email_Reply.txt",
                use_container_width=False
            )
        else:
            st.error("Error communicating with downstream inference servers. Ensure FastAPI backend is online.")

st.write("")
st.divider()