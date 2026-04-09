# import streamlit as st
# import sys
# import os

# # allow import from backend
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# from backend.main import rewrite_email

# st.set_page_config(
#     page_title="Smart Email Rewriter",
#     page_icon="📧",
#     layout="wide"
# )

# st.title("📧 Smart Email Rewriter")
# st.write("Rewrite emails to sound professional and polite using AI.")

# # Sidebar controls
# st.sidebar.header("Email Context")

# recipient = st.sidebar.selectbox(
#     "Recipient Type",
#     ["Professor", "Manager", "Colleague", "Client"]
# )

# urgency = st.sidebar.selectbox(
#     "Urgency Level",
#     ["Normal", "Urgent"]
# )

# # Layout columns
# col1, col2 = st.columns(2)

# with col1:
#     st.subheader("✏️ Original Email")

#     email_input = st.text_area(
#         "Enter your email",
#         height=250,
#         placeholder="Type your email here..."
#     )

#     rewrite_button = st.button("Rewrite Email")

# with col2:
#     st.subheader("✨ AI Rewritten Email")

#     output_placeholder = st.empty()

# def clean_output(text):
#     return text.replace("<email>", "").replace("</email>", "").strip()

# if rewrite_button:

#     if email_input.strip() == "":
#         st.warning("Please enter an email.")
#     else:

#         with st.spinner("AI is rewriting your email..."):
#             rewritten = rewrite_email(email_input, recipient, urgency)
#             rewritten = clean_output(rewritten)

#         output_placeholder.success(rewritten)
#         st.code(rewritten, language="text")



#-------------------------
import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# from backend.main import rewrite_email

from backend.main import rewrite_email, explain_rewrite



if "rewritten_email" not in st.session_state:
    st.session_state.rewritten_email = ""

st.set_page_config(
    page_title="Smart Email Rewriter",
    page_icon="📧",
    layout="wide"
)

