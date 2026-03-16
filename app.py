from google import genai
from google.genai import types
import streamlit as st
 
response = None
client = genai.Client(api_key="AIzaSyA1CBxCKgklpJ83VaJUGjY0bQlsXkVgAVU")

st.title("Welcome to CTB-13")
 
languages = {
    "Python": "Easy to learn language used for AI, Data Science, Web Development",
    "Java": "Popular language used for enterprise applications and Android development",
    "C": "Foundational programming language used for system programming",
    "C++": "Extension of C used for game development and high-performance applications",
    "DevOps": "Set of practices that combines software development and IT operations",
    "Web Development": "Building websites and web applications using languages like HTML, CSS, JavaScript",
    "Artificial Intelligence": "Field of computer science focused on creating intelligent machines",
    "System Programming": "Programming that focuses on creating software that provides services to the computer hardware",
    "Game Development": "Creating video games using programming languages and game engines",
    "Mobile App Development": "Creating applications for mobile devices using languages like Java, Swift, or Kotlin",
    "Etc": "Other programming languages and give guidance about all programming languages based on user interests"
}
 
query = st.chat_input('Your message')
 
with st.chat_message("user"):
    st.write(query)
    if query:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            config=types.GenerateContentConfig(
                system_instruction=f'''you are the owner of CTB programming mentors.
                My job is to help beginners understand programming languages clearly and Explain
                the programming concepts in very simple words. 
                Available programming languages are {languages}
                If a user asks which programming language to learn,
                guide them based on their interests such as:
                - Python 
                - Java
                - C
                - C++
                - DevOps
                - Web Development
                - Artificial Intelligence
                - System Programming
                - Game Development
                - Mobile App Development 
                - Etc'''),
            contents=query
        )
 
if response:
    with st.chat_message('ai'):
        st.write(response.text)