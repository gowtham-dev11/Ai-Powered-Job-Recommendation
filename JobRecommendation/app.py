# import streamlit as st
# from src.helper import extract_text_from_pdf, ask_openai
# from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs

# st.set_page_config(page_title="Job Recommender", layout="wide")
# st.title("📄AI Job Recommender")
# st.markdown("Upload your resume and get job recommendations based on your skills and experience from LinkedIn and Naukri.")

# uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

# if uploaded_file:
#     with st.spinner("Extracting text from your resume..."):
#         resume_text = extract_text_from_pdf(uploaded_file)

#     with st.spinner("Summarizing your resume..."):
#         summary = ask_openai(f"Summarize this resume highlighting the skills, edcucation, and experience: \n\n{resume_text}", max_tokens=500)

    
#     with st.spinner("Finding skill Gaps..."):
#         gaps = ask_openai(f"Analyze this resume and highlight missing skills, certifications, and experiences needed for better job opportunities: \n\n{resume_text}", max_tokens=400)


#     with st.spinner("Creating Future Roadmap..."):
#         roadmap = ask_openai(f"Based on this resume, suggest a future roadmap to improve this person's career prospects (Skill to learn, certification needed, industry exposure): \n\n{resume_text}", max_tokens=400)
    
#     # Display nicely formatted results
#     st.markdown("---")
#     st.header("📑 Resume Summary")
#     st.markdown(f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{summary}</div>", unsafe_allow_html=True)

#     st.markdown("---")
#     st.header("🛠️ Skill Gaps & Missing Areas")
#     st.markdown(f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{gaps}</div>", unsafe_allow_html=True)

#     st.markdown("---")
#     st.header("🚀 Future Roadmap & Preparation Strategy")
#     st.markdown(f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{roadmap}</div>", unsafe_allow_html=True)

#     st.success("✅ Analysis Completed Successfully!")


#     if st.button("🔎Get Job Recommendations"):
#         with st.spinner("Fetching job recommendations..."):
#             keywords = ask_openai(
#                 f"Based on this resume summary, suggest the best job titles and keywords for searching jobs. Give a comma-separated list only, no explanation.\n\nSummary: {summary}",
#                 max_tokens=100
#             )

#             search_keywords_clean = keywords.replace("\n", "").strip()

#         st.success(f"Extracted Job Keywords: {search_keywords_clean}")

#         with st.spinner("Fetching jobs from LinkedIn and Naukri..."):
#             linkedin_jobs = fetch_linkedin_jobs(search_keywords_clean, rows=60)
#             naukri_jobs = fetch_naukri_jobs(search_keywords_clean, rows=60)


#         st.markdown("---")
#         st.header("💼 Top LinkedIn Jobs")

#         if linkedin_jobs:
#             for job in linkedin_jobs:
#                 st.markdown(f"**{job.get('title')}** at *{job.get('companyName')}*")
#                 st.markdown(f"- 📍 {job.get('location')}")
#                 st.markdown(f"- 🔗 [View Job]({job.get('link')})")
#                 st.markdown("---")
#         else:
#             st.warning("No LinkedIn jobs found.")

#         st.markdown("---")
#         st.header("💼 Top Naukri Jobs (India)")

#         if naukri_jobs:
#             for job in naukri_jobs:
#                 st.markdown(f"**{job.get('title')}** at *{job.get('companyName')}*")
#                 st.markdown(f"- 📍 {job.get('location')}")
#                 st.markdown(f"- 🔗 [View Job]({job.get('url')})")
#                 st.markdown("---")
#         else:
#             st.warning("No Naukri jobs found.")
# # ___________________________________________________________________________________________________________
# import streamlit as st
# from src.helper import extract_text_from_pdf, ask_openai
# # NOTE: The lines below are commented out. The functions are defined as mocks below.
# # If you have a real src/job_api.py file, please ensure it's in your directory
# # and remove the placeholder functions below.
# # from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs 

# st.set_page_config(page_title="Job Recommender", layout="wide")
# st.title("📄AI Job Recommender")
# st.markdown("Upload your resume and get job recommendations based on your skills and experience from LinkedIn and Naukri.")

# uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

# # --- Placeholder/Mock functions for job API calls ---
# # These mock functions prevent 'ImportError' and allow the application to run.
# def fetch_linkedin_jobs(keywords, rows):
#     # Dummy data based on extracted keywords
#     return [
#         {'title': 'Senior Software Engineer (Mock)', 'companyName': 'Tech Corp', 'location': 'Remote, USA', 'link': 'https://www.linkedin.com/jobs/placeholder'},
#         {'title': 'Data Scientist III (Mock)', 'companyName': 'DataWorks', 'location': 'Seattle, WA', 'link': 'https://www.linkedin.com/jobs/placeholder'}
#     ]

