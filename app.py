import streamlit as st
from pikmin_logic import match_pikmin
from emo_analyze import analyze_emotion
from spotify_recom import get_music_by_genre

st.title("🌱 Pikmin Mood Music Recommender")

user_input = st.text_input("How are you feeling today?")

if st.button("Get Recommendation"):
    if user_input:
        emotion = analyze_emotion(user_input)
        
        pikmin, genres = match_pikmin(emotion)

        st.subheader(f"You are a {pikmin.capitalize()} Pikmin 🌱")
        
        st.write("🎧 Recommended genres:")
        for genre in genres:
            st.markdown(f"- {genre}")

        st.subheader("🎧 Recommended Songs")
        for genre in genres:
            st.write(f"🔎 Genre: {genre}")

            try:
                songs = get_music_by_genre(genre)
                for song in songs:
                    st.write(f"• {song}")
            except Exception as e:
                st.write("⚠️ No songs found or API issue")

    else:
        st.write("Please enter your mood!")