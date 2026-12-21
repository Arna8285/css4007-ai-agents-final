
import streamlit as st
from src.finance_agent import run_finance_agent

st.set_page_config(
    page_title="AI Personal Finance Agent",
    page_icon="💰",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #f5f8f5;
    color: #24352b;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #245c43;
    letter-spacing: -1px;
}

.subtitle {
    color: #718078;
    font-size: 16px;
    margin-top: 8px;
}

.section-title {
    color: #245c43;
    font-weight: 700;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #e0ebe2;
    box-shadow: 0 3px 12px rgba(36, 92, 67, 0.05);
}

div[data-testid="stMetricLabel"] {
    color: #718078;
}

div[data-testid="stMetricValue"] {
    color: #245c43;
    font-weight: 750;
}

.stButton button {
    border-radius: 10px;
    font-weight: 650;
    min-height: 42px;
    transition: 0.2s;
}

.stButton button[kind="primary"] {
    background: #28734f;
    color: white;
    border: none;
}

.stButton button[kind="primary"]:hover {
    background: #205c3f;
    color: white;
}

.stButton button:hover {
    border-color: #28734f;
    color: #28734f;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border-radius: 16px;
    border-color: #e0ebe2;
}

div[data-testid="stProgressBar"] > div > div {
    background: #3c9568;
}

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    border-radius: 9px;
}

h1, h2, h3 {
    color: #245c43;
}

hr {
    border-color: #e0ebe2;
}

[data-testid="stSidebar"] {
    background: #edf4ee;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #245c43;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<div class="main-title">💰 AI Personal Finance Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Plan your savings. Manage your purchases. '
    'Reach your financial goals.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# Sidebar
st.sidebar.title("💼 Navigation")

st.sidebar.info(
    "Your personal AI financial assistant.\n\n"
    "Manage your savings, evaluate purchases "
    "and plan your financial future."
)

st.sidebar.markdown("**AI Model:** GPT-4o-mini")
st.sidebar.markdown("**Framework:** LangChain + LangGraph")
st.sidebar.divider()
st.sidebar.caption("CSS4007 Final Project | 2026")


# Financial information
st.header("📊 Financial Overview")

with st.container(border=True):
    col1, col2, col3 = st.columns(3)

    with col1:
        income = st.number_input(
            "Monthly income (KZT)",
            min_value=0,
            value=250000,
            step=10000
        )

    with col2:
        expenses = st.number_input(
            "Monthly expenses (KZT)",
            min_value=0,
            value=180000,
            step=10000
        )

    with col3:
        current_savings = st.number_input(
            "Current savings (KZT)",
            min_value=0,
            value=200000,
            step=10000
        )

    col4, col5 = st.columns(2)

    with col4:
        savings_goal = st.number_input(
            "Savings goal (KZT)",
            min_value=0,
            value=500000,
            step=10000
        )

    with col5:
        months = st.number_input(
            "Saving period (months)",
            min_value=1,
            value=6,
            step=1
        )


st.divider()


# Additional purchases
st.header("🛍️ Additional Purchases")

st.caption(
    "Optional: add purchases you are planning. "
    "Leave this section empty if you do not plan to buy anything."
)

if "purchase_ids" not in st.session_state:
    st.session_state.purchase_ids = []

if "next_purchase_id" not in st.session_state:
    st.session_state.next_purchase_id = 0


# Display existing purchases
for purchase_id in list(st.session_state.purchase_ids):

    with st.container(border=True):
        name_col, cost_col, remove_col = st.columns([3, 2, 1])

        with name_col:
            st.text_input(
                "Purchase name",
                key=f"purchase_name_{purchase_id}",
                placeholder="For example: Guitar"
            )

        with cost_col:
            st.number_input(
                "Purchase cost (KZT)",
                min_value=0,
                value=0,
                step=10000,
                key=f"purchase_cost_{purchase_id}"
            )

        with remove_col:
            st.write("")
            st.write("")

            if st.button(
                "🗑️ Remove",
                key=f"remove_purchase_{purchase_id}",
                use_container_width=True
            ):
                st.session_state.purchase_ids.remove(purchase_id)
                st.rerun()


# Add purchase
if st.button("＋ Add another purchase", use_container_width=True):
    new_id = st.session_state.next_purchase_id
    st.session_state.purchase_ids.append(new_id)
    st.session_state.next_purchase_id += 1
    st.rerun()


# Collect purchases
purchases = []

for purchase_id in st.session_state.purchase_ids:

    name = st.session_state.get(
        f"purchase_name_{purchase_id}", ""
    ).strip()

    cost = st.session_state.get(
        f"purchase_cost_{purchase_id}", 0
    )

    if name and cost > 0:
        purchases.append({
            "name": name,
            "cost": cost
        })


total_purchase_cost = sum(
    purchase["cost"] for purchase in purchases
)

if purchases:
    st.info(
        f"Added purchases: {len(purchases)} | "
        f"Total cost: {total_purchase_cost:,.0f} KZT"
    )
else:
    st.success("No additional purchases planned.")


st.divider()


# Savings calculation
monthly_savings = income - expenses

projected_savings = (
    current_savings
    - total_purchase_cost
    + monthly_savings * months
)


# Financial summary
st.header("💎 Your Financial Summary")

with st.container(border=True):

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Monthly Savings",
        f"{monthly_savings:,.0f} KZT"
    )

    m2.metric(
        "Projected Savings",
        f"{projected_savings:,.0f} KZT"
    )

    m3.metric(
        "Total Purchase Cost",
        f"{total_purchase_cost:,.0f} KZT"
    )

    if savings_goal > 0:

        actual_progress = max(
            0.0,
            projected_savings / savings_goal
        )

        st.progress(
            min(1.0, actual_progress)
        )

        st.caption(
            f"Savings goal progress: {actual_progress * 100:.1f}%"
        )

    if projected_savings >= savings_goal:
        st.success("Your projected savings reach your goal!")
    else:
        st.warning(
            f"You may be short of your goal by "
            f"{savings_goal - projected_savings:,.0f} KZT."
        )


