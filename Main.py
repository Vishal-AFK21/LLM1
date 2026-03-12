import streamlit as st
from textblob import TextBlob
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import pandas as pd
import random

st.set_page_config(page_title="Mental Health Analyzer", page_icon="🧠")

st.title("🧠 Mental Health Text Analyzer")
st.write("Analyze your mood and emotions using NLP")

# Sidebar
st.sidebar.header("Mental Health Tips")
st.sidebar.write("✔ Exercise regularly")
st.sidebar.write("✔ Maintain good sleep")
st.sidebar.write("✔ Talk to friends")
st.sidebar.write("✔ Practice meditation")

# User input
text = st.text_area("Enter how you feel today")

# Buttons layout
col1, col2, col3 = st.columns(3)

analyze = col1.button("Analyze Mood")
clear = col2.button("Clear")
motivate = col3.button("Motivate Me")

# Analyze Mood
if analyze:

    if text.strip() != "":

        blob = TextBlob(text)
        polarity = blob.sentiment.polarity

        st.subheader("Mood Result")

        if polarity > 0:
            mood = "Positive 😊"
            st.success(mood)
        elif polarity == 0:
            mood = "Neutral 😐"
            st.info(mood)
        else:
            mood = "Negative 😔"
            st.error(mood)

        st.write("Sentiment Score:", polarity)

        # Mood meter
        st.subheader("Mood Meter")
        st.progress((polarity + 1) / 2)

        # Emotion detection
        emotion = "Neutral"

        if "happy" in text.lower():
            emotion = "Happy 😊"
        elif "sad" in text.lower():
            emotion = "Sad 😔"
        elif "angry" in text.lower():
            emotion = "Angry 😡"
        elif "stress" in text.lower():
            emotion = "Stressed 😰"

        st.subheader("Detected Emotion")
        st.write(emotion)

        # Text statistics
        words = len(text.split())
        sentences = len(text.split("."))

        st.subheader("Text Statistics")
        st.write("Word Count:", words)
        st.write("Sentence Count:", sentences)

        # Word Cloud
        st.subheader("Word Cloud")
        wordcloud = WordCloud(width=600, height=300,
                              background_color="white").generate(text)

        fig, ax = plt.subplots()
        ax.imshow(wordcloud)
        ax.axis("off")
        st.pyplot(fig)

        # Mood chart
        data = {
            "Mood": ["Positive", "Neutral", "Negative"],
            "Score": [max(polarity,0), 1-abs(polarity), abs(min(polarity,0))]
        }

        df = pd.DataFrame(data)

        st.subheader("Mood Chart")
        st.bar_chart(df.set_index("Mood"))

        # Suggestions
        if polarity < 0:
            st.subheader("Suggestions")
            st.write("• Take a deep breath")
            st.write("• Listen to relaxing music")
            st.write("• Talk to a friend")

        # Download report
        report = f"""
Text: {text}

Mood: {mood}
Emotion: {emotion}
Sentiment Score: {polarity}
Word Count: {words}
Sentence Count: {sentences}
"""

        st.download_button(
            "Download Report",
            report,
            file_name="mental_health_report.txt"
        )

    else:
        st.warning("Please enter some text.")

# Clear button
if clear:
    st.rerun()

# Motivation button
quotes = [
"You are stronger than you think.",
"Every day is a new beginning.",
"Your mental health matters.",
"Stay positive and keep going.",
"Small progress is still progress."
]

if motivate:
    st.success(random.choice(quotes))

# Self-care tips button
if st.button("Self-Care Tip"):
    tips = [
        "Take a short walk",
        "Drink some water",
        "Listen to calm music",
        "Meditate for 5 minutes",
        "Talk to someone you trust"
    ]
    st.info(random.choice(tips))