st.markdown("""
<style>
    /* Reset & base */
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Inter:wght@400;500&display=swap');
    .stApp {
        background: linear-gradient(135deg, #F0F4F8 0%, #E8F5E9 100%);
        font-family: 'Segoe UI', sans-serif;
    }

    /* Hide streamlit chrome */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    [data-testid="stToolbar"] {visibility: hidden;}

    /* Top navigation bar */
    .navbar {
        background-color: #FFFFFF;
        border-bottom: 1px solid #D1D5DB;
        padding: 16px 40px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        margin-bottom: 32px;
        border-radius: 0 0 12px 12px;
    }

    .navbar-brand {
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .navbar-title {
        font-size: 20px;
        font-weight: 700;
        color: #111827;
        margin: 0;
    }

    .navbar-subtitle {
        font-size: 13px;
        color: #6B7280;
        margin: 0;
    }

    .navbar-badge {
        background-color: #ECFDF5;
        color: #065F46;
        border: 1px solid #6EE7B7;
        border-radius: 999px;
        padding: 4px 14px;
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.03em;
    }

    /* Sidebar */
/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(135deg, #F0F4F8 0%, #E8F5E9 100%) !important;
    border-right: 1px solid #A7F3D0 !important;
    box-shadow: 4px 0 20px rgba(5, 150, 105, 0.10) !important;
    min-width: 250px !important;
    padding-top: 12px !important;
}

[data-testid="stSidebar"] .sidebar-header {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    letter-spacing: 0.15em !important;
    color: #059669 !important;
    text-transform: uppercase !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: linear-gradient(145deg, #ffffff, #f0f7f4) !important;
    border: 1px solid #A7F3D0 !important;
    border-top: 2px solid #6EE7B7 !important;
    border-radius: 12px !important;
    box-shadow: 3px 3px 8px rgba(5,150,105,0.08), -2px -2px 6px rgba(255,255,255,0.8) !important;
}

[data-testid="stSidebar"] label {
    font-size: 11px !important;
    font-weight: 700 !important;
    color: #059669 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
}

[data-testid="stSidebar"] .sidebar-header {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    letter-spacing: 0.1em !important;
    color: #059669 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #6EE7B7 !important;
    border-radius: 8px !important;
}

[data-testid="stSidebar"] label {
    font-size: 12px !important;
    font-weight: 600 !important;
    color: #374151 !important;
    letter-spacing: 0.04em !important;
    text-transform: uppercase !important;
}

[data-testid="stSidebar"] .sidebar-hint {
    font-size: 12px !important;
    color: #6B7280 !important;
    line-height: 1.6 !important;
}

[data-testid="stSidebarCollapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    background-color: #059669 !important;
    border-radius: 0 8px 8px 0 !important;
    box-shadow: 2px 2px 8px rgba(0,0,0,0.15) !important;
    z-index: 9999 !important;
}

[data-testid="stSidebarCollapsedControl"] button {
    background-color: #059669 !important;
    border: none !important;
    color: white !important;
}

[data-testid="collapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
}

[data-testid="stSidebarCollapsedControl"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span:not([data-baseweb]),
[data-testid="stSidebar"] .sidebar-header,
[data-testid="stSidebar"] .sidebar-hint {
    color: #111827 !important;
    visibility: visible !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #D1D5DB !important;
    border-radius: 8px !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] span,
[data-testid="stSidebar"] [data-baseweb="select"] div {
    color: #111827 !important;
    background-color: transparent !important;
}

section[data-testid="stSidebar"] {
    display: block !important;
    width: 250px !important;
    min-width: 250px !important;
    transform: none !important;
}

    .sidebar-header {
        font-size: 16px;
        font-weight: 700;
        color: #111827;
        margin-bottom: 4px;
    }

    .sidebar-divider {
        border: none;
        border-top: 1px solid #E5E7EB;
        margin: 16px 0;
    }

    .sidebar-hint {
        font-size: 12px;
        color: #6B7280 !important;
        line-height: 1.6;
    }
    
    /* Hero heading */
.hero {
    text-align: center;
    padding: 8px 20px 16px 20px;
}

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 100px;
    font-weight: 900;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    background: linear-gradient(135deg, #059669 0%, #0D9488 50%, #065F46 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    line-height: 1.1;
}

.hero-tagline {
    font-family: 'Inter', sans-serif;
    font-size: 13px;
    font-weight: 500;
    color: #6B7280;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    margin-top: 10px;
}

    /* Context badges */
    .badge-row {
        display: flex;
        gap: 10px;
        margin-bottom: 24px;
        flex-wrap: wrap;
    }

    .badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 6px 14px;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 600;
    }

    .badge-recipient {
        background-color: #EFF6FF;
        color: #1D4ED8;
        border: 1px solid #BFDBFE;
    }

    .badge-urgency-normal {
        background-color: #ECFDF5;
        color: #065F46;
        border: 1px solid #6EE7B7;
    }

    .badge-urgency-urgent {
        background-color: #FEF2F2;
        color: #991B1B;
        border: 1px solid #FECACA;
    }

    /* Cards */
    .card {
        background-color: #FFFFFF;
        border-radius: 16px;
        padding: 28px;
        border: 1px solid #E5E7EB;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.07);
        margin-bottom: 16px;
    }
.card-title {
    font-size: 12px;
    font-weight: 700;
    color: #059669;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 16px;
    padding-bottom: 10px;
    border-bottom: 2px solid #A7F3D0;
    display: inline-block;
}

    /* Output box */
 /* Output box */
.output-box {
    background: linear-gradient(145deg, #ffffff, #f0f7f4);
    border: 1px solid #A7F3D0;
    border-top: 3px solid #6EE7B7;
    border-radius: 20px;
    padding: 24px 28px;
    font-size: 14px;
    color: #1F2937;
    line-height: 1.85;
   min-height: 430px;
max-height: 430px;
    white-space: pre-wrap;
    box-shadow: 6px 6px 16px rgba(5,150,105,0.10), -4px -4px 12px rgba(255,255,255,0.85);
    transition: box-shadow 0.4s ease;
}

.output-box.has-content {
    animation: glowPulse 0.6s ease forwards;
}

@keyframes glowPulse {
    0%   { box-shadow: 6px 6px 16px rgba(5,150,105,0.10), -4px -4px 12px rgba(255,255,255,0.85); }
    50%  { box-shadow: 0 0 28px rgba(5,150,105,0.35), -4px -4px 12px rgba(255,255,255,0.85); }
    100% { box-shadow: 6px 6px 16px rgba(5,150,105,0.15), -4px -4px 12px rgba(255,255,255,0.85); }
}


/* Explanation box */
.explanation-box {
    background: linear-gradient(145deg, #ECFDF5, #D1FAE5);
    border: 1px solid #6EE7B7;
    border-left: 4px solid #059669;
    border-radius: 12px;
    padding: 16px 20px;
    margin-top: 16px;
    font-size: 13px;
    color: #065F46;
    line-height: 1.8;
}

.explanation-title {
    font-size: 11px;
    font-weight: 700;
    color: #059669;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 10px;
}


/* Copy button */
.copy-btn {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    margin-top: 12px;
    padding: 7px 18px;
    background-color: #ECFDF5;
    color: #059669;
    border: 1px solid #6EE7B7;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    letter-spacing: 0.03em;
    transition: all 0.2s ease;
}

.copy-btn:hover {
    background-color: #059669;
    color: #FFFFFF;
}

/* Column divider */
.col-divider {
    width: 1px;
    background: linear-gradient(180deg, transparent, #6EE7B7, transparent);
    margin: 0 auto;
    min-height: 400px;
}

    .output-empty {
        color: #9CA3AF;
        font-style: italic;
        font-size: 13px;
    }

/* Textarea container wrapper */
.stTextArea > div,
.stTextArea > div > div,
.stTextArea > div > div > div {
    border-radius: 20px !important;
    border: 1px solid #A7F3D0 !important;
    background: linear-gradient(145deg, #ffffff, #f0f7f4) !important;
    box-shadow: 6px 6px 16px rgba(5,150,105,0.10), -4px -4px 12px rgba(255,255,255,0.85) !important;
    overflow: hidden !important;
}

/* Kill the default focus ring and black border */
.stTextArea > div > div:focus-within,
.stTextArea > div > div > div:focus-within {
    border: 1px solid #059669 !important;
    box-shadow: 6px 6px 16px rgba(5,150,105,0.15), -4px -4px 12px rgba(255,255,255,0.85) !important;
    outline: none !important;
}

    /* Text area override */
 /* Text area override */
.stTextArea textarea {
    border-radius: 20px !important;
    border: none !important;
    font-size: 14px !important;
    color: #1F2937 !important;
    background: linear-gradient(145deg, #ffffff, #f0f7f4) !important;
    line-height: 1.7 !important;
    box-shadow: 6px 6px 16px rgba(5,150,105,0.10), -4px -4px 12px rgba(255,255,255,0.85) !important;
    padding: 16px 20px !important;
}

    /* Selectbox override */
    .stSelectbox label {
        color: #374151 !important;
        font-weight: 600 !important;
        font-size: 13px !important;
    }

    /* Button */
    .stButton > button {
        background-color: #059669 !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 12px 32px !important;
        font-size: 15px !important;
        font-weight: 600 !important;
        width: 100% !important;
        margin-top: 12px !important;
        box-shadow: 0 4px 12px rgba(5, 150, 105, 0.3) !important;
        transition: all 0.2s ease !important;
    }

    .stButton > button:hover {
        background-color: #047857 !important;
        box-shadow: 0 6px 16px rgba(5, 150, 105, 0.4) !important;
        transform: translateY(-1px) !important;
    }

    /* Warning */
    .stWarning {
        border-radius: 10px !important;
    }

    /* Spinner text */
    .stSpinner > div {
        color: #059669 !important;
    }
</style>
""", unsafe_allow_html=True)



