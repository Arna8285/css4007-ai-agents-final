
import streamlit as st
from src.finance_agent import run_finance_agent

st.set_page_config(
    page_title="AI Personal Finance Agent",
    page_icon="💰",
    layout="wide"
)

# Дизайн сайта
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef2ff 0%, #f8fafc 50%, #eff6ff 100%);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #1e3a8a;
    letter-spacing: -1px;
}

.subtitle {
    color: #64748b;
    font-size: 16px;
    margin-top: 5px;
}

.section-title {
    color: #1e3a8a;
    font-weight: 700;
}

div[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.9);
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #dbeafe;
    box-shadow: 0 4px 15px rgba(30, 64, 175, 0.06);
}

div[data-testid="stMetricLabel"] {
    color: #64748b;
}

div[data-testid="stMetricValue"] {
    color: #1e40af;
    font-weight: 700;
}

.stButton button {
    border-radius: 10px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton button[kind="primary"] {
    background: linear-gradient(90deg, #2563eb, #4f46e5);
    color: white;
    border: none;
}

.stButton button:hover {
    border-color: #2563eb;
    color: #1d4ed8;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.8);
    border-radius: 16px;
    border-color: #dbeafe;
}

div[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #3b82f6, #6366f1);
}

</style>
""", unsafe_allow_html=True)

# Заголовок
st.markdown(
    '<div class="main-title">💰 AI Personal Finance Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Plan your savings. Manage your purchases. Reach your financial goals.</div>',
    unsafe_allow_html=True
)

st.divider()

# Боковая панель
st.sidebar.title("💼 Navigation")
st.sidebar.info(
    "Your personal AI financial assistant.\n\n"
    "Manage your savings, evaluate purchases "
    "and plan your financial future."
)
st.sidebar.markdown("**AI Model:** GPT-4o-mini")
st.sidebar.markdown("**Framework:** LangChain + LangGraph")

# Финансовая информация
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

# Дополнительные покупки
st.header("🛍️ Additional Purchases")

st.caption(
    "This section is optional. Add purchases you are planning. "
    "If you do not plan to buy anything, simply leave this section empty."
)

# Храним уникальные ID покупок
if "purchase_ids" not in st.session_state:
    st.session_state.purchase_ids = []

if "next_purchase_id" not in st.session_state:
    st.session_state.next_purchase_id = 0

# Показываем добавленные покупки
for purchase_id in list(st.session_state.purchase_ids):

    with st.container(border=True):
        name_col, cost_col, remove_col = st.columns([3, 2, 1])

        with name_col:
            purchase_name = st.text_input(
                "Purchase name",
                key=f"purchase_name_{purchase_id}",
                placeholder="For example: Guitar"
            )

        with cost_col:
            purchase_cost = st.number_input(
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

# Добавление новой покупки
if st.button("＋ Add another purchase", use_container_width=True):
    new_id = st.session_state.next_purchase_id
    st.session_state.purchase_ids.append(new_id)
    st.session_state.next_purchase_id += 1
    st.rerun()

# Собираем заполненные покупки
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

# Расчёт накоплений
monthly_savings = income - expenses

projected_savings = (
    current_savings
    - total_purchase_cost
    + monthly_savings * months
)

# Финансовая сводка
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
        progress = max(
            0.0,
            min(1.0, projected_savings / savings_goal)
        )

        st.progress(progress)
        st.caption(
            f"Savings goal progress: {progress * 100:.1f}%"
        )

    if projected_savings >= savings_goal:
        st.success("Your projected savings reach your goal!")
    else:
        st.warning(
            f"You may be short of your goal by "
            f"{savings_goal - projected_savings:,.0f} KZT."
        )

st.divider()

# AI-ассистент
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
        f"have {current_savings} KZT in savings, and want to save "
        f"for {months} months. My savings goal is {savings_goal} KZT. "
        f"{purchase_information}"
    )

    with st.spinner("AI agent is analyzing your finances..."):
        try:
            response = run_finance_agent(request)

            st.session_state["agent_response"] = response
            st.session_state["agent_request"] = request

        except Exception as error:
            st.error(f"Something went wrong: {error}")

# Ответ AI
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
