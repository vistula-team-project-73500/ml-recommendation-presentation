# Presentation Outline (120 minutes)
## Topic: Machine Learning and Recommendation Systems
**Team:** Student 73500, Student 72786

> Use this as the basis for the editable `.pptx`. Copy each slide title/bullets into PowerPoint and paste the **Speaker notes (what to say)** into PowerPoint Notes.

---

## How to use this file
- **Target length:** 120–130 minutes (minimum 120 min).
- **Suggested split:** Student 73500 = ML basics + demo/code/testing. Student 72786 = recommendation theory + architecture/metrics/conclusion.
- **During demo:** explain *why* each result appears (genre overlap / similar users). This adds clear technical value and time.

---

## Screenshot checklist (what to capture and put into the presentation)

Take these screenshots after the site is deployed and working (GitHub Pages). Save them into `docs/screenshots/` and also insert into the PPT.

| # | Screenshot to take | Suggested filename | Put in slide |
|---|---|---|---|
| 1 | GitHub repository home page (showing files: `index.html`, `app.js`, `images/`, `README.md`) | `repo-home.png` | Slide 28 / 30 |
| 2 | Live demo home page (hero + “Recommendation Dashboard” visible) | `demo-home.png` | Slide 32 |
| 3 | Content-based example: select **The Matrix** and show recommendations | `content-matrix.png` | Slide 33 |
| 4 | Content-based example: select **Interstellar** and show recommendations | `content-interstellar.png` | Slide 33 / Extra |
| 5 | Collaborative example: select **User 1** and show recommendations | `collab-user1.png` | Slide 34 |
| 6 | Collaborative example: select another user (e.g. User 2/User 3) | `collab-user2.png` | Slide 34 |
| 7 | Data source/status area showing “Data source: Supabase.” (or fallback) | `data-source.png` | Slide 31 / 35 |
| 8 | Supabase `movies` table (or SQL Editor with schema) | `supabase-movies.png` | Slide 31 |
| 9 | Supabase `ratings` table | `supabase-ratings.png` | Slide 31 |
| 10 | Code snippet screenshot: `recommendContentBased()` in `app.js` | `code-content-based.png` | Slide 37 |
| 11 | Code snippet screenshot: `recommendCollaborative()` in `app.js` | `code-collaborative.png` | Slide 38 |
| 12 | Code snippet screenshot: `loadFromSupabase()` / fallback logic | `code-data-loading.png` | Slide 36 |
| 13 | Architecture diagram (use `docs/screenshots/architecture.png` or draw your own) | `architecture.png` | Slide 30 |
| 14 | Python tests passing (`python -m unittest tests/test_recommender.py -v`) | `tests-passing.png` | Slide 39 |
| 15 | GitHub Pages settings (Branch `main`, root) or live URL bar | `github-pages.png` | Slide 29 |
| 16 | Project folder structure in VS Code / Explorer | `project-structure.png` | Slide 30 |

**Screenshot tips**
- Use full browser width (desktop) so the layout looks clean.
- Capture the URL bar in demo screenshots to prove it’s the live GitHub Pages site.
- For code screenshots, zoom in so text is readable (or copy code into PPT as monospace text).
- If a poster image is missing in a screenshot, refresh once before capturing.

---

## Section A — Introduction (Student 73500) — 8 min

### Slide 1 — Title (2 min)
**On slide:**
- Machine Learning and Recommendation Systems
- Team Project – IT
- Student 73500, Student 72786
- Date / Course

**Speaker notes (what to say):**
“Hello everyone. Today we will present our Team Project IT topic: *Machine Learning and Recommendation Systems*. My name is [Name, Student ID 73500], and this is my teammate [Name, Student ID 72786]. In this presentation we will explain the basics of machine learning, then focus on recommendation systems, and finally show our working movie recommendation demo, including the code, architecture, and tests.”

### Slide 2 — Agenda (2 min)
**On slide:**
- ML basics
- Recommendation system types
- Practical example / dataset
- Working demo
- Code walkthrough
- Architecture and testing
- Conclusion / Q&A

