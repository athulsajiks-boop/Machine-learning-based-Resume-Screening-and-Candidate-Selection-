import streamlit as st
import joblib

model = joblib.load("model.pkl")
scalar = joblib.load("scalar.pkl")

st.title("Resume-Based Candidate Selection Prediction")

candidate_id = st.number_input("Candidate ID:")
years_of_exp = st.number_input("Enter Years of Experience:")

highest_qual = st.selectbox("Highest Qualification", ["Bachelors", "Masters"])
highest_qualification = 0 if highest_qual == "Bachelors" else 1

has_git = st.selectbox("Has GitHub / Portfolio?", ["yes", "no"])
has_gitt = 1 if has_git == "yes" else 0

skills = st.selectbox("Skills", ["machine learning", "python", "sql"])

skill_map = {
    "machine learning": 0,
    "python": 1,
    "sql": 2
}

skill_set = skill_map[skills]

if st.button("Predict"):

    input_data = [[
        years_of_exp,
        highest_qualification,
        has_gitt,
        skill_set
    ]]

    input_data = scalar.transform(input_data)

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Selected 🎉")
        st.write("Recommendations for Growth:")
        st.write("- Keep improving technical skills to stay updated with industry trends.")
        st.write("- Continue building real-world projects to strengthen practical knowledge.")
        st.write("- Maintain and update your GitHub/Portfolio regularly.")
        st.write("- Focus on advanced certifications for career growth.")
        st.write("- Enhance communication and leadership skills for future opportunities.")

    else:
        st.error("Not Selected")
        st.write("Suggestions for Improvement:")
        st.write("- Improve technical skills by learning more relevant tools and technologies.")
        st.write("- Gain more practical experience through internships or real-world projects.")
        st.write("- Build a strong GitHub or portfolio to showcase your work.")
        st.write("- Earn certifications to strengthen your profile and credibility.")
        st.write("- Improve communication and problem-solving skills for better interview performance.")

