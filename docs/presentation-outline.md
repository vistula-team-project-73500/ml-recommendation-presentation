# Presentation Outline (120 minutes)
## Topic: Machine Learning and Recommendation Systems
**Team:** Student 73500, Student 72786

> Use this as the basis for the editable `.pptx`. Copy each slide's bullets into slides and paste speaker notes into PowerPoint notes.

---

## Section A - Introduction (73500) — 8 min

### Slide 1 — Title
- Machine Learning and Recommendation Systems
- Team Project – IT
- Student 73500, Student 72786
- Date
**Speaker notes:** Introduce the team, topic, and goal of the presentation. Explain that we will cover theory, practical examples, a working demo, code walkthrough, architecture, and testing.

### Slide 2 — Agenda
- ML basics
- Recommendation system types
- Practical example
- Working demo
- Code walkthrough
- Architecture and testing
- Conclusion
**Speaker notes:** Briefly explain the structure and who presents each section.

### Slide 3 — Why Recommendation Systems Matter
- Netflix, YouTube, Spotify, Amazon, e-commerce
- Personalization saves user time
- Business value: engagement, retention, sales
**Speaker notes:** Give real-world examples. Ask: how does Netflix know what to show? This motivates ML-based recommendations.

---

## Section B - Machine Learning Basics (73500) — 25 min

### Slide 4 — What Is Machine Learning?
- ML = systems learn patterns from data
- Instead of hard-coded rules, model learns from examples
- Input data → model → prediction
**Speaker notes:** Define ML in simple terms. Contrast with rule-based systems.

### Slide 5 — ML Pipeline
- Collect data
- Clean/preprocess
- Train model
- Evaluate
- Deploy/use
**Speaker notes:** Walk through the pipeline. Connect each step to recommendation systems.

### Slide 6 — Types of ML
- Supervised learning (labels)
- Unsupervised learning (patterns/clusters)
- Reinforcement learning (feedback/rewards)
**Speaker notes:** Give examples. Recommendations often use supervised signals (ratings) or unsupervised similarity.

### Slide 7 — Features and Data
- User features: age, history, ratings
- Item features: genre, price, category
- Interaction data: clicks, ratings, purchases
**Speaker notes:** Explain that recommendation quality depends on good data.

### Slide 8 — Train/Test and Evaluation
- Split data into train/test
- Avoid overfitting
- Measure performance on unseen data
**Speaker notes:** Explain overfitting with a simple example.

### Slide 9 — Common Metrics
- RMSE / MAE for rating prediction
- Precision@K / Recall@K for recommendations
- Accuracy is not always enough
**Speaker notes:** Give a small example: recommending 5 movies, how many are relevant?

---

## Section C - Recommendation Systems Theory (72786) — 30 min

### Slide 10 — What Is a Recommendation System?
- Predicts what a user may like
- Uses past behavior, item properties, or both
- Output: ranked list of items
**Speaker notes:** Define the problem. Mention top-N recommendations.

### Slide 11 — Types of Recommendation Systems
- Content-based filtering
- Collaborative filtering
- Hybrid systems
**Speaker notes:** Overview of the three main approaches.

### Slide 12 — Content-Based Filtering
- Uses item features
- "If you liked this, you may like similar items"
- Example: same genre/director/category
**Speaker notes:** Use movie genres as example. Easy to explain and implement.

### Slide 13 — Cosine Similarity
- Represent items as vectors
- Measure angle/similarity between vectors
- Score from 0 to 1
**Speaker notes:** Show simple genre vector example: Matrix [Action,Sci-Fi], Inception [Action,Sci-Fi,Thriller].

### Slide 14 — Collaborative Filtering
- Uses user-item interactions
- "Users similar to you liked..."
- User-based / item-based / matrix factorization
**Speaker notes:** Explain intuition. No need for item metadata, but needs interaction data.

### Slide 15 — Collaborative Filtering Example
- User A likes Matrix, Inception
- User B likes Matrix, Inception, Interstellar
- Recommend Interstellar to A
**Speaker notes:** Walk through a small table.

### Slide 16 — Hybrid Systems
- Combine content-based + collaborative
- Better coverage and quality
- Used in real platforms
**Speaker notes:** Explain why real systems combine methods.

