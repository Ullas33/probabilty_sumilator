import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("🎲 Probability Simulator")
st.write("Simulate probability experiments and compare theoretical vs experimental results.")

# ── 1. Select Experiment ──────────────────────────────────────────────────────
experiment = st.selectbox("Select an experiment", ["Coin Flip", "Dice Roll"])

# ── 2. Choose Number of Trials ────────────────────────────────────────────────
trials = st.slider("Number of trials", min_value=10, max_value=10000, value=100, step=10)

# ── Run Simulation Button ─────────────────────────────────────────────────────
if st.button("▶ Run Simulation"):

    # ══════════════════════════════════════════════════════════════════════════
    # COIN FLIP
    # ══════════════════════════════════════════════════════════════════════════
    if experiment == "Coin Flip":

        # Simulate
        outcomes = np.random.choice(["Heads", "Tails"], size=trials)

        # Frequency count
        heads_count = np.sum(outcomes == "Heads")
        tails_count = np.sum(outcomes == "Tails")

        # Experimental probability
        heads_prob = heads_count / trials
        tails_prob = tails_count / trials

        # Theoretical probability
        theo_heads = 0.5
        theo_tails = 0.5

        # ── 3. Display Frequency and Probability ──────────────────────────────
        st.subheader("Results")

        col1, col2 = st.columns(2)
        col1.metric("Heads – Frequency", heads_count)
        col2.metric("Tails – Frequency", tails_count)

        col3, col4 = st.columns(2)
        col3.metric("Heads – Experimental P", round(heads_prob, 4))
        col4.metric("Tails – Experimental P", round(tails_prob, 4))

        # ── 4. Theoretical vs Experimental ────────────────────────────────────
        st.subheader("Theoretical vs Experimental Probability")

        results_df = pd.DataFrame({
            "Outcome":       ["Heads", "Tails"],
            "Theoretical":   [theo_heads, theo_tails],
            "Experimental":  [heads_prob, tails_prob],
        })
        st.dataframe(results_df, use_container_width=True)

        # Bar Chart
        x = np.arange(2)
        labels = ["Heads", "Tails"]
        theo_vals = [theo_heads, theo_tails]
        exp_vals  = [heads_prob, tails_prob]

        fig, ax = plt.subplots()
        ax.bar(x - 0.2, theo_vals, width=0.4, label="Theoretical", color="steelblue")
        ax.bar(x + 0.2, exp_vals,  width=0.4, label="Experimental", color="coral")
        ax.set_xticks(x)
        ax.set_xticklabels(labels)
        ax.set_ylabel("Probability")
        ax.set_title(f"Coin Flip – {trials} Trials")
        ax.legend()
        ax.set_ylim(0, 1)
        st.pyplot(fig)

        # Insight
        st.subheader("Insight")
        diff = abs(heads_prob - theo_heads)
        if diff < 0.05:
            st.success(f"✅ Experimental result is very close to theoretical (difference = {diff:.4f}). The more trials, the closer it gets to 0.5.")
        else:
            st.warning(f"⚠️ There is a difference of {diff:.4f} from theoretical. Try increasing the number of trials to see it converge to 0.5.")

    # ══════════════════════════════════════════════════════════════════════════
    # DICE ROLL
    # ══════════════════════════════════════════════════════════════════════════
    elif experiment == "Dice Roll":

        # Simulate
        outcomes = np.random.randint(1, 7, size=trials)

        # Frequency count
        faces = [1, 2, 3, 4, 5, 6]
        frequencies = [np.sum(outcomes == f) for f in faces]
        exp_probs   = [freq / trials for freq in frequencies]
        theo_prob   = 1 / 6  # same for all faces

        # ── 3. Display Frequency and Probability ──────────────────────────────
        st.subheader("Results")

        results_df = pd.DataFrame({
            "Face":          faces,
            "Frequency":     frequencies,
            "Experimental P": [round(p, 4) for p in exp_probs],
            "Theoretical P":  [round(theo_prob, 4)] * 6,
        })
        st.dataframe(results_df, use_container_width=True)

        # ── 4. Theoretical vs Experimental ────────────────────────────────────
        st.subheader("Theoretical vs Experimental Probability")

        x = np.arange(6)
        theo_vals = [theo_prob] * 6

        fig, ax = plt.subplots()
        ax.bar(x - 0.2, theo_vals,  width=0.4, label="Theoretical", color="steelblue")
        ax.bar(x + 0.2, exp_probs,  width=0.4, label="Experimental", color="coral")
        ax.set_xticks(x)
        ax.set_xticklabels([f"Face {f}" for f in faces])
        ax.set_ylabel("Probability")
        ax.set_title(f"Dice Roll – {trials} Trials")
        ax.legend()
        ax.set_ylim(0, 0.5)
        st.pyplot(fig)

        # Distribution line chart
        st.subheader("Frequency Distribution")
        fig2, ax2 = plt.subplots()
        ax2.plot(faces, frequencies, marker="o", color="coral", label="Experimental Frequency")
        ax2.axhline(trials / 6, color="steelblue", linestyle="--", label=f"Expected ({trials/6:.1f})")
        ax2.set_xlabel("Dice Face")
        ax2.set_ylabel("Frequency")
        ax2.set_title("Frequency per Face")
        ax2.set_xticks(faces)
        ax2.legend()
        st.pyplot(fig2)

        # Insight
        st.subheader("Insight")
        max_diff = max([abs(p - theo_prob) for p in exp_probs])
        if max_diff < 0.03:
            st.success(f"✅ Results are very close to the theoretical probability of {theo_prob:.4f}. Great simulation!")
        else:
            st.warning(f"⚠️ Max deviation from theoretical = {max_diff:.4f}. Increase the number of trials for a more uniform distribution.")