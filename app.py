import streamlit as st
import os
import random
from dotenv import load_dotenv
from groq import Groq
from tavily import TavilyClient

load_dotenv()

# Initialize APIs
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# Page Config
st.set_page_config(page_title="ANVESHANA", page_icon="🔍", layout="wide")

# Session State
if "page" not in st.session_state:
    st.session_state.page = "landing"

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- LANDING PAGE ----------------
if st.session_state.page == "landing":
    st.markdown("<h1 style='text-align:center;'>🔍 ANVESHANA</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center;'>Autonomous Research Intelligence Platform</h3>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        if st.button("🚀 Get Started"):
            st.session_state.page = "login"
            st.rerun()

# ---------------- LOGIN PAGE ----------------
elif st.session_state.page == "login":
    st.subheader("🔐 Login with OTP")

    email = st.text_input("Enter Email")

    if st.button("Send OTP"):
        st.session_state.otp = str(random.randint(100000, 999999))
        st.info(f"Demo OTP: {st.session_state.otp}")

    otp_input = st.text_input("Enter OTP")

    if st.button("Verify OTP"):
        if otp_input == st.session_state.get("otp"):
            st.success("Login Successful!")
            st.session_state.page = "app"
            st.rerun()
        else:
            st.error("Invalid OTP")

# ---------------- MAIN APP ----------------
elif st.session_state.page == "app":

    st.title("🔍 ANVESHANA")

    # Sidebar History
    st.sidebar.title("📜 Research History")
    for i, q in enumerate(st.session_state.history):
        if st.sidebar.button(q, key=i):
            st.session_state.selected_query = q

    # Domain Selection
    domain = st.selectbox(
        "Select Research Domain",
        [
            "Technology",
            "Healthcare",
            "Business",
            "Education",
            "Finance",
            "Environment",
            "General"
        ]
    )

    advanced = st.toggle("🔧 Advanced Mode")

    query = st.text_input("Enter your research question")

    if st.button("Run Research"):
        if query.strip():

            st.session_state.history.append(query)

            with st.spinner("Fetching live data and analyzing..."):

                # 1. Live Search
                search = tavily.search(
                    query=f"{query} in {domain}",
                    max_results=7 if advanced else 4
                )

                context = search["results"]

                combined_text = "\n".join([r["content"] for r in context])

                # 2. AI Analysis
                response = groq_client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": "You are an expert research analyst."},
                        {
                            "role": "user",
                            "content": f"Using the following live research data:\n{combined_text}\n\nGenerate a structured research report with insights, trends, and conclusion."
                        }
                    ],
                    temperature=0.2,
                    max_tokens=1200 if advanced else 800,
                )

                result = response.choices[0].message.content

            st.markdown(result)

            st.markdown("---")
            st.success("✅ Research Completed")
