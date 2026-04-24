import streamlit as st

st.set_page_config(page_title="CARMEN Demo", layout="wide")

# ---------- STATE ----------
if "page" not in st.session_state:
    st.session_state.page = "home"

if "selected_goal" not in st.session_state:
    st.session_state.selected_goal = None

# ---------- STYLES ----------
st.markdown("""
<style>
.big-title {font-size:42px; font-weight:800; text-align:center; color:#4b2e83;}
.subtitle {font-size:20px; text-align:center; color:#555;}
.box {
    background:white; padding:24px; border-radius:18px;
    box-shadow:0px 4px 12px rgba(0,0,0,0.1); font-size:20px;
}
button {height:70px !important; font-size:20px !important; border-radius:15px;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big-title">CARMEN Demo</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Cognitive Assistance System</div>', unsafe_allow_html=True)

# ---------- DATA ----------
goals = {
    "Remember a Family Member": {
        "support": "Memory support",
        "steps": [
            "Show the photo",
            "Say the name clearly",
            "Share a memory",
            "Ask user to repeat"
        ],
        "robot": "This is Priya, your granddaughter. Let's say her name together: Priya."
    },
    "Take Medication": {
        "support": "Routine support",
        "steps": [
            "Remind time",
            "Show medicine",
            "Wait for confirmation",
            "Encourage"
        ],
        "robot": "It is time for your medicine. Please take the pill from the blue box."
    },
    "Make Tea": {
        "support": "Task guidance",
        "steps": [
            "Boil water",
            "Add tea bag",
            "Pour water",
            "Wait",
            "Add milk/sugar"
        ],
        "robot": "Let's make tea together. First, boil some water."
    }
}

# ---------- PAGE: HOME ----------
if st.session_state.page == "home":

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("### User Profile")
        st.markdown("""
        <div class="box">
        <b>Age:</b> 90<br>
        <b>Condition:</b> Mild cognitive impairment<br>
        <b>Needs:</b> Simple guidance + reassurance
        </div>
        """, unsafe_allow_html=True)

        st.write("### Select Goal")

        for goal in goals:
            if st.button(goal, use_container_width=True):
                st.session_state.selected_goal = goal
                st.session_state.page = "result"

    with col2:
        st.markdown('<div class="box">Select a goal to begin</div>', unsafe_allow_html=True)

# ---------- PAGE: RESULT ----------
elif st.session_state.page == "result":

    goal = st.session_state.selected_goal
    data = goals[goal]

    st.markdown(f"""
    <div class="box">
    <h2>{goal}</h2>
    <b>Support Type:</b> {data['support']}<br><br>
    <b>Steps:</b>
    <ol>
    {''.join([f"<li>{s}</li>" for s in data['steps']])}
    </ol>
    <b>Robot:</b><br>
    <span style="font-size:24px; color:#4b2e83;">{data['robot']}</span>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ Back"):
            st.session_state.page = "home"

    with col2:
        if st.button("Next ➡ (Give Feedback)"):
            st.session_state.page = "feedback"

# ---------- PAGE: FEEDBACK ----------
elif st.session_state.page == "feedback":

    st.markdown("### Feedback")

    satisfaction = st.slider("How satisfied was the user?", 1, 5, 3)
    completed = st.radio("Was the goal completed?", ["Yes", "Partially", "No"])

    if st.button("Submit Feedback"):
        st.success("Feedback recorded (static demo).")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ Back to Plan"):
            st.session_state.page = "result"

    with col2:
        if st.button("🏠 Back to Home"):
            st.session_state.page = "home"