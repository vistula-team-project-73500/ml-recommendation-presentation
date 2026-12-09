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

| Time | Topic |
|------|-------|
| 0:00 | Machine Learning and Recommendation Systems |
| 2:22 | Agenda |
| 4:45 | Learning Objectives |
| 7:07 | Why Recommendation Systems Matter |
| 9:29 | What Is Machine Learning? |
| 13:03 | Traditional Programming vs Machine Learning |
| 16:36 | Machine-Learning Pipeline |
| 20:10 | Data and Features |
| 23:43 | Train/Test Split |
| 27:17 | Types of Machine Learning |
| 30:50 | Common Algorithms |
| 34:24 | Evaluation and Overfitting |
| 37:57 | What Is a Recommendation System? |
| 40:55 | Types of Recommendation Systems |
| 43:53 | Content-Based Filtering |
| 47:26 | Cosine Similarity |
| 51:00 | Content-Based Example |
| 53:58 | Collaborative Filtering |
| 57:31 | Collaborative Filtering Example |
| 1:00:29 | Challenges |
| 1:03:27 | Hybrid Systems and Metrics |
| 1:06:25 | Dataset Used |
| 1:09:23 | Example Calculation: Interstellar |
| 1:12:21 | Cold Start and Fallback Behaviour |
| 1:15:19 | Demo Overview |
| 1:17:41 | Demo: Content-Based Filtering |
| 1:23:37 | Demo: Collaborative Filtering |
| 1:29:32 | Demo: Edge Cases |
| 1:33:06 | Project Structure |
| 1:36:39 | Architecture |
| 1:41:24 | Data Loading Code |
| 1:44:58 | Content-Based Code |
| 1:48:31 | Collaborative Code |
| 1:50:53 | GitHub Pages and Deployment |
| 1:53:16 | Supabase Integration |
| 1:56:49 | Testing |
| 2:00:23 | Limitations |
| 2:02:45 | Future Improvements |
| 2:05:07 | Summary |
| 2:08:41 | References and Questions |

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
