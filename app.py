import streamlit as st  
import pickle    
import re
import pandas as pd

movie_dict = pickle.load(open('movie_dict.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))
movie_df = pd.DataFrame(movie_dict)
movie_list = list(movie_dict['title'].values())
actor_similarity = pickle.load(open('actor_similarity.pkl','rb'))
director_similarity = pickle.load(open('director_similarity.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))

# Create list of all unique actors
all_actors = set()
for cast in movie_dict['cast_tags'].values():
    if cast.strip():  # avoid empty
        actors = cast.split()
        for actor in actors:
            # Split camelCase names
            parts = re.findall(r'[A-Z][a-z]*', actor)
            if parts:
                formatted_name = ' '.join(parts)
                all_actors.add(formatted_name)
actor_list = sorted(list(all_actors))

# For directors, assuming single director per movie
director_list = []
for dir_name in set(movie_dict['director'].values()):
    if dir_name.strip():
        parts = re.findall(r'[A-Z][a-z]*', dir_name)
        if parts:
            formatted = ' '.join(parts)
            director_list.append(formatted)
director_list = sorted(director_list)

st.title("Welcome to Movie Recommender System")

choice = st.selectbox("Select the basis of recommendation", ("Movie", "Director", "Actor"))

def recommend_movie(movie_df,movie_title):
    movie_index = movie_df[movie_df['title'] == movie_title].index[0]
    distances = sorted(list(enumerate(similarity[movie_index])), reverse=True, key=lambda x: x[1])
    recommended_movies = []

    for i in distances[1:6]:
        recommended_movies.append(movie_df.iloc[i[0]]['title'])

    return recommended_movies

def recommend_director(director_name):
    # Normalize input for matching
    director_normalized = director_name.replace(" ", "")
    director_index = movie_df[movie_df['director'].str.replace(" ", "") == director_normalized].index
    if len(director_index) == 0:
        st.write("Director not found.")
        return []
    director_index = director_index[0]
    distances = sorted(list(enumerate(director_similarity[director_index])), reverse=True, key=lambda x: x[1])
    recommended_movies = []

    for i in distances[1:6]:
        recommended_movies.append(movie_df.iloc[i[0]]['title'])

    return recommended_movies

def recommend_actor(actor_name):
    # Normalize input for matching
    actor_normalized = actor_name.replace(" ", "")
    # Find movies starring the specified actor
    actor_index  = movie_df[movie_df['cast_tags'].str.replace(" ", "").str.contains(actor_normalized)].index
    if len(actor_index) == 0:
        st.write("Actor not found.")
        return []
    actor_index = actor_index[0]
    distances = sorted(list(enumerate(actor_similarity[actor_index])), reverse=True, key=lambda x: x[1])
    recommended_movies = []
    for i in distances[1:6]:
        recommended_movies.append(movie_df.iloc[i[0]]['title'])

    return recommended_movies

def display_recommendations(recommended_movies):
    for movie in recommended_movies:
        st.write(movie)


if choice == "Movie":
    st.write("You have selected Movie-based recommendation.")
    option = st.radio("How would you like to provide the movie?", ("Enter movie name", "Select from list"))
    if option == "Enter movie name":
        movie = st.text_input("Enter the movie name:")
    elif option == "Select from list":
        movie = st.selectbox("Select a movie:", movie_list)
    if st.button("Recommend"):
        st.write(f"Recommendations based on the movie: {movie}")
        recommended_movies = recommend_movie(movie_df, movie)
        display_recommendations(recommended_movies)
        
elif choice == "Director":
    st.write("You have selected Director-based recommendation.")
    option = st.radio("How would you like to provide the director?", ("Enter director name", "Select from list"))
    if option == "Enter director name":
        director = st.text_input("Enter the director name:")
    elif option == "Select from list":
        director = st.selectbox("Select a director:", director_list)
    if st.button("Recommend"):
        st.write(f"Recommendations based on director: {director}")
        recommended_movies = recommend_director(director)
        display_recommendations(recommended_movies)
        
elif choice == "Actor":
    st.write("You have selected Actor-based recommendation.")
    option = st.radio("How would you like to provide the actor?", ("Enter actor name", "Select from list"))
    if option == "Enter actor name":
        actor = st.text_input("Enter the actor name:")
    elif option == "Select from list":
        actor = st.selectbox("Select an actor:", actor_list)
    if st.button("Recommend"):
        st.write(f"Recommendations based on actor: {actor}")
        recommended_movies = recommend_actor(actor)
        display_recommendations(recommended_movies)
        
        
    