**Speaker notes (what to say):**
“Our presentation has three main parts. First, we introduce machine learning: what it is, how the ML pipeline works, common algorithm types, and evaluation. Second, we explain recommendation systems, especially content-based and collaborative filtering. Third, we demonstrate our working movie recommendation project, walk through the code and architecture, and finish with testing, limitations, and future improvements.”

### Slide 3 — Learning Objectives (2 min)
**On slide:**
- Understand what ML is
- Understand ML pipeline and learning types
- Understand recommendation systems
- See a working demo + code

**Speaker notes (what to say):**
“By the end of this presentation, you should understand what machine learning is and how a typical ML workflow looks. You should be able to distinguish supervised, unsupervised, and basic recommendation approaches. You should also understand the difference between content-based and collaborative filtering, and see how we implemented both in a real working web demo.”

### Slide 4 — Why Recommendation Systems Matter (2 min)
**On slide:**
- Netflix, YouTube, Spotify, Amazon
- Personalization saves time
- Business value: engagement, retention, sales

**Speaker notes (what to say):**
“Recommendation systems are one of the most visible uses of machine learning. Platforms like Netflix, YouTube, Spotify, and Amazon use them to suggest movies, videos, music, or products. They solve information overload: users cannot search through everything manually. Good recommendations improve user experience and also create business value through engagement and retention.”

---

## Section B — Machine Learning Basics (Student 73500) — 25 min

### Slide 5 — What Is Machine Learning? (4 min)
**On slide:**
- ML = systems learn patterns from data
- Not only hard-coded rules
- Data + algorithm → model → prediction

**Speaker notes (what to say):**
“Machine learning is a field of AI where systems learn patterns from data instead of being programmed with fixed rules for every case. In traditional programming, a developer writes explicit rules. In machine learning, we provide examples and an algorithm learns a model. That model can then make predictions on new data. For example, instead of manually defining every spam rule, we train a model using spam and non-spam examples.”

### Slide 6 — Traditional Programming vs ML (3 min)
**On slide:**
- Traditional: data + rules = output
- ML: data + expected output = model
- Model used for new predictions

**Speaker notes (what to say):**
“This comparison is important. Traditional programming gives the computer rules. Machine learning gives the computer examples and lets it learn the rules/model. After training, we use that model on new inputs. This is useful when rules are too complex or change over time.”

### Slide 7 — ML Pipeline (5 min)
**On slide:**
- Define problem
- Collect data
- Clean/preprocess
- Train model
- Evaluate
- Deploy/use

**Speaker notes (what to say):**
“A typical ML pipeline starts with defining the problem: what do we want to predict? Then we collect data. Next we clean and preprocess it because real data is messy. We train a model, evaluate it on unseen data, and deploy it. This process is iterative. If performance is poor, we improve data, features, or the model. In our project, the ‘model’ is simple recommendation logic, but the same pipeline thinking applies.”

### Slide 8 — Data and Features (4 min)
**On slide:**
- Features = input variables
- Label = target output (supervised)
- Example: movie genres, user ratings

**Speaker notes (what to say):**
“Features are the input variables used by a model. Labels are the correct outputs in supervised learning. For example, in house price prediction, features can be size and location, and the label is price. In our project, movie genres are item features. User ratings are interaction data that help collaborative filtering.”

### Slide 9 — Train/Test Split (3 min)
**On slide:**
- Train set: learn patterns
- Test set: evaluate on unseen data
- Helps detect overfitting

**Speaker notes (what to say):**
“We usually split data into training and testing sets. The model learns on training data and is evaluated on test data. This checks whether it can generalize to new cases. A common split is 80/20. Without this separation, a model might look good but fail in real use.”

### Slide 10 — Types of ML (4 min)
**On slide:**
- Supervised learning
- Unsupervised learning
- Reinforcement learning

**Speaker notes (what to say):**
“Supervised learning uses labeled data, such as predicting a rating or class. Unsupervised learning finds patterns without labels, such as clustering similar users. Reinforcement learning learns by trial and error using rewards. Recommendation systems can use ideas from all three, but our demo mainly uses supervised-like rating data and similarity-based methods.”

