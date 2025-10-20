
import streamlit as st
import google.generativeai as genai
import os


st.set_page_config(layout="wide", page_title="AI Resume & Cover Letter Builder")

st.title("AI Resume & Cover Letter Builder")
st.write("Fill in your details, paste a job description, and get a tailored resume and cover letter in seconds!")


GOOGLE_API_KEY = st.secrets.get("GOOGLE_API_KEY") or os.environ.get("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)
else:
    st.error("API key not configured. Please add GOOGLE_API_KEY to your Streamlit secrets.")


if 'resume_text' not in st.session_state:
    st.session_state.resume_text = ""
if 'cover_letter_text' not in st.session_state:
    st.session_state.cover_letter_text = ""


st.header("1. Paste the Job Description")
job_desc = st.text_area("Paste the full job description here.", height=150,
                        placeholder="e.g., Seeking a Software Engineer with experience in Python and cloud technologies...")


st.header("2. Choose Your Resume Style")
template_choice = st.selectbox(
    "Select a template style for your resume:",
    ("Professional", "Modern", "Minimalist")
)

st.header("3. Add Your Details")
name = st.text_input("Full Name", placeholder="e.g., Tony Stark")
email = st.text_input("Email Address", placeholder="e.g., tony.stark@example.com")
# ... (rest of the input fields are the same)
phone = st.text_input("Phone Number", placeholder="e.g., +1-555-123-4567")
linkedin = st.text_input("LinkedIn Profile URL", placeholder="e.g., linkedin.com/in/tonystark")
summary = st.text_area("Write a brief professional summary about yourself.", height=100,
                       placeholder="e.g., A results-oriented technologist...")
experience_1 = st.text_area("Job 1: Title, Company, Dates, and Key Responsibilities/Achievements", height=150)
experience_2 = st.text_area("Job 2 (Optional): Title, Company, Dates, and Responsibilities", height=150)
project_1 = st.text_area("Project 1: Title and Description (Highlight your role and tech used)", height=150)
project_2 = st.text_area("Project 2 (Optional): Title and Description", height=150)
skills = st.text_area("List your key skills",
                      placeholder="e.g., Python, SQL, Machine Learning, TensorFlow, AWS, Product Management")

st.header("4. Generate Your Documents")
col1, col2 = st.columns(2)

with col1:
    if st.button("Generate Tailored Resume", use_container_width=True, type="primary"):
        if not GOOGLE_API_KEY:
            st.warning("Please configure your API key first.")
        elif not all([name, email, summary, experience_1, skills, job_desc]):
            st.warning("Please fill in all required fields and the job description.")
        else:
            try:

                resume_prompt = f"""
                Act as an expert technical recruiter and resume writer. Rewrite the following candidate information to perfectly match the requirements of this job description: '{job_desc}'.

                **Template Style:** You must format the resume according to the '{template_choice}' style.
                - If 'Professional': Use a classic, single-column format. Clear headings, chronological order.
                - If 'Modern': You can use a two-column layout if it makes sense. Use clean lines and good visual separation.
                - If 'Minimalist': Be extremely concise. Use minimal formatting and focus only on the most critical information.

                **Formatting Requirements:**
                - Output in clean, ATS-friendly Markdown. Use standard section headers.
                - Use bullet points for responsibilities and achievements. Do NOT use tables.
                - Quantify achievements with numbers and metrics where possible.
                - Ensure each bullet begins with a strong action verb.

                **Candidate Information:**
                Name: {name} | Email: {email} | Phone: {phone} | LinkedIn: {linkedin}
                Summary: {summary}
                Experience 1: {experience_1}
                Experience 2: {experience_2 if experience_2 else "N/A"}
                Project 1: {project_1}
                Project 2: {project_2 if project_2 else "N/A"}
                Skills: {skills}
                """
                with st.spinner("Generating your tailored resume..."):
                    model = genai.GenerativeModel('models/gemini-pro-latest')
                    response = model.generate_content(resume_prompt)

                    output_text = response.text  # Simplified for clarity, assuming .text works
                    st.session_state.resume_text = output_text
                    st.success("Resume generated successfully!")

            except Exception as e:
                st.error(f"An error occurred: {e}")

with col2:
    if st.button("Generate Cover Letter", use_container_width=True, type="primary"):
        # ... (Cover letter logic is unchanged)
        if not GOOGLE_API_KEY:
            st.warning("Please configure your API key first.")
        elif not all([name, email, summary, experience_1, skills, job_desc]):
            st.warning("Please fill in all required fields and the job description.")
        else:
            try:
                cover_letter_prompt = f"""
                Act as an expert resume writer. Write a professional and compelling cover letter for '{name}' for the job described here: '{job_desc}'.
                The tone should be confident and professional. Address it to the 'Hiring Manager'.
                **The output must be the final, ready-to-send letter itself. Do not include any coaching notes, instructions, or placeholders.**

                **Candidate Information:**
                Summary: {summary}
                Experience: {experience_1}, {experience_2}
                Projects: {project_1}
                Skills: {skills}
                """
                with st.spinner("Generating your cover letter..."):
                    model = genai.GenerativeModel('models/gemini-pro-latest')
                    response = model.generate_content(cover_letter_prompt)
                    st.session_state.cover_letter_text = response.text
                    st.success("Cover letter generated successfully!")
            except Exception as e:
                st.error(f"An error occurred: {e}")

st.header("5. Review and Download Your Documents")
if st.session_state.resume_text or st.session_state.cover_letter_text:
    if st.button("🔄 Reset All Generated Content"):
        st.session_state.resume_text = ""
        st.session_state.cover_letter_text = ""
        st.rerun()

if st.session_state.resume_text:
    st.subheader("📄 Your AI-Tailored Resume")
    st.session_state.resume_text = st.text_area("Edit Resume (Markdown)", value=st.session_state.resume_text,
                                                height=400, key="resume_edit")
    st.download_button(label="Download Resume as Markdown", data=st.session_state.resume_text,
                       file_name=f"{name.replace(' ', '_')}_Resume.md", mime='text/markdown')

if st.session_state.cover_letter_text:
    st.subheader("✉️ Your AI-Generated Cover Letter")
    st.session_state.cover_letter_text = st.text_area("Edit Cover Letter", value=st.session_state.cover_letter_text,
                                                      height=400, key="cover_letter_edit")
    st.download_button(label="Download Cover Letter as Text", data=st.session_state.cover_letter_text,
                       file_name=f"{name.replace(' ', '_')}_CoverLetter.txt", mime='text/plain')

st.caption(

    "⚠️ All data is processed in real time and is not stored. Always review documents before submitting to employers.")
