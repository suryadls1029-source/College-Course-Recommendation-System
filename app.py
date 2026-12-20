import streamlit as st

from recommendation import recommend_courses


st.set_page_config(
    page_title="College Course Recommendation",
    page_icon="🎓",
    layout="wide"
)

# Custom design
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10172f, #25245a);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

div.stButton > button {
    background-color: #8b5cf6;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
}
</style>
""", unsafe_allow_html=True)


st.title("🎓 College Course Recommendation System")

st.write(
    "Discover the best courses based on your interests!"
)

st.divider()

st.subheader("Tell us about your interests")

query = st.text_input(
    "Enter your interests or learning goals",
    placeholder="Example: I want to learn Python and Machine Learning"
)

if st.button("✨ Recommend Courses"):

    if query.strip():

        try:
            results = recommend_courses(query, top_n=3)

            st.subheader("🏆 Top 3 Recommended Courses")

            if results.empty:
                st.warning("No courses available.")
            else:
                for _, course in results.iterrows():

                    with st.container(border=True):

                        st.subheader(
                            "📚 " + str(course["Course"])
                        )

                        st.write(
                            "**Category:** " + str(course["Category"])
                        )

                        st.write(
                            "**Skills:** " + str(course["Skills"])
                        )

                        st.write(
                            "**Description:** " +
                            str(course["Description"])
                        )

                        score = course["Similarity Score"]

                        st.write(
                            f"**Similarity Score:** {score:.2f}"
                        )

                        st.progress(float(score))

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter your interests first.")

st.divider()

st.caption(
    "Developed using Python, TF-IDF, Cosine Similarity and Streamlit."
)