### Slide 11 — Common Algorithms (4 min)
**On slide:**
- Linear/Logistic Regression
- Decision Trees / Random Forest
- K-Means
- Neural Networks

**Speaker notes (what to say):**
“Common ML algorithms include linear regression for numeric prediction, logistic regression for classification, decision trees and random forests for rule-based learning, K-means for clustering, and neural networks for complex patterns. Algorithm choice depends on the problem, data, and resources. For recommendations, similarity methods, matrix factorization, and deep learning are common.”

### Slide 12 — Evaluation and Overfitting (4 min)
**On slide:**
- Accuracy, Precision, Recall, F1
- RMSE/MAE
- Overfitting vs underfitting

**Speaker notes (what to say):**
“Evaluation tells us if the model works. Classification uses accuracy, precision, recall, and F1. Regression uses RMSE or MAE. Recommendation systems may use precision@k, recall@k, or rating error metrics. Overfitting means the model memorizes training data but fails on new data. Underfitting means it’s too simple. We want good generalization.”

---

## Section C — Recommendation Systems Theory (Student 72786) — 30 min

### Slide 13 — What Is a Recommendation System? (4 min)
**On slide:**
- Suggests relevant items to users
- Uses item features / user behavior
- Output: ranked list (Top-N)

**Speaker notes (what to say):**
“A recommendation system suggests items a user may like. It uses item properties, user preferences, ratings, or behavior. The output is usually a ranked list of recommendations. In our project, the items are movies and the output is top recommended movies with scores.”

### Slide 14 — Types of Recommendation Systems (3 min)
**On slide:**
- Content-based filtering
- Collaborative filtering
- Hybrid systems

**Speaker notes (what to say):**
“There are three common approaches. Content-based filtering uses item features. Collaborative filtering uses user behavior and similarities between users or items. Hybrid systems combine both. We implemented content-based and collaborative filtering in our demo.”

### Slide 15 — Content-Based Filtering (5 min)
**On slide:**
- Recommend similar items
- Uses item features (genres)
- “If you liked this, you may like similar items”

**Speaker notes (what to say):**
“Content-based filtering recommends items similar to ones the user liked, based on features. In our movie demo, the feature is genre. If a movie is Action and Sci-Fi, we recommend other movies with similar genres. The advantage is that it doesn’t need other users’ data. The limitation is that it can recommend very similar items and miss variety.”

**Screenshot to use:** `content-matrix.png`

### Slide 16 — Cosine Similarity (5 min)
**On slide:**
- Convert genres into vectors
- Measure similarity (0 to 1)
- Higher overlap = higher score

**Speaker notes (what to say):**
“We represent each movie as a genre vector. For example, Matrix can be Action/Sci-Fi, Inception can be Action/Sci-Fi/Thriller. Cosine similarity measures how close these vectors are. We convert the result to a 1–10 score for the UI. This makes the recommendation easy to understand for users.”

**Screenshot to use:** `code-content-based.png` (or a small vector example table on slide)

### Slide 17 — Content-Based Example (3 min)
**On slide:**
- Matrix: Action, Sci-Fi
- Inception: Action, Sci-Fi, Thriller
- Similar because genres overlap

**Speaker notes (what to say):**
“For example, if the selected movie is *The Matrix*, the system finds movies with overlapping genres. *Inception* shares Action and Sci-Fi, so it scores highly. *John Wick* shares Action but not Sci-Fi. A romance movie gets a lower score. This is why genre choice affects recommendations.”

**Screenshot to use:** `content-matrix.png`

### Slide 18 — Collaborative Filtering (5 min)
**On slide:**
- Uses ratings/interactions
- “Users similar to you liked...”
- User-based / item-based

**Speaker notes (what to say):**
“Collaborative filtering uses user-item interactions, such as ratings. The idea is: if two users rated movies similarly in the past, they may like similar movies in the future. It does not require movie genre metadata. In our demo we use a simple user-based collaborative filtering approach.”

**Screenshot to use:** `collab-user1.png`

