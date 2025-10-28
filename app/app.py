import streamlit as st
from pipeline.pipeline import AnimeRecommenderPipeline
from dotenv import load_dotenv

st.set_page_config(page_title="Anime Recommender", layout="wide")

load_dotenv()

@st.cache_resource
def init_pipeline():
    return AnimeRecommenderPipeline()

pipeline = init_pipeline()

st.title("Anime Recommender System")

query = st.text_input("Enter your Anime Preferences eg. : Light hearted anime with school setting")

if query:
    with st.spinner("Fetching recommendations for you...."):
        response = pipeline.recommend(query=query)
        st.markdown("### Recommnedations")
        st.write(response)