### Slide 17 — Challenges
- Cold start (new user/new item)
- Data sparsity
- Scalability
- Bias/filter bubbles
**Speaker notes:** Give practical examples. Mention how cold start is handled in our demo.

---

## Section D - Practical Example (73500) — 10 min

### Slide 18 — Dataset Used
- `movies.csv`: movie_id, title, genres
- `ratings.csv`: user_id, movie_id, rating
- Small dataset for clear demonstration
**Speaker notes:** Show the CSV structure. Explain why a small dataset is good for teaching.

### Slide 19 — Example Calculation
- Matrix genres: Action, Sci-Fi
- Inception genres: Action, Sci-Fi, Thriller
- Similarity high because genres overlap
**Speaker notes:** Show manual reasoning before code demo.

---

## Section E - Working Demo (72786) — 15 min

### Slide 20 — Demo Overview
- CLI demo: `python src/demo.py`
- Web demo: `python src/app.py`
- Browser: `http://127.0.0.1:8000`
**Speaker notes:** Explain what will be shown.

### Slide 21 — Demo: Content-Based
- Select "The Matrix"
- Show top similar movies
**Speaker notes:** Run web app and show recommendations. Explain why Avengers/Inception appear.

### Slide 22 — Demo: Collaborative
- Select User 1
- Show recommended movies
**Speaker notes:** Explain that recommendations come from similar users' ratings.

### Slide 23 — Demo: Cold Start
- Use unknown user (999 in CLI)
- Show popular fallback
**Speaker notes:** Demonstrate how system handles missing user history.

---

## Section F - Code Walkthrough (73500) — 15 min

### Slide 24 — Project Structure
- `src/recommender.py`
- `src/app.py`
- `src/demo.py`
- `data/`
- `tests/`
**Speaker notes:** Show repository structure.

### Slide 25 — Data Loading
- `load_movies()`
- `load_ratings()`
**Speaker notes:** Explain CSV loading and data structures.

### Slide 26 — Cosine Similarity Code
- `_cosine(vec_a, vec_b)`
- dot product / norms
**Speaker notes:** Walk through the function briefly.

### Slide 27 — Content-Based Function
- `recommend_content_based()`
- compares genre vectors
- sorts by score
**Speaker notes:** Explain input, processing, output.

### Slide 28 — Collaborative Function
- `recommend_collaborative()`
- builds user-rating vectors
- finds similar users
- scores unseen movies
**Speaker notes:** Explain weighting by similarity.

### Slide 29 — Web App/API
- `/api/movies`
- `/api/users`
- `/api/recommend/content`
- `/api/recommend/collaborative`
**Speaker notes:** Show how UI calls API and displays results.

---

## Section G - Architecture and Testing (72786) — 12 min

### Slide 30 — Architecture Diagram
- User → UI → App → Recommendation logic → CSV data
- Result back to UI
**Speaker notes:** Show Mermaid/diagram. Explain separation of concerns.

### Slide 31 — Testing
- `python -m unittest tests/test_recommender.py -v`
- 5 tests passing
**Speaker notes:** Run tests live or show screenshot.

### Slide 32 — Test Cases
- content-based returns results
- excludes selected movie
- collaborative returns results
- cold-start fallback works
- unknown movie raises error
**Speaker notes:** Explain why each test matters.

### Slide 33 — Limitations
- Small dataset
- Simple similarity model
- No real-time learning
- Cold start and bias possible
**Speaker notes:** Be honest about limitations.

### Slide 34 — Future Improvements
- Larger dataset (MovieLens)
- Matrix factorization / embeddings
- User accounts and feedback
- Hybrid ranking
- A/B testing
**Speaker notes:** Suggest realistic improvements.

---

## Section H - Conclusion (Both) — 5 min

### Slide 35 — Summary
- ML learns patterns from data
- Content-based uses item features
- Collaborative uses user behavior
- Demo shows both approaches
**Speaker notes:** Summarize key takeaways.

### Slide 36 — References / Q&A
- List references from README
- Thank audience
**Speaker notes:** Invite questions.

---

## Timing Check
- Intro: 8 min
- ML basics: 25 min
- Recommendation theory: 30 min
- Practical example: 10 min
- Demo: 15 min
- Code walkthrough: 15 min
- Architecture/testing: 12 min
- Conclusion: 5 min
**Total: 120 min** (can expand demo/Q&A by 5–10 min if needed)