# --- Sidebar ---
st.sidebar.markdown('<p class="sidebar-header">⚙️ Email Context</p>', unsafe_allow_html=True)
st.sidebar.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)

recipient = st.sidebar.selectbox(
    "Recipient Type",
    ["Professor", "Manager", "Colleague", "Client"]
)

urgency = st.sidebar.selectbox(
    "Urgency Level",
    ["Normal", "Urgent"]
)

language = st.sidebar.selectbox(
    "Output Language",
    ["English", "French", "German", "Hindi"]
)

st.sidebar.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
st.sidebar.markdown(
    '<p class="sidebar-hint">Adjust the context to tailor the tone and formality of the rewritten email.</p>',
    unsafe_allow_html=True
)

# --- Hero Heading ---
st.markdown("""
<div class="hero">
    <p class="hero-title">Rewordly</p>
    <p class="hero-tagline">AI · Professional  Multilingual  Email Rewriter · Powered by LLaMA 3.2</p>
</div>
""", unsafe_allow_html=True)

# --- Context badges ---
urgency_class = "badge-urgency-urgent" if urgency == "Urgent" else "badge-urgency-normal"
urgency_icon = "🔴" if urgency == "Urgent" else "🟢"

# st.markdown(f"""
# <div class="badge-row">
#     <span class="badge badge-recipient">👤 {recipient}</span>
#     <span class="badge {urgency_class}">{urgency_icon} {urgency}</span>
# </div>
# """, unsafe_allow_html=True)


