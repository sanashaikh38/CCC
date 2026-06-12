# import streamlit as st
# import pandas as pd
# import plotly.express as px

# from routing import route_ticket

# # ----------------------------------
# # Page Config
# # ----------------------------------

# st.set_page_config(
#     page_title="AI Customer Support Intelligence Platform",
#     page_icon="🎯",
#     layout="wide"
# )

# # ----------------------------------
# # Styling
# # ----------------------------------

# st.markdown("""
# <style>
# .main {
#     padding-top: 1rem;
# }
# </style>
# """, unsafe_allow_html=True)

# # ----------------------------------
# # Session State
# # ----------------------------------

# if "history" not in st.session_state:
#     st.session_state.history = []

# # ----------------------------------
# # Header
# # ----------------------------------

# st.title("🎯 AI Customer Support Intelligence Platform")

# st.markdown("""
# Automated Ticket Routing • Priority Prediction • SLA Management • Support Analytics
# """)

# st.markdown("---")

# # ----------------------------------
# # Customer Information
# # ----------------------------------

# st.subheader("👤 Customer Information")

# col1, col2, col3 = st.columns(3)

# with col1:
#     customer_name = st.text_input(
#         "Customer Name"
#     )

# with col2:
#     customer_email = st.text_input(
#         "Customer Email"
#     )

# with col3:
#     customer_type = st.selectbox(
#         "Customer Type",
#         ["Regular", "Premium", "VIP"]
#     )

# if customer_type == "VIP":
#     st.success(
#         "⭐ VIP Customer Detected - Priority Escalation Enabled"
#     )

# st.markdown("---")

# # ----------------------------------
# # Complaint Input
# # ----------------------------------

# st.subheader("📝 Complaint Details")

# complaint = st.text_area(
#     "Describe the issue",
#     height=220
# )

# # ----------------------------------
# # Analyze Ticket
# # ----------------------------------

# if st.button("🔍 Analyze Complaint"):

#     if not complaint.strip():

#         st.warning(
#             "Please enter a complaint."
#         )

#     else:

#         result = route_ticket(
#             complaint
#         )

#         st.session_state.history.append({
#             "Customer": customer_name,
#             "Email": customer_email,
#             "Queue": result["queue"],
#             "Priority": result["priority"],
#             "Team": result["team"],
#             "SLA": result["sla"]
#         })

#         st.markdown("---")

#         st.subheader("🤖 AI Analysis Result")

#         c1, c2, c3, c4 = st.columns(4)

#         with c1:
#             st.metric(
#                 "Queue",
#                 result["queue"]
#             )

#         with c2:
#             st.metric(
#                 "Priority",
#                 result["priority"]
#             )

#         with c3:
#             st.metric(
#                 "Assigned Team",
#                 result["team"]
#             )

#         with c4:
#             st.metric(
#                 "Expected SLA",
#                 result["sla"]
#             )

#         st.info(
#             f"""
#             ### AI Recommendation

#             Route this ticket to **{result['team']}**.

#             Expected resolution time: **{result['sla']}**

#             Queue identified as: **{result['queue']}**
#             """
#         )

# # ----------------------------------
# # Analytics Section
# # ----------------------------------

# if len(st.session_state.history) > 0:

#     st.markdown("---")

#     st.subheader(
#         "📊 Support Analytics Dashboard"
#     )

