from openai import OpenAI
import streamlit as st
 
client = OpenAI(api_key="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")

st.title("Welcome to CTB-13")
response = None
with st.chat_message("user"):
    query = st.chat_input('Your message')
    st.write(query)
    if query:
        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[
                {"role": "system", "content": "You are a helpful assistant for answering questions about the CTB-13 dataset."},
                {"role": "user", "content": query}
            ]
        )
 
if response:
    with st.chat_message('ai'):
        st.write(response.choices[0].message.content)


# k-proj-Uk2wQAFtNTZ5Eew8iWndc38Rv3vLTRvvl2e5dgznIM0QtJ6SFmm93r42zdS2HmYamW0lp1Xe0dT3BlbkFJe0bgllp_ksucqrMvDjzv_IFNa7rt1R_7-pvCvM5f2hfNALV1cV655OzSjhjAEC3kJ6AhKlRzEA
# AIzaSyA1CBxCKgklpJ83VaJUGjY0bQlsXkVgAVU