st.markdown(f"""
<div class="badge-row">
    <span class="badge badge-recipient">👤 {recipient}</span>
    <span class="badge {urgency_class}">{urgency_icon} {urgency}</span>
    <span class="badge badge-recipient">🌐 {language}</span>
</div>
""", unsafe_allow_html=True)

# --- Columns ---
col1, divider, col2 = st.columns([10, 0.5, 10], gap="small")

with divider:
    st.markdown('<div class="col-divider"></div>', unsafe_allow_html=True)
with col1:
    #st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">✏️ Original Email</p>', unsafe_allow_html=True)

    email_input = st.text_area(
        label="",
        height=395,
        placeholder="Paste or type your email here...",
        label_visibility="collapsed"
    )

    rewrite_button = st.button("✨ Rewrite Email")
    #st.markdown('</div>', unsafe_allow_html=True)

with col2:
    #st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">✨ AI Rewritten Email</p>', unsafe_allow_html=True)

    output_placeholder = st.empty()
    output_placeholder.markdown("""
    <div class="output-box">
        <span class="output-empty">Your rewritten email will appear here once you click Rewrite Email...</span>
    </div>
    """, unsafe_allow_html=True)
    copy_placeholder = st.empty()
    explanation_placeholder = st.empty()

#    st.markdown('</div>', unsafe_allow_html=True)

# --- Send Email Section ---
if st.session_state.rewritten_email:
    st.markdown("---")
    send_button = st.button("📤 Send Rewritten Email")
    if send_button:
        from backend.email_sender import send_email
        with st.spinner("Sending email..."):
            result = send_email(st.session_state.rewritten_email, recipient)
        if result == "success":
            st.success("✅ Email sent successfully!")
        else:
            st.error(f"❌ Failed to send: {result.replace('error::', '')}")

# # --- Logic ---```python
# def clean_output(text):
#     return text.replace("<email>", "").replace("</email>", "").strip()

# if rewrite_button:
#     if email_input.strip() == "":
#         st.warning("⚠️ Please enter an email before rewriting.")
#     else:
#         with st.spinner("Rewriting your email..."):
#             # rewritten = rewrite_email(email_input, recipient, urgency)
#             rewritten = rewrite_email(email_input, recipient, urgency, language)

#         if rewritten == "too_short":
#             st.warning("⚠️ Your email is too short. Please add more detail.")
#         elif rewritten == "already_professional":
#             st.info("✅ Your email already sounds professional. No rewrite needed.")
#         else:
#         # if rewritten == "too_short":
#         #     st.warning("⚠️ Your email is too short. Please add more detail.")
#         # elif rewritten == "already_professional":
#         #     st.info("✅ Your email already sounds professional. No rewrite needed.")
#         # elif rewritten.startswith("error::"):
#         #     st.error(f"❌ Something went wrong: {rewritten.replace('error::', '')}. Please try again.")
#         # else:
#             rewritten = clean_output(rewritten)

