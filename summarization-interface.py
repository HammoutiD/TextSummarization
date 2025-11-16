import spacy
import streamlit as st
from string import punctuation
from spacy.lang.en.stop_words import STOP_WORDS
from heapq import nlargest

# Load model
nlp = spacy.load("en_core_web_lg")

# Streamlit UI
st.title("🧠 Automatic Text Summarizer")
text = st.text_area("Enter your text here:")

if st.button("Summarize"):
    doc = nlp(text)
    stopwords = list(STOP_WORDS)
    words_freq = {}

    for word in doc:
        if word.text.lower() not in stopwords and word.text not in punctuation:
            words_freq[word.text.lower()] = words_freq.get(word.text.lower(), 0) + 1

    max_freq = max(words_freq.values())
    for word in words_freq:
        words_freq[word] = words_freq[word] / max_freq

    sentence_scores = {}
    for sent in doc.sents:
        for word in sent:
            if word.text.lower() in words_freq:
                sentence_scores[sent] = sentence_scores.get(sent, 0) + words_freq[word.text.lower()]

    select_length = int(len(sentence_scores) * 0.3)
    summary = nlargest(select_length, sentence_scores, key=sentence_scores.get)
    final_summary = " ".join([sent.text for sent in summary])

    st.subheader("Summary:")
    st.write(final_summary)

    
