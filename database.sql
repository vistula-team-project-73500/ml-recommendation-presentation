-- Supabase schema for Movie Recommendation demo
CREATE TABLE IF NOT EXISTS movies (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  title TEXT NOT NULL,
  genres TEXT NOT NULL,
  poster_url TEXT
);

CREATE TABLE IF NOT EXISTS ratings (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  user_id BIGINT NOT NULL,
  movie_id BIGINT NOT NULL REFERENCES movies(id) ON DELETE CASCADE,
  rating NUMERIC NOT NULL
);

INSERT INTO movies (title, genres, poster_url) VALUES
('The Matrix','Action|Sci-Fi','https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg'),
('John Wick','Action|Thriller','https://image.tmdb.org/t/p/w500/fZPSd91yGE9fCcCe6OoQr6E3Bev.jpg'),
('Inception','Action|Sci-Fi|Thriller','https://image.tmdb.org/t/p/w500/ljsZTbVsrQSqZgWeep2B1QiDKuh.jpg'),
('The Notebook','Romance|Drama','https://image.tmdb.org/t/p/w500/rNzQyW4f8B8cQeg7Dgj3n6eT5k9.jpg'),
('Pride and Prejudice','Romance|Drama','https://image.tmdb.org/t/p/w500/sGjIvtVvTlWnia2zfJfHz81pZ9Q.jpg'),
('Interstellar','Sci-Fi|Drama','https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg'),
('The Dark Knight','Action|Crime|Drama','https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg'),
('Toy Story','Animation|Family|Comedy','https://image.tmdb.org/t/p/w500/uXDfjJbdP4ijW5hWSBrPrlKpxab.jpg'),
('Finding Nemo','Animation|Family|Adventure','https://image.tmdb.org/t/p/w500/eHuGQ10FUzK1mdOY69wF5pGgEf5.jpg'),
('The Hangover','Comedy','https://image.tmdb.org/t/p/w500/uluhlXubGu1VxU63X9VHCLWDAYP.jpg'),
('Avengers','Action|Sci-Fi|Adventure','https://image.tmdb.org/t/p/w500/RYMX2wcKCBAr24UyPD7xwmjaTn.jpg'),
('Titanic','Romance|Drama','https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg'),
('Shutter Island','Thriller|Drama|Mystery','https://image.tmdb.org/t/p/w500/nrmXQ0zcZUL8jFLrakWc90IR8z9.jpg'),
('The Godfather','Crime|Drama','https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsRolD1fZdja1.jpg'),
('Inside Out','Animation|Family|Comedy','https://image.tmdb.org/t/p/w500/2H1TmgdfNtsKlU9jKdeNyYL5y8T.jpg');

INSERT INTO ratings (user_id, movie_id, rating) VALUES
(1,1,5),(1,2,4),(1,3,5),(1,7,4),(1,11,5),
(2,4,5),(2,5,4),(2,12,5),(2,6,3),
(3,8,5),(3,9,4),(3,15,5),(3,10,4),
(4,1,4),(4,3,5),(4,6,5),(4,13,4),
(5,2,5),(5,7,5),(5,14,5),(5,3,4),
(6,4,4),(6,5,5),(6,12,4),(6,13,3),
(7,8,4),(7,9,5),(7,10,3),(7,15,4),
(8,1,5),(8,11,4),(8,2,4),(8,6,5);

GRANT USAGE ON SCHEMA public TO anon;
GRANT SELECT ON TABLE movies, ratings TO anon;

ALTER TABLE movies ENABLE ROW LEVEL SECURITY;
ALTER TABLE ratings ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "public read movies" ON movies;
DROP POLICY IF EXISTS "public read ratings" ON ratings;
CREATE POLICY "public read movies" ON movies FOR SELECT TO anon USING (true);
CREATE POLICY "public read ratings" ON ratings FOR SELECT TO anon USING (true);
