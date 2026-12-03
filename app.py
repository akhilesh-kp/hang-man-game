
import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="Hangman Game",
    page_icon="🎮",
    layout="centered"
)

# Custom background and styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #141E30, #243B55);
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton > button {
    background-color: #8B5CF6;
    color: white;
    border-radius: 12px;
    border: none;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #6D28D9;
    color: white;
    border: 1px solid white;
}

.stTextInput input {
    background-color: #ffffff;
    color: #141E30;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Categories and words with hints
categories = {
    "Animals": {
        "elephant": "The largest land animal",
        "monkey": "An animal that loves climbing trees",
        "tiger": "A wild animal with black stripes",
        "giraffe": "An animal with a very long neck",
        "dolphin": "An intelligent sea animal",
        "bluewhale": "The largest sea animal"
    },

    "Fruits": {
        "mango": "A yellow fruit with a big seed",
        "apple": "A fruit that can be red or green",
        "banana": "A long yellow fruit",
        "orange": "A citrus fruit",
        "guava": "A fruit with pink or white flesh"
    },

    "Countries": {
        "india": "A country in South Asia",
        "japan": "A country famous for Mount Fuji",
        "brazil": "A country famous for football",
        "canada": "A country famous for maple syrup",
        "france": "A country famous for the Eiffel Tower",
        "russia": "The world's largest country"
    }
}


# Initialize a new game
def new_game():
    category = random.choice(list(categories.keys()))
    word = random.choice(list(categories[category].keys()))

    st.session_state.category = category
    st.session_state.word = word
    st.session_state.hint = categories[category][word]
    st.session_state.guessed = []
    st.session_state.lives = 6
    st.session_state.status = "playing"
    st.session_state.message = ""


# Initialize session
if "word" not in st.session_state:
    new_game()

if "message" not in st.session_state:
    st.session_state.message = ""


# Main heading
st.title("🎮 HANGMAN GAME")
st.write("Welcome! Guess the hidden word.")
st.divider()


# Category and hint
st.subheader("📂 Category: " + st.session_state.category)
st.info("💡 Hint: " + st.session_state.hint)


# Display hidden word
word = st.session_state.word
guessed = st.session_state.guessed

display = " ".join(
    letter if letter in guessed else "_"
    for letter in word
)

st.markdown(
    f"<h1 style='text-align:center; letter-spacing:10px;'>{display}</h1>",
    unsafe_allow_html=True
)


# Lives and guessed letters
col1, col2 = st.columns(2)

with col1:
    st.metric("❤️ Lives Remaining", st.session_state.lives)

with col2:
    st.metric("🔤 Letters Guessed", len(guessed))


st.write("**Your guessed letters:**",
         ", ".join(guessed).upper() if guessed else "None")

st.divider()


# Letter input
if st.session_state.status == "playing":

    with st.form("guess_form", clear_on_submit=True):

        guess = st.text_input(
            "Enter one letter",
            max_chars=1,
            placeholder="Type a letter..."
        )

        submitted = st.form_submit_button(
            "🎯 Guess Letter",
            use_container_width=True
        )

    if submitted:

        guess = guess.lower().strip()

        if not guess or not guess.isalpha():
            st.warning("Please enter one letter!")

        elif guess in st.session_state.guessed:
            st.warning("You already guessed that letter!")

        else:
            st.session_state.guessed.append(guess)

            if guess in word:
                st.session_state.message = "Correct guess! ✅"
            else:
                st.session_state.lives -= 1
                st.session_state.message = "Wrong guess! ❌"

            # Check winning condition
            if all(
                letter in st.session_state.guessed
                for letter in word
            ):
                st.session_state.status = "won"

            # Check losing condition
            elif st.session_state.lives == 0:
                st.session_state.status = "lost"

            st.rerun()


# Display feedback
if st.session_state.message:
    st.write(st.session_state.message)


# Winning result
if st.session_state.status == "won":
    st.balloons()
    st.success("🎉 YOU WON!")
    st.write("Correct word:", word.upper())


# Losing result
elif st.session_state.status == "lost":
    st.error("GAME OVER!")
    st.write("The correct word was:", word.upper())


# Restart game
st.divider()

if st.button("🔄 Restart Game", use_container_width=True):
    new_game()
    st.rerun()


st.caption("Thanks for playing! ❤️")
