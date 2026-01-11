
import streamlit as st
import os
from quiz_generator import generate_quiz_from_pdf

st.title("📚 AI Learning Companion")
st.write("Upload a chapter from your textbook, and I'll generate a quiz for you.")


uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:

    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    if st.button("Generate Quiz"):
        with st.spinner("Reading document and generating questions..."):
            try:
                quiz_data = generate_quiz_from_pdf("temp.pdf")
                st.success("Quiz Generated!")
                
                for i, q in enumerate(quiz_data, 1):
                    st.subheader(f"Q{i}: {q['question']}")

                    user_choice = st.radio(
                        "Choose an answer:", 
                        q['options'], 
                        key=f"q{i}" 
                    )

                    with st.expander(f"Show Answer for Q{i}"):
                        if user_choice == q['correct_answer']:
                            st.success(f"Correct! {q['explanation']}")
                        else:
                            st.error(f"Wrong. The correct answer is: {q['correct_answer']}")
                            st.info(q['explanation'])
                            
            except Exception as e:
                st.error(f"An error occurred: {e}")

            os.remove("temp.pdf")