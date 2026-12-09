# Machine Learning and Recommendation Systems

## Authors and contributions

List all team members' student IDs and GitHub usernames, and describe each individual's contribution.
- Student 73500 (GitHub: vistula-team-project-73500): ML basics/theory section, recommendation demo implementation, code walkthrough, tests, documentation.
- Student 72786 (GitHub: 72786-Rudzenia): recommendation systems theory section, architecture/testing explanation, presentation/demo support, documentation review.

## Links
- GitHub repository:[ https://github.com/vistula-team-project-73500/ml-recommendation-presentation](https://github.com/vistula-team-project-73500/ml_recommendation_systems)
- YouTube recording: [https://www.youtube.com/watch?v=VIDEO_ID](https://www.youtube.com/watch?v=jlj_-Od8qNI)
- PowerPoint: [presentation.pptx](presentation.pptx)
- PDF: [presentation.pdf](presentation.pdf)
- Hosted demo (if applicable): [https://vistula-team-project-73500.github.io/ml_recommendation_systems/](https://vistula-team-project-73500.github.io/ml_recommendation_systems/)

## Learning objectives
After watching the presentation and reviewing this project, a viewer should understand:
- what machine learning is and how the ML pipeline works,
- what recommendation systems are and where they are used,
- the difference between content-based and collaborative filtering,
- how cosine similarity and user-rating similarity can generate recommendations,
- common challenges such as cold start, sparsity, and bias,
- how to run, test, and explain a simple recommendation demo.

## Contents and timestamps
- 00:00:00 Introduction
- 00:00:50 Dataset overview and project scope
- 00:02:07 Presentation roadmap
- 00:03:56 Learning objectives
- 00:05:51 Why recommendation systems matter and information overload
- 00:12:50 Machine learning pipeline stages
- 00:15:15 Features and genre representation
- 00:17:42 Train/test split concepts
- 00:25:44 Ranking metrics (Precision, Recall)
- 00:38:19 Content-based filtering and cosine similarity
- 00:40:27 Collaborative filtering
- 00:46:37 Sparsity and cold start problem
- 00:48:02 Hybrid recommendation systems
- 00:49:15 Dataset and practical examples
- 01:14:19 Web demo fallback behavior and poster handling
- 01:15:41 API overview and hosted vs. local implementations
- 01:16:40 Repository structure and frontend initialization
- 01:29:51 Content-based recommendation code walkthrough
- 01:48:58 Supabase integration and fallback
- 01:49:51 Security, RLS, and anon key
- 01:54:49 Unit tests (5 tests)
- 01:56:25 Offline and online evaluation discussion
- 01:58:00 Limitations
- 02:08:15 Conclusion and key takeaways
- 02:08:54 References and project links

## Application overview (if applicable)
**Purpose:** Demonstrate movie recommendations using machine learning/recommendation concepts.

**Main components:**
- Static web demo (`index.html`, `app.js`) for GitHub Pages / individual site use.
- Supabase-ready data layer (`config.json`, `database.sql`) with tables `movies` and `ratings`.
- Python demo (`src/recommender.py`, `src/app.py`, `src/demo.py`) for local runnable demonstration and code walkthrough.
- Sample dataset (`data/movies.csv`, `data/ratings.csv`).

**Poster images (required for full demo):**
Download 15 movie poster images and place them in `images/` with these exact filenames:
`the-matrix.jpg`, `john-wick.jpg`, `inception.jpg`, `the-notebook.jpg`, `pride-and-prejudice.jpg`, `interstellar.jpg`, `the-dark-knight.jpg`, `toy-story.jpg`, `finding-nemo.jpg`, `the-hangover.jpg`, `avengers.jpg`, `titanic.jpg`, `shutter-island.jpg`, `the-godfather.jpg`, `inside-out.jpg`

**Design decisions:**
- Content-based filtering uses movie genre vectors and cosine similarity.
- Collaborative filtering uses user rating similarity and weighted predicted scores.
- Scores are shown on a 1–10 scale (10 = excellent, 1 = bad).
- Weak content-based matches are filtered out to avoid irrelevant recommendations.
- Static site falls back to built-in sample data if Supabase is not configured.

**Limitations:**
- Small demo dataset.
- Simple similarity models (not production-grade matrix factorization/embeddings).
- Poster images are hosted on GitHub Pages in the `images/` folder (download 15 poster images and place them there).

## Prerequisites and setup (if applicable)
### Static site (recommended for hosted demo)
- Any modern browser.
- Optional: Supabase project (for live DB data).

### Python demo (local)
- Python 3.10+ (standard library only).

### Supabase setup (optional)
1. Create Supabase project.
2. Run `database.sql` in Supabase SQL Editor.
3. Set `config.json`:
```json
{
  "supabaseUrl": "https://YOUR_PROJECT.supabase.co",
  "supabasePublishableKey": "YOUR_ANON_PUBLISHABLE_KEY"
}
```

## Exact commands to build, run and test

### Run tests (Python)
```powershell
cd "C:\university\3rd year\5th semester\IT Elective\ml-recommendation-presentation"
python -m unittest tests/test_recommender.py -v
```

### Run CLI demo
```powershell
cd "C:\university\3rd year\5th semester\IT Elective\ml-recommendation-presentation"
python src/demo.py
```

### Run Python web demo
```powershell
cd "C:\university\3rd year\5th semester\IT Elective\ml-recommendation-presentation"
python src/app.py
```

### Run static site locally
Open `index.html` with a local static server (or VS Code Live Server).

## Expected URLs, ports and output
- Python web demo: `http://127.0.0.1:8000`
- Static site: local Live Server URL or GitHub Pages URL.
- Tests: `Ran 5 tests ... OK`
- Demo output: top movie recommendations with scores on a 1–10 scale.

## API and database (if applicable)
### Supabase tables
**movies**
- `id` BIGINT PK
- `title` TEXT
- `genres` TEXT (`Action|Sci-Fi|...`)
- `poster_url` TEXT

**ratings**
- `id` BIGINT PK
- `user_id` BIGINT
- `movie_id` BIGINT FK -> `movies.id`
- `rating` NUMERIC

### Example Supabase REST requests
```bash
curl "YOUR_SUPABASE_URL/rest/v1/movies?select=*" \
  -H "apikey: YOUR_SUPABASE_ANON_KEY" \
  -H "Authorization: Bearer YOUR_SUPABASE_ANON_KEY"
```

```bash
curl "YOUR_SUPABASE_URL/rest/v1/ratings?select=*" \
  -H "apikey: YOUR_SUPABASE_ANON_KEY" \
  -H "Authorization: Bearer YOUR_SUPABASE_ANON_KEY"
```

### Example Python demo API endpoints
- `GET /api/movies`
- `GET /api/users`
- `GET /api/recommend/content?movie_id=1`
- `GET /api/recommend/collaborative?user_id=1`

## Verification and deployment (if applicable)
### Verification
- Unit tests: `python -m unittest tests/test_recommender.py -v` (5 tests OK).
- Manual check: selecting Toy Story returns relevant family/animation recommendations (e.g. Inside Out, Finding Nemo), not unrelated adult comedy.
- Manual check: scores displayed as `X/10`.

### Deployment (static site)
1. Push repository to GitHub.
2. Ensure `index.html`, `app.js`, `config.json` are in repo root.
3. Enable GitHub Pages (Deploy from branch, main / root).
4. If using Supabase, set real URL/anon key in `config.json` and run `database.sql`.

### Screenshots
Add screenshots in `docs/screenshots/`:
- web demo home page
- content-based recommendation result
- collaborative filtering result
- tests passing

## References
- Ricci, F., Rokach, L., Shapira, B. (2015). *Recommender Systems Handbook*.
- Aggarwal, C. C. (2016). *Recommender Systems: The Textbook*.
- Google ML Recommendation Systems course: https://developers.google.com/machine-learning/recommendation
- Supabase documentation: https://supabase.com/docs
- TMDB image hosting (poster URLs used for demo): https://www.themoviedb.org/
