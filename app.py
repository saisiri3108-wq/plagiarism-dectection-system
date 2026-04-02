import streamlit as st
import pandas as pd
from utils import preprocess, read_file
from model import semantic_similarity, get_semantic_matches
from auth import create_user, login_user
from db import save_report

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(page_title="Plagiarism Checker", layout="centered")

# ---------------------------
# Login System
# ---------------------------
st.sidebar.title("🔐 Login System")

menu = ["Login", "Signup"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Signup":
    new_user = st.sidebar.text_input("Username")
    new_pass = st.sidebar.text_input("Password", type='password')

    if st.sidebar.button("Create Account"):
        create_user(new_user, new_pass)
        st.success("Account created!")

elif choice == "Login":
    user = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type='password')

    if st.sidebar.button("Login"):
        if login_user(user, password):
            st.session_state['logged_in'] = True
            st.session_state['user'] = user
            st.success("Logged in!")
        else:
            st.error("Invalid credentials")

# ---------------------------
# Main App
# ---------------------------
if 'logged_in' in st.session_state:

    st.title("📄 Advanced Plagiarism Detection System")

    uploaded_files = st.file_uploader(
        "Upload TXT / PDF / DOCX files",
        type=["txt", "pdf", "docx"],
        accept_multiple_files=True
    )

    def highlight_text(text, matches):
        for s1, _, _ in matches:
            text = text.replace(
                s1,
                f"<span style='background-color:yellow'>{s1}</span>"
            )
        return text

    if st.button("Check Plagiarism"):

        if uploaded_files and len(uploaded_files) > 1:

            documents = []
            raw_docs = []
            names = []

            for file in uploaded_files:
                raw = read_file(file)
                processed = preprocess(raw)

                raw_docs.append(raw)
                documents.append(processed)
                names.append(file.name)

            # Semantic similarity
            sim_matrix = semantic_similarity(documents)

            df = pd.DataFrame(sim_matrix, index=names, columns=names)
            st.subheader("📊 Similarity Matrix")
            st.dataframe(df)

            report = "Plagiarism Report\n\n"

            for i in range(len(names)):
                for j in range(i + 1, len(names)):

                    score = sim_matrix[i][j] * 100

                    if score > 70:
                        level = "High"
                    elif score > 40:
                        level = "Moderate"
                    else:
                        level = "Low"

                    result = f"{names[i]} vs {names[j]} → {score:.2f}% ({level})"
                    st.write(result)

                    report += result + "\n"

                    # Sentence matches
                    matches = get_semantic_matches(raw_docs[i], raw_docs[j])

                    with st.expander(f"🔍 Highlight ({names[i]})"):
                        highlighted = highlight_text(raw_docs[i], matches)
                        st.markdown(highlighted, unsafe_allow_html=True)

            # Save report
            save_report(st.session_state['user'], report)

            # Download
            st.download_button(
                "📥 Download Report",
                report,
                file_name="report.txt"
            )

        else:
            st.warning("Upload at least 2 files")

else:
    st.title("🔒 Please login to continue")