import streamlit as st
import time
import random

st.title("⚗️ Rate of Reaction Game")

st.write("Test your chemistry instincts! Guess which setup reacts faster.")

# Game state setup
if "score" not in st.session_state:
    st.session_state.score = 0
if "round" not in st.session_state:
    st.session_state.round = 1

st.write(f"### Round {st.session_state.round}")
st.write(f"Score: {st.session_state.score}")

# Generate random reaction scenario
def generate_question():
    scenarios = [
        ("Higher temperature", "Lower temperature"),
        ("Powdered solid", "Large chunks"),
        ("Higher concentration", "Lower concentration"),
        ("Stirring", "Not stirred"),
        ("Catalyst present", "No catalyst"),
    ]
    return random.choice(scenarios)

if "q" not in st.session_state:
    st.session_state.q = generate_question()

option_a, option_b = st.session_state.q

st.write("Which reacts faster?")

choice = st.radio("Choose one:", [option_a, option_b])

if st.button("Submit Answer"):
    correct_answers = {
        "Higher temperature": "Higher temperature",
        "Powdered solid": "Powdered solid",
        "Higher concentration": "Higher concentration",
        "Stirring": "Stirring",
        "Catalyst present": "Catalyst present",
    }

    correct = correct_answers[option_a]

    if choice == correct:
        st.success("Correct! ⚡ Reaction rate increases due to more frequent effective collisions.")
        st.session_state.score += 1
    else:
        st.error(f"Wrong 😢 The faster reaction was: {correct}")

    st.session_state.round += 1
    st.session_state.q = generate_question()

    st.button("Next Round ▶️")

# Reset button
if st.button("Reset Game 🔄"):
    st.session_state.score = 0
    st.session_state.round = 1
    st.session_state.q = generate_question()
    st.rerun()
