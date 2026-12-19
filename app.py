import streamlit as st
import os
from main.resume_parser import get_resume_data_pypdf,get_resume_docx
from main.resume_extractor import generate_response

st.title("Resume Analyzer")
st.write("Upload your resume to extract and analyze your important information")

file=st.file_uploader("Upload your Resume",type=["pdf","docx"])
st.write("Please upload in .docx or in .pdf file extenstion")


if file is not None:
    name=os.path.splitext(file.name)
    extension=name[1].lower()
    if extension ==".pdf":
        text=get_resume_data_pypdf(file)

    elif extension==".docx":
        text=get_resume_docx(file)

    

    st.success("Resume uploaded and text extraceted succesfully")

    if st.button("Get Analysis"):
                analysis=generate_response(text)
                st.markdown(analysis)

else:
    st.warning("Please upload the file in the given format")



    