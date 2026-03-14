# Movie Recommendation System

This is a simple movie recommendation app built with Streamlit.

## What it does
- Recommends movies based on similarity.
- Supports recommendations by **movie title**, **director**, and **actor**.

## How to run
1. Create a Python virtual environment.
2. Install dependencies (e.g., `streamlit`, `pandas`, `requests`).
3. Run:
   ```bash
   streamlit run app.py
   ```

## Data
This project expects the following files to exist in the project root:
- `movie_dict.pkl`
- `similarity.pkl`
- `actor_similarity.pkl`
- `director_similarity.pkl`

These files are not committed to Git (they are ignored via `.gitignore`).

### Where to get the data
You can generate or obtain these files by running the data preparation notebook:
- `movie_recommendation_content_filtering.ipynb`

The notebook shows how to:
1. Load a movie dataset (e.g., from Kaggle or another source).
2. Compute similarity matrices for content, actors, and directors.
3. Save the resulting pickles (`*.pkl`) used by `app.py`.

If you want a starting dataset, you can use the [TMDB dataset on Kaggle](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) or any movie metadata dataset that includes:
- Movie IDs (`id`)
- Movie titles (`title`)
- Cast tags (`cast_tags`)
- Director (`director`)

### Large model/data files
The `.pkl` files used by this app can be large and are excluded from the repository via `.gitignore`.

If you want to keep them in Git, use Git LFS:
```bash
git lfs install
git lfs track "*.pkl"
git add .gitattributes
```
Then commit and push as usual. Otherwise, store the `.pkl` files somewhere else (e.g., cloud storage) and download them before running the app.
## Notes
- The app does not include any API keys or external credentials.
- If you want to display posters, you can add TMDB API access and update `app.py` accordingly.
