import streamlit as st
import random

cards = {
    2: "2",
    3: "3",
    4: "4",
    5: "5",
    6: "6",
    7: "7",
    8: "8",
    9: "9",
    10: "10",
    11: "Jack",
    12: "Queen",
    13: "King",
    14: "Ace"
}

st.title("🃏 High Card Game")

if st.button("Draw Card"):
    player_card = random.randint(2, 14)
    computer_card = random.randint(2, 14)

    st.write(f"**Your Card:** {cards[player_card]}")
    st.write(f"**Computer's Card:** {cards[computer_card]}")

    if player_card > computer_card:
        st.success("🎉 You Win!")
    elif player_card < computer_card:
        st.error("💻 Computer Wins!")
    else:
        st.info("🤝 It's a Tie!")