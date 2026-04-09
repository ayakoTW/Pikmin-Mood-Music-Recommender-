# 🌱 AI-Powered Pikmin Mood Music Recommender

An AI-powered music recommendation app that maps user emotions to Pikmin characters and suggests matching music.

---

## 🚀 Features

* 🧠 Emotion classification using a lightweight machine learning model (scikit-learn)
* 🌱 Unique Pikmin-based emotion mapping system
* 🎧 Music recommendation based on mood and genre
* 💻 Interactive web interface built with Streamlit

---

## 🧠 How It Works

1. User inputs a sentence describing their mood
2. The system uses an ML model to classify emotion
3. Emotion is mapped to a Pikmin type
4. Each Pikmin corresponds to music genres
5. The app recommends songs from a curated dataset

---

## 🛠️ Tech Stack

* Python
* scikit-learn (NLP / ML model)
* Streamlit (UI)

---

## 📦 Project Structure

```
pikmin-music-recommender/
│
├── app.py               # Streamlit app (main entry)
├── pikmin_logic.py      # Emotion model + recommendation logic
├── emo_analyze.py       # Emotion analyzing logic
├── spotify_recom.py     # Songs recommendation using spotify API
└── README.md
```

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 💡 Future Improvements

* Integrate real-time music APIs (e.g. Spotify)
* Improve emotion classification with larger datasets or transformer models
* Add album art and interactive UI components
* Personalization based on user preferences

---

## 🎯 Motivation

This project explores how AI can enhance emotional experiences through music, combining affective computing with playful design inspired by Pikmin.

---

## 📸 Demo

*(Add screenshots here)*

---

## 🙌 Author

HUANG POLING