# def fetch_naukri_jobs(keywords, rows):
#     # Dummy data based on extracted keywords
#     return [
#         {'title': 'Full Stack Developer (Mock)', 'companyName': 'Innovate Solutions', 'location': 'Bangalore', 'url': 'https://www.naukri.com/jobs/placeholder'},
#         {'title': 'Cloud Architect (Mock)', 'companyName': 'Global Systems', 'location': 'Hyderabad', 'url': 'https://www.naukri.com/jobs/placeholder'}
#     ]
# # ----------------------------------------------------


# if uploaded_file:
#     with st.spinner("Extracting text from your resume..."):
#         # CORRECTED: Changed the function call from 'extract_from_pdf' to 'extract_text_from_pdf'
#         resume_text = extract_text_from_pdf(uploaded_file)
    
#     # Basic check to stop execution if PDF extraction failed
#     if not resume_text or len(resume_text.strip()) < 50:
#         st.error("❌ Error: Could not extract enough readable text from the PDF. Please ensure your PDF is not a scanned image.")
#         st.stop()


#     # --- CRITICAL FIX: Prompts made STRICTLY list-only to minimize paragraph formatting ---
    
#     # Summary (Prompt strictly enforces bullet points and bans introductory text)
#     with st.spinner("Summarizing your resume..."):
#         summary = ask_openai(f"Provide a concise summary of this resume, broken into the following sections: Skills, Education, and Experience. Strictly use bullet points for all content under each section. Do not use any introductory paragraphs or descriptive text outside of the bullet points.: \n\n{resume_text}", max_tokens=2048)

#     # Gaps (Prompt strictly enforces numbered list only)
#     with st.spinner("Finding skill Gaps..."):
#         gaps = ask_openai(f"Analyze this resume and highlight missing skills, certifications, and experiences. Strictly provide the result as a numbered list (1, 2, 3...) with no introductory or concluding paragraphs: \n\n{resume_text}", max_tokens=2048)

#     # Roadmap (Prompt strictly enforces bulleted list and 10-point limit)
#     with st.spinner("Creating Future Roadmap..."):
#         roadmap = ask_openai(f"Suggest a future roadmap limited to 10 points to improve this person's career prospects (Skill to learn, certification needed, industry exposure). Strictly provide the roadmap as a bulleted list of 10 items or less, with no introductory or concluding paragraphs: \n\n{resume_text}", max_tokens=2048)
    
#     # --- END CRITICAL FIX ---
    
#     # Display nicely formatted results (changed background color to a softer gray for better contrast)
#     st.markdown("---")
#     st.header("📑 Resume Summary")
#     st.markdown(f"<div style='background-color: #3b3b3b; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{summary}</div>", unsafe_allow_html=True)

#     st.markdown("---")
#     st.header("🛠️ Skill Gaps & Missing Areas")
#     st.markdown(f"<div style='background-color: #3b3b3b; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{gaps}</div>", unsafe_allow_html=True)

#     st.markdown("---")
#     st.header("🚀 Future Roadmap & Preparation Strategy")
#     st.markdown(f"<div style='background-color: #3b3b3b; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{roadmap}</div>", unsafe_allow_html=True)

#     st.success("✅ Analysis Completed Successfully!")


#     if st.button("🔎Get Job Recommendations"):
#         with st.spinner("Fetching job recommendation keywords..."):
#             # FINAL FIX: Added priming keywords to the prompt to force the exact comma-separated format.
#             keywords = ask_openai(
#                 f"Extract the top 10 most relevant technical keywords from the resume text. For example: Java, Spring Boot, React. Respond ONLY with a comma-separated list of these keywords. Do not include any introductory phrases, explanations, or text before or after the list.: \n\n{resume_text}",
#                 max_tokens=200
#             )

#             search_keywords_clean = keywords.replace("\n", "").strip()

#         st.success(f"Extracted Job Keywords: {search_keywords_clean}")

#         # Only proceed if valid keywords were generated
#         if search_keywords_clean and "Gemini response was empty" not in search_keywords_clean:
#             with st.spinner("Fetching jobs from LinkedIn and Naukri..."):
#                 linkedin_jobs = fetch_linkedin_jobs(search_keywords_clean, rows=60)
#                 naukri_jobs = fetch_naukri_jobs(search_keywords_clean, rows=60)


#             st.markdown("---")
#             st.header("💼 Top LinkedIn Jobs")