### Slide 19 — Collaborative Example (4 min)
**On slide:**
- User A likes Matrix, Inception
- User B likes Matrix, Inception, Interstellar
- Recommend Interstellar to A

**Speaker notes (what to say):**
“Imagine User A and User B both like Matrix and Inception. User B also likes Interstellar. Since their tastes are similar, Interstellar is a good recommendation for User A. In our app, we calculate similarity between users and then score unseen movies using weighted ratings.”

### Slide 20 — Challenges (4 min)
**On slide:**
- Cold start
- Data sparsity
- Scalability
- Bias/filter bubbles

**Speaker notes (what to say):**
“Recommendation systems have challenges. Cold start happens when a new user or item has no data. Sparsity means few ratings compared to all possible user-item pairs. Scalability matters with large platforms. Bias and filter bubbles can also appear. In our demo we handle cold start with a popular-movie fallback.”

### Slide 21 — Hybrid Systems and Metrics (4 min)
**On slide:**
- Hybrid = content + collaborative
- Metrics: Precision@K, Recall@K, RMSE
- Real systems also track CTR/watch time

**Speaker notes (what to say):**
“Hybrid systems combine methods to improve quality. For example, content-based helps when there is little rating data, and collaborative filtering helps personalization. Metrics include Precision@K, Recall@K, and RMSE. Real platforms also measure click-through rate and watch time. Our demo focuses on explaining the two core methods clearly.”

---

## Section D — Practical Example / Dataset (Student 73500) — 10 min

### Slide 22 — Dataset Used (3 min)
**On slide:**
- Movies: id, title, genres, poster
- Ratings: user_id, movie_id, rating
- Small dataset for clear demo

**Speaker notes (what to say):**
“Our dataset is intentionally small so the logic is easy to explain. The movies table contains movie id, title, genres, and poster URL. The ratings table contains user id, movie id, and rating. We can store this in Supabase or use built-in fallback data in the frontend.”

**Screenshot to use:** `supabase-movies.png`, `supabase-ratings.png`

### Slide 23 — Example Calculation (4 min)
**On slide:**
- Interstellar: Sci-Fi, Drama
- Similar movies share Sci-Fi or Drama
- Score converted to 1–10

**Speaker notes (what to say):**
“Let’s take Interstellar as an example. Its genres are Sci-Fi and Drama. Movies that share Sci-Fi or Drama get higher similarity than unrelated movies. We compute cosine similarity and map it to a 1–10 score. This is why the recommendations are explainable.”

**Screenshot to use:** `content-interstellar.png`

### Slide 24 — Cold Start / Fallback (3 min)
**On slide:**
- Missing user → popular fallback
- Missing Supabase config → local fallback
- Missing poster → placeholder

**Speaker notes (what to say):**
“We added fallback behavior to make the demo robust. If Supabase is not configured, the app uses local sample data. If a selected user has no history, collaborative filtering can fall back to popular items. If a poster image fails, the UI shows a placeholder instead of breaking the layout.”

**Screenshot to use:** `data-source.png`

---

## Section E — Working Demo (Student 72786 / 73500) — 15 min

### Slide 25 — Demo Overview (2 min)
**On slide:**
- Live site (GitHub Pages)
- Select movie → content-based
- Select user → collaborative

**Speaker notes (what to say):**
“Now we will show the live demo. The application is hosted on GitHub Pages. We can choose a movie for content-based recommendations, or choose a user for collaborative recommendations. The results show poster, title, genres, score, and reason.”

**Screenshot to use:** `demo-home.png`

### Slide 26 — Demo: Content-Based (5 min)
**On slide:**
- Select “The Matrix”
- Click “Recommend Similar Movies”
- Explain top results

**Speaker notes (what to say):**
“I select *The Matrix* and click Recommend Similar Movies. The system compares genres and returns similar movies. We can see the score out of 10 and the reason ‘Similar genres’. For example, Action/Sci-Fi movies rank higher. This demonstrates feature-based similarity.”

**Screenshot to use:** `content-matrix.png`

### Slide 27 — Demo: Collaborative (5 min)
**On slide:**
- Select “User 1”
- Click “Recommend For User”
- Explain top results

