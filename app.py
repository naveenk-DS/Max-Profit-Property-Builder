import streamlit as st

# Building data
BUILDINGS = {
    "T": {"name": "Theatre", "time": 5, "earn": 1500},
    "P": {"name": "Pub", "time": 4, "earn": 1000},
    "C": {"name": "Commercial Park", "time": 10, "earn": 2000},
}

def maximize_profit(n):
    # dp[t] = max earnings at total build time t
    dp = [-1] * (n + 1)
    dp[0] = 0

    # track counts of buildings
    track = [{} for _ in range(n + 1)]
    track[0] = {"T": 0, "P": 0, "C": 0}

    for t in range(1, n + 1):
        for b in BUILDINGS:
            bt = BUILDINGS[b]["time"]
            earn = BUILDINGS[b]["earn"]

            if t >= bt and dp[t - bt] != -1:
                profit = dp[t - bt] + earn * (n - t)
                if profit > dp[t]:
                    dp[t] = profit
                    track[t] = track[t - bt].copy()
                    track[t][b] += 1

    # best result across all feasible times
    max_profit = 0
    best_track = {"T": 0, "P": 0, "C": 0}

    for t in range(n + 1):
        if dp[t] > max_profit:
            max_profit = dp[t]
            best_track = track[t]

    return max_profit, best_track

# ---------- STREAMLIT UI ----------

st.title("🏗️ Max Profit Property Builder")

n = st.number_input("Enter Time Units (n)", min_value=1, step=1)

if st.button("Calculate Maximum Profit"):
    profit, solution = maximize_profit(n)

    st.subheader("💰 Maximum Earnings")
    st.write(f"**${profit}**")

    st.subheader("🏢 Optimal Property Mix")
    st.write(f"**T:** {solution['T']}  "
             f"**P:** {solution['P']}  "
             f"**C:** {solution['C']}")

    st.subheader("📊 Breakdown")
    for b in solution:
        if solution[b] > 0:
            st.write(
                f"{BUILDINGS[b]['name']} × {solution[b]}"
                f" (Build Time: {BUILDINGS[b]['time']})"
            )
