import streamlit as st

# Main Title and Introduction
st.title("EchoVerse: AI Audiobook Creation Tool")
st.subheader("Welcome to EchoVerse!")
st.write(
    """
    EchoVerse transforms your text into expressive, human-like audiobooks with AI. 
    Navigate the feature suite using the sidebar, where you'll find modules for narration, multi-voice, sound design, exporting, accessibility, and more.
    """
)

# Optional: Custom Home Page Artwork, instructions, or project highlights
st.markdown(
    """
    **Getting Started:**
    - Select a feature from the sidebar (left)
    - Upload or paste your text in the feature module
    - Customize emotion, voice, and effects as desired
    - Preview and export your audiobook in seconds

    ---
    **Features include:**
    - Human-like AI narration