#     history_df = pd.DataFrame(
#         st.session_state.history
#     )

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         st.metric(
#             "Tickets Processed",
#             len(history_df)
#         )

#     with col2:

#         high_count = len(
#             history_df[
#                 history_df["Priority"]
#                 .astype(str)
#                 .str.lower()
#                 == "high"
#             ]
#         )

#         st.metric(
#             "High Priority Tickets",
#             high_count
#         )

#     with col3:

#         most_common_queue = (
#             history_df["Queue"]
#             .value_counts()
#             .idxmax()
#         )

#         st.metric(
#             "Most Common Queue",
#             most_common_queue
#         )

#     st.markdown("---")

#     # -------------------------------
#     # Queue Distribution
#     # -------------------------------

#     st.subheader(
#         "📈 Queue Distribution"
#     )

#     queue_counts = (
#         history_df["Queue"]
#         .value_counts()
#         .reset_index()
#     )

#     queue_counts.columns = [
#         "Queue",
#         "Count"
#     ]

#     fig = px.pie(
#         queue_counts,
#         names="Queue",
#         values="Count",
#         hole=0.4,
#         title="Ticket Distribution by Queue"
#     )

#     st.plotly_chart(
#         fig,
#         use_container_width=True
#     )

#     st.markdown("---")

#     # -------------------------------
#     # Ticket History
#     # -------------------------------

#     st.subheader(
#         "📋 Ticket History"
#     )

#     st.dataframe(
#         history_df.iloc[::-1],
#         use_container_width=True
#     )

#     st.markdown("---")

#     # -------------------------------
#     # Download Report
#     # -------------------------------

#     csv = history_df.to_csv(
#         index=False
#     )

#     st.download_button(
#         label="⬇ Download Report",
#         data=csv,
#         file_name="ticket_report.csv",
#         mime="text/csv"
#     )
import streamlit as st
import pandas as pd
import plotly.express as px
import re

from routing import route_ticket

# ----------------------------------
# Page Config
# ----------------------------------

st.set_page_config(
    page_title="AI Customer Support Intelligence Platform",
    page_icon="🎯",
    layout="wide"
)

# ----------------------------------
# Styling
# ----------------------------------

st.markdown("""
<style>
.main {
    padding-top: 1rem;
}

.block-container {
    padding-top: 1rem;
}

h1, h2, h3 {
    color: #1f4e79;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# Email Regex
# ----------------------------------

EMAIL_REGEX = r"^[\w\.-]+@[\w\.-]+\.\w+$"

# ----------------------------------
# Session State
# ----------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

# ----------------------------------
# Header
# ----------------------------------

st.title("🎯 AI Customer Support Intelligence Platform")

st.markdown(
    "Automated Ticket Routing • Priority Prediction • SLA Management • Support Analytics"
)

st.markdown("---")

# ----------------------------------
# FORM SECTION
# ----------------------------------

st.subheader("👤 Customer & Complaint Details")

with st.form("ticket_form"):

    col1, col2, col3 = st.columns(3)

    with col1:
        customer_name = st.text_input("Customer Name *")

    with col2:
        customer_email = st.text_input("Customer Email *")

    with col3:
        customer_type = st.selectbox(
            "Customer Type",
            ["Regular", "Premium", "VIP"]
        )

    complaint = st.text_area(
        "Describe the issue *",
        height=180
    )

    submitted = st.form_submit_button("🔍 Analyze Complaint")

# ----------------------------------
# VALIDATION + PROCESSING
# ----------------------------------

if submitted:

    # Name validation
    if not customer_name.strip():
        st.error("❌ Customer Name is required!")
        st.stop()

    # Email validation
    if not customer_email.strip():
        st.error("❌ Email is required!")
        st.stop()

    if not re.match(EMAIL_REGEX, customer_email):
        st.error("❌ Please enter a valid email address (example: user@gmail.com)")
        st.stop()

    # Complaint validation
    if not complaint.strip():
        st.error("❌ Complaint description is required!")
        st.stop()

    # VIP message
    if customer_type == "VIP":
        st.success("⭐ VIP Customer Detected - Priority Escalation Enabled")

    # AI routing
    result = route_ticket(complaint)

    st.session_state.history.append({
        "Customer": customer_name,
        "Email": customer_email,
        "CustomerType": customer_type,
        "Queue": result["queue"],
        "Priority": result["priority"],
        "Team": result["team"],
        "SLA": result["sla"]
    })

    st.markdown("---")
    st.subheader("🤖 AI Analysis Result")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Queue", result["queue"])

    with c2:
        st.metric("Priority", result["priority"])

    with c3:
        st.metric("Assigned Team", result["team"])

    with c4:
        st.metric("Expected SLA", result["sla"])

    st.success(
        f"""
        **Routing Decision**  
        ➤ Team: **{result['team']}**  
        ➤ Queue: **{result['queue']}**  
        ➤ SLA: **{result['sla']}**
        """
    )

# ----------------------------------
# ANALYTICS DASHBOARD
# ----------------------------------

if st.session_state.history:

    st.markdown("---")
    st.subheader("📊 Support Analytics Dashboard")

    history_df = pd.DataFrame(st.session_state.history)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Tickets Processed", len(history_df))

    with col2:
        high_count = (history_df["Priority"].str.lower() == "high").sum()
        st.metric("High Priority Tickets", high_count)

    with col3:
        most_common_queue = history_df["Queue"].mode()[0]
        st.metric("Most Common Queue", most_common_queue)

    st.markdown("---")

    # Queue Distribution
    st.subheader("📈 Queue Distribution")

    queue_counts = history_df["Queue"].value_counts().reset_index()
    queue_counts.columns = ["Queue", "Count"]

    fig = px.pie(
        queue_counts,
        names="Queue",
        values="Count",
        hole=0.4,
        title="Ticket Distribution by Queue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # History Table
    st.subheader("📋 Ticket History")

    st.dataframe(
        history_df.iloc[::-1],
        use_container_width=True
    )

    # Download Report
    csv = history_df.to_csv(index=False)

    st.download_button(
        "⬇ Download Report",
        data=csv,
        file_name="ticket_report.csv",
        mime="text/csv"
    )