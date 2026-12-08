import random
import streamlit as st


def new_game():
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.guesses = []
    st.session_state.finished = False


if "secret_number" not in st.session_state:
    new_game()

st.title("🎯 Number Guessing Game")
st.write("I'm thinking of a number between 1 and 100! Let's see how many tries you need.")

with st.form("guess_form", clear_on_submit=True):
    guess = st.number_input(
        "Your guess:",
        min_value=1,
        max_value=100,
        step=1,
        value=None,
        placeholder="Type a number from 1 to 100"
    )
    submit = st.form_submit_button("Guess", disabled=st.session_state.finished)

if submit and guess is not None:
    st.session_state.attempts += 1

    if guess < st.session_state.secret_number:
        st.session_state.guesses.append(f"{guess} → ⬆️ Try a higher number")
    elif guess > st.session_state.secret_number:
        st.session_state.guesses.append(f"{guess} → ⬇️ Try a lower number")
    else:
        st.session_state.guesses.append(f"{guess} → ✅ Correct!")
        st.session_state.finished = True
        st.balloons()

if st.session_state.finished:
    st.success(f"🎉 Congratulations, you got it in {st.session_state.attempts} tries!")
elif st.session_state.guesses:
    st.info(st.session_state.guesses[-1])

st.metric("Attempts", st.session_state.attempts)

if st.session_state.guesses:
    st.write("**Your guess history:**")
    for line in reversed(st.session_state.guesses):
        st.write(line)

if st.button("🔄 New game"):
    new_game()
    st.rerun()