#             output_placeholder.markdown(f"""
#             <div class="output-box has-content">{rewritten}</div>
#             """, unsafe_allow_html=True)

#             with st.spinner("Analyzing changes..."):
#                 explanation = explain_rewrite(email_input, rewritten, recipient, urgency)
#                 explanation = explanation.replace("<explanation>", "").replace("</explanation>", "").strip()

#             explanation_placeholder.markdown(f"""
#         <div class="explanation-box">
#             <p class="explanation-title">💡 What was improved</p>
#             {explanation}
#         </div>
#         """, unsafe_allow_html=True)

#         st.session_state.rewritten_email = rewritten

#         with st.spinner("Analyzing changes..."):
#             explanation = explain_rewrite(email_input, rewritten, recipient, urgency)
#             explanation = explanation.replace("<explanation>", "").replace("</explanation>", "").strip()

#         explanation_placeholder.markdown(f"""
#         <div class="explanation-box">
#             <p class="explanation-title">💡 What was improved</p>
#             {explanation}
#         </div>
#         """, unsafe_allow_html=True)

def clean_output(text):
    return text.replace("<email>", "").replace("</email>", "").strip()

if rewrite_button:
    if email_input.strip() == "":
        st.warning("⚠️ Please enter an email before rewriting.")
    else:
        with st.spinner("Rewriting your email..."):
            rewritten = rewrite_email(email_input, recipient, urgency, language)

        if rewritten == "too_short":
            st.warning("⚠️ Your email is too short. Please add more detail.")
        elif rewritten == "already_professional":
            st.info("✅ Your email already sounds professional. No rewrite needed.")
        else:
            rewritten = clean_output(rewritten)

            output_placeholder.markdown(f"""
            <div class="output-box has-content">{rewritten}</div>
            """, unsafe_allow_html=True)

            with st.spinner("Analyzing changes..."):
                explanation = explain_rewrite(email_input, rewritten, recipient, urgency)
                explanation = explanation.replace("<explanation>", "").replace("</explanation>", "").strip()

            explanation_placeholder.markdown(f"""
            <div class="explanation-box">
                <p class="explanation-title">💡 What was improved</p>
                {explanation}
            </div>
            """, unsafe_allow_html=True)

            st.session_state.rewritten_email = rewritten

# --- Send Email Section ---
# if st.session_state.rewritten_email:
#     st.markdown("---")
#     send_button = st.button("📤 Send Rewritten Email", key="send_email_btn")
#     if send_button:
#         from backend.email_sender import send_email
#         with st.spinner("Sending email..."):
#             result = send_email(st.session_state.rewritten_email, recipient)
#         if result == "success":
#             st.success("✅ Email sent successfully!")
#         else:
#             st.error(f"❌ Failed to send: {result.replace('error::', '')}")

# --- Send Email Section ---
if st.session_state.rewritten_email:
    st.markdown("---")
    st.markdown('<p class="card-title">📤 Send Rewritten Email</p>', unsafe_allow_html=True)
    recipient_email = st.text_input(
        "Recipient Email Address",
        placeholder="Enter recipient's email here...",
        key="recipient_email_input"
    )
    send_button = st.button("📤 Send Email", key="send_email_btn")
    if send_button:
        if recipient_email.strip() == "":
            st.warning("⚠️ Please enter a recipient email address.")
        elif "@" not in recipient_email or "." not in recipient_email:
            st.warning("⚠️ Please enter a valid email address.")
        else:
            from backend.email_sender import send_email
            with st.spinner("Sending email..."):
                result = send_email(st.session_state.rewritten_email, recipient_email)
            if result == "success":
                st.success(f"✅ Email sent successfully to {recipient_email}!")
            else:
                st.error(f"❌ Failed to send: {result.replace('error::', '')}")