st.divider()


# AI Financial Assistant
st.header("🤖 AI Financial Assistant")

st.write(
    "Let the AI agent analyze your finances "
    "and evaluate your planned purchases."
)

if st.button(
    "✨ Analyze My Finances",
    type="primary",
    use_container_width=True
):

    if purchases:

        purchase_description = ", ".join(
            f"{p['name']} ({p['cost']} KZT)"
            for p in purchases
        )

        purchase_information = (
            f"I want to buy these items: {purchase_description}. "
            f"The total purchase cost is {total_purchase_cost} KZT. "
            "Evaluate all these purchases together."
        )

    else:

        purchase_information = (
            "I have no additional purchases planned. "
            "Evaluate my savings goal without any purchases."
        )

    request = (
        f"I earn {income} KZT monthly, spend {expenses} KZT monthly, "
        f"have {current_savings} KZT in current savings, "
        f"and want to save for {months} months. "
        f"My savings goal is {savings_goal} KZT. "
        f"{purchase_information}"
    )

    with st.spinner("AI agent is analyzing your finances..."):

        try:
            response = run_finance_agent(request)

            st.session_state["agent_response"] = response
            st.session_state["agent_request"] = request

        except Exception as error:
            st.error(f"Something went wrong: {error}")


# AI response
if "agent_response" in st.session_state:

    st.subheader("💬 AI Agent Response")

    st.success("Analysis completed successfully!")

    st.write(st.session_state["agent_response"])

    with st.expander("View submitted request"):
        st.write(st.session_state["agent_request"])


st.divider()

st.caption(
    "AI Personal Finance Agent | CSS4007 Final Project | 2026"
)