**Speaker notes (what to say):**
“Now I select User 1 and click Recommend For User. The system looks at users with similar rating patterns and recommends movies User 1 has not rated yet. The score is based on weighted ratings from similar users. This demonstrates collaborative filtering.”

**Screenshot to use:** `collab-user1.png`

### Slide 28 — Demo: Edge Cases (3 min)
**On slide:**
- Duplicate prevention
- Poster fallback
- Supabase/local fallback

**Speaker notes (what to say):**
“We also tested edge cases. The app removes duplicate movies/recommendations, handles missing posters, and still works when Supabase is unavailable. This makes the demo more reliable for real presentation conditions.”

**Screenshot to use:** `data-source.png`

---

## Section F — Code Walkthrough (Student 73500) — 15 min

### Slide 29 — Project Structure (3 min)
**On slide:**
- `index.html` – UI
- `app.js` – logic + rendering
- `config.json` – Supabase config
- `database.sql` – DB schema/data
- `images/` – posters
- `tests/` – Python tests

**Speaker notes (what to say):**
“This is the project structure. The main web app is static: `index.html` contains the UI and `app.js` contains the recommendation logic. `config.json` stores Supabase settings. `database.sql` creates tables and sample data. The `images` folder contains posters used by GitHub Pages. We also keep Python tests to validate the core logic.”

**Screenshot to use:** `project-structure.png`, `repo-home.png`

### Slide 30 — Architecture (4 min)
**On slide:**
- Browser loads HTML/CSS/JS
- JS loads Supabase or fallback data
- Recommendation logic runs
- Results rendered as movie cards

**Speaker notes (what to say):**
“The architecture is simple. The browser loads the static page. JavaScript tries to load movies and ratings from Supabase. If Supabase is not available, it uses fallback data. Then the app runs content-based or collaborative recommendation functions and renders the cards. This separation keeps the demo easy to deploy and understand.”

**Screenshot to use:** `architecture.png`

### Slide 31 — Data Loading Code (3 min)
**On slide:**
- `loadFromSupabase()`
- `init()` fallback
- `normalizeMovie()`

**Speaker notes (what to say):**
“In code, `loadFromSupabase()` reads config and calls Supabase REST endpoints. `init()` uses Supabase data when possible, otherwise fallback arrays. `normalizeMovie()` cleans the data format, converts genres to arrays, and resolves poster paths. This makes the app tolerant to different data sources.”

**Screenshot to use:** `code-data-loading.png`

### Slide 32 — Content-Based Code (3 min)
**On slide:**
- Build genre vectors
- `cosine()`
- Sort by score (1–10)

**Speaker notes (what to say):**
“The content-based function takes the selected movie, builds a genre vector, compares it with other movies using cosine similarity, and maps similarity to a score from 1 to 10. It excludes the selected movie, removes duplicates, sorts results, and returns the top recommendations.”

**Screenshot to use:** `code-content-based.png`

### Slide 33 — Collaborative Code (2 min)
**On slide:**
- Build user-rating vectors
- Find similar users
- Weighted score for unseen movies

**Speaker notes (what to say):**
“The collaborative function builds ratings per user, computes similarity between the selected user and others, then scores unseen movies using weighted ratings. It returns top results with a reason label. If there is no matching user, it falls back to popular movies.”

**Screenshot to use:** `code-collaborative.png`

---

## Section G — Architecture and Testing (Student 72786) — 12 min

### Slide 34 — GitHub Pages / Deployment (2 min)
**On slide:**
- Static site hosted on GitHub Pages
- Images served from same repo
- Public demo URL

**Speaker notes (what to say):**
“We deployed the demo as a static GitHub Pages site. This is ideal because the app is frontend-only and can optionally connect to Supabase. Hosting posters in the same repository avoids blocked third-party image links.”

**Screenshot to use:** `github-pages.png`

### Slide 35 — Supabase Integration (3 min)
**On slide:**
- `movies` and `ratings` tables
- REST API + anon key
- RLS read policy for demo