#             if linkedin_jobs:
#                 for job in linkedin_jobs:
#                     st.markdown(f"**{job.get('title')}** at *{job.get('companyName')}*")
#                     st.markdown(f"- 📍 {job.get('location')}")
#                     st.markdown(f"- 🔗 [View Job]({job.get('link')})")
#                     st.markdown("---")
#             else:
#                 st.warning("No LinkedIn jobs found (using mock data).")

#             st.markdown("---")
#             st.header("💼 Top Naukri Jobs (India)")

#             if naukri_jobs:
#                 for job in naukri_jobs:
#                     st.markdown(f"**{job.get('title')}** at *{job.get('companyName')}*")
#                     st.markdown(f"- 📍 {job.get('location')}")
#                     st.markdown(f"- 🔗 [View Job]({job.get('url')})")
#                     st.markdown("---")
#             else:
#                 st.warning("No Naukri jobs found (using mock data).")
#         else:
#             st.error("Could not extract valid keywords for job search.")
import os
import requests
import streamlit as st
from src.helper import extract_text_from_pdf
from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs

# Load Perplexity Pro API key from environment variables (.env or platform)
PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")
API_URL = "https://api.perplexity.ai/chat/completions"

def ask_perplexity(prompt, max_tokens=400):
    headers = {
        "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
        "Content-Type": "application/json"
    }
    json_data = {
        "model": "sonar-pro",  # Perplexity Pro model for better results
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": 0.7
    }
    response = requests.post(API_URL, headers=headers, json=json_data)
    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        st.error(f"Error from Perplexity API: {response.status_code} - {response.text}")
        return ""

st.set_page_config(page_title="Job Recommender", layout="wide")
st.title("📄AI Job Recommender (Perplexity Pro API)")
st.markdown("Upload your resume and get job recommendations from LinkedIn and Naukri based on your skills and experience.")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_file:
    with st.spinner("Extracting text from your resume..."):
        resume_text = extract_text_from_pdf(uploaded_file)

    with st.spinner("Summarizing your resume..."):
        summary = ask_perplexity(
            f"Summarize this resume highlighting the skills, education, and experience: \n\n{resume_text}",
            max_tokens=500
        )

    with st.spinner("Finding skill gaps..."):
        gaps = ask_perplexity(
            f"Analyze this resume and highlight missing skills, certifications, and experiences needed for better job opportunities: \n\n{resume_text}",
            max_tokens=400
        )

    with st.spinner("Creating future roadmap..."):
        roadmap = ask_perplexity(
            f"Based on this resume, suggest a future roadmap to improve this person's career prospects (Skills to learn, certifications needed, industry exposure): \n\n{resume_text}",
            max_tokens=400
        )

    st.markdown("---")
    st.header("📑 Resume Summary")
    st.markdown(f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{summary}</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.header("🛠️ Skill Gaps & Missing Areas")
    st.markdown(f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{gaps}</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.header("🚀 Future Roadmap & Preparation Strategy")
    st.markdown(f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{roadmap}</div>", unsafe_allow_html=True)

    st.success("✅ Analysis Completed Successfully!")

    if st.button("🔎Get Job Recommendations"):
        with st.spinner("Fetching job recommendations..."):
            keywords = ask_perplexity(
                f"Based on this resume summary, suggest the best job titles and keywords for searching jobs. Give a comma-separated list only, no explanation.\n\nSummary: {summary}",
                max_tokens=100
            )
            search_keywords_clean = keywords.replace("\n", "").strip()

        st.success(f"Extracted Job Keywords: {search_keywords_clean}")

        with st.spinner("Fetching jobs from LinkedIn and Naukri..."):
            linkedin_jobs = fetch_linkedin_jobs(search_keywords_clean, rows=60)
            naukri_jobs = fetch_naukri_jobs(search_keywords_clean, rows=60)

        st.markdown("---")
        st.header("💼 Top LinkedIn Jobs")

        if linkedin_jobs:
            for job in linkedin_jobs:
                st.markdown(f"**{job.get('title')}** at *{job.get('companyName')}*")
                st.markdown(f"- 📍 {job.get('location')}")
                st.markdown(f"- 🔗 [View Job]({job.get('link')})")
                st.markdown("---")
        else:
            st.warning("No LinkedIn jobs found.")

        st.markdown("---")
        st.header("💼 Top Naukri Jobs (India)")

        if naukri_jobs:
            for job in naukri_jobs:
                st.markdown(f"**{job.get('title')}** at *{job.get('companyName')}*")
                st.markdown(f"- 📍 {job.get('location')}")
                st.markdown(f"- 🔗 [View Job]({job.get('url')})")
                st.markdown("---")
        else:
            st.warning("No Naukri jobs found.")

