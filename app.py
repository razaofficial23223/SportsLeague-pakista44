
import streamlit as st
import sqlite3
import os

st.set_page_config(
    page_title="Sports League Management",
    page_icon="🏆",
    layout="wide"
)

DB_PATH = os.path.join(os.path.dirname(__file__), "sports_league.db")

def get_data(query):
    conn = sqlite3.connect(DB_PATH)
    result = conn.execute(query).fetchone()
    conn.close()
    return result[0] if result else 0

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
[data-testid="stSidebar"] {
    background-color: #10243a;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.metric-card {
    background: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🏆 SPORTS LEAGUE")
st.sidebar.caption("Professional Match Center")

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Player Registration",
        "Team Management",
        "Match Management",
        "Live Scorecard",
        "Player Performance",
        "Cricket Analytics",
        "Football Analytics",
        "League Standings"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Sports League System v1.0")

if page == "Dashboard":

    st.title("🏆 Sports League Management")
    st.caption("Professional Sports & Match Management Center")

    players = get_data("SELECT COUNT(*) FROM players")
    teams = get_data("SELECT COUNT(*) FROM teams")
    matches = get_data("SELECT COUNT(*) FROM matches")
    cricket = get_data("SELECT COUNT(*) FROM matches WHERE sport='Cricket'")
    football = get_data("SELECT COUNT(*) FROM matches WHERE sport='Football'")

    c1, c2, c3 = st.columns(3)

    c1.metric("👤 Total Players", players)
    c2.metric("🛡️ Total Teams", teams)
    c3.metric("🏏 Total Matches", matches)

    st.divider()
    st.subheader("Sports Overview")

    c1, c2 = st.columns(2)
    c1.metric("🏏 Cricket Matches", cricket)
    c2.metric("⚽ Football Matches", football)

    st.divider()
    st.info("Welcome! Use the sidebar to manage players, teams and matches.")


elif page == "Player Registration":

    st.title("👤 Player Registration")
    st.caption("Register Cricket and Football Players")

    sport = st.selectbox("Select Sport", ["Cricket", "Football"])

    positions = (
        ["Batsman", "Bowler", "All-Rounder", "Wicketkeeper"]
        if sport == "Cricket"
        else ["Goalkeeper", "Defender", "Midfielder", "Forward"]
    )

    with st.form("player_registration", clear_on_submit=True):

        name = st.text_input("Player Full Name")
        age = st.number_input("Age", min_value=1, max_value=70, value=18)
        team = st.text_input("Team Name")
        position = st.selectbox("Player Position", positions)
        jersey = st.number_input("Jersey Number", min_value=0, value=0)

        submitted = st.form_submit_button(
            "💾 Register Player",
            use_container_width=True
        )

        if submitted:
            if not name.strip() or not team.strip():
                st.error("Enter Player Name and Team Name.")
            else:
                conn = sqlite3.connect(DB_PATH)
                conn.execute("""
                    INSERT INTO players
                    (name, age, team, sport, position, jersey_number)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (name.strip(), age, team.strip(), sport, position, jersey))
                conn.commit()
                conn.close()
                st.success("Player Registered Successfully!")

    st.divider()
    st.subheader("📋 Registered Players")

    conn = sqlite3.connect(DB_PATH)
    players = conn.execute("""
        SELECT id, name, age, team, sport, position, jersey_number
        FROM players ORDER BY id DESC
    """).fetchall()
    conn.close()

    if players:
        st.dataframe(players, use_container_width=True)
    else:
        st.info("No players registered yet.")

elif page == "Team Management":
    st.title("🛡️ Team Management")
    st.info("Team management form will be added in the next step.")

elif page == "Match Management":
    st.title("📅 Match Management")
    st.info("Cricket and Football match forms will be added in the next step.")

elif page == "Live Scorecard":
    st.title("📊 Live Scorecard")
    st.info("Live scorecard will be added in the next step.")

elif page == "Player Performance":
    st.title("⭐ Player Performance")
    st.info("Player performance forms will be added in the next step.")

elif page == "Cricket Analytics":
    st.title("🏏 Cricket Analytics")
    st.info("Cricket analytics will be added in the next step.")

elif page == "Football Analytics":
    st.title("⚽ Football Analytics")
    st.info("Football analytics will be added in the next step.")

elif page == "League Standings":
    st.title("🏆 League Standings")
    st.info("League standings will be added in the next step.")