**Speaker notes (what to say):**
“Supabase stores our data in two tables. The frontend reads data through the REST API. For the demo, we enabled read access for the public anon key. The app also works without Supabase because it has fallback data, which makes it safer to present.”

### Database Schema (Mermaid diagram)

```mermaid
erDiagram
    MOVIES ||--|{ RATINGS : "has"
    MOVIES {
        int id PK
        text title
        text genres
        text poster_url
    }
    RATINGS {
        int id PK
        int user_id
        int movie_id FK
        decimal rating
    }
```

**Screenshot to use:** `supabase-schema.png`

### Slide 36 — Testing (3 min)
**On slide:**
- Python unit tests
- `python -m unittest tests/test_recommender.py -v`
- Core logic verified

**Speaker notes (what to say):**
“We included unit tests for the recommender logic. The tests verify that content-based recommendations return results, exclude the selected movie, and produce relevant recommendations. They also verify collaborative recommendations and cold-start behavior. This gives confidence that the main logic works.”

**Screenshot to use:** `tests-passing.png`

### Slide 37 — Limitations (2 min)
**On slide:**
- Small dataset
- Genres only (content-based)
- Simple collaborative method
- No real user accounts

**Speaker notes (what to say):**
“Our project is a prototype. The dataset is small, content-based filtering uses only genres, and collaborative filtering is simple. We don’t have user authentication or real-time learning. Recommendation quality depends on available data.”

### Slide 38 — Future Improvements (2 min)
**On slide:**
- More metadata (cast, description, year)
- Better models (TF-IDF, embeddings, matrix factorization)
- User login + feedback
- Evaluation dashboard

**Speaker notes (what to say):**
“Future improvements include richer movie metadata, better similarity models, hybrid ranking, user accounts, and real feedback loops. We could also evaluate recommendations with Precision@K or online metrics like click-through rate.”

---

## Section H — Conclusion (Both) — 5 min

### Slide 39 — Summary (3 min)
**On slide:**
- ML learns patterns from data
- Content-based uses item features
- Collaborative uses user behavior
- Working demo shows both

**Speaker notes (what to say):**
“To summarize, machine learning learns patterns from data and helps automate predictions. Recommendation systems apply ML to suggest relevant items. We demonstrated two main approaches: content-based filtering using genres and collaborative filtering using similar users’ ratings. Our demo shows how these methods work in practice.”

### Slide 40 — References / Q&A (2 min)
**On slide:**
- GitHub repo link
- GitHub Pages demo link
- YouTube link
- References

**Speaker notes (what to say):**
“Thank you for your attention. Here are our project links and references. We are ready to answer questions about the theory, the recommendation logic, or the implementation.”

---

## Extra slides (if needed to reach/exceed 120 min)

### Extra 1 — Why cosine similarity? (2–3 min)
**Speaker notes (what to say):**
“Cosine similarity is useful because it measures directional similarity between vectors. For genre vectors, it tells us how much two movies overlap regardless of vector size in a simple way.”

### Extra 2 — Why GitHub Pages + Supabase? (2–3 min)
**Speaker notes (what to say):**
“GitHub Pages is simple for static hosting. Supabase gives us a real database and REST API. Together they show a realistic frontend + backend data flow while keeping deployment easy.”

### Extra 3 — Manual test cases (3 min)
**Speaker notes (what to say):**
“We manually tested the demo by selecting different movies and users, checking duplicate prevention, checking poster loading, and verifying fallback behavior when Supabase is unavailable.”

### Extra 4 — Risks and fixes during development (3 min)
**Speaker notes (what to say):**
“We faced issues like blocked external poster URLs, Supabase old data, and duplicate rows. We fixed them by hosting images locally in the repo, mapping titles to local posters, and adding dedupe logic.”

---

## Final pre-submission checklist
- [ ] Replace GitHub usernames in README
- [ ] Add YouTube link to README
- [ ] Add final PPT (`presentation.pptx`) to repo
- [ ] Add screenshots to `docs/screenshots/`
- [ ] Verify GitHub Pages demo works
- [ ] Verify Supabase has no duplicate movies
- [ ] Submit repo + YouTube + PPT in Platon