-- =========================================
-- GitHub Developer Intelligence - SQL Analysis
-- =========================================

---

-- 1. Top Languages by Popularity
-- Business Question:
-- Which programming languages dominate GitHub based on total stars?

---

SELECT language, SUM(stars) AS total_stars
FROM repos
GROUP BY language
ORDER BY total_stars DESC
LIMIT 10;

---

-- 2. Most Starred Repositories
-- Business Question:
-- Which repositories have the highest popularity overall?

---

SELECT name, stars
FROM repos
ORDER BY stars DESC
LIMIT 10;

---

-- 3. Fastest Growing Repositories
-- Business Question:
-- Which repositories are growing the fastest (based on stars per year)?

---

SELECT name, stars, repo_age_years, stars_per_year
FROM repos
ORDER BY stars_per_year DESC
LIMIT 10;

---

-- 4. Fastest Growing Repositories (Filtered)
-- Business Question:
-- Which repositories show sustainable growth (excluding very new repos)?

---

SELECT name, stars, repo_age_years, stars_per_year
FROM repos
WHERE repo_age_years > 0.5
ORDER BY stars_per_year DESC
LIMIT 10;

---

-- 5. Language Growth Analysis
-- Business Question:
-- Which programming languages are growing the fastest?

---

SELECT language, AVG(stars_per_year) AS avg_growth
FROM repos
WHERE repo_age_years > 0.5
GROUP BY language
ORDER BY avg_growth DESC
LIMIT 10;

---

-- 6. Average Stars by Language
-- Business Question:
-- Which languages have the most popular repositories on average?

---

SELECT language, AVG(stars) AS avg_stars
FROM repos
GROUP BY language
ORDER BY avg_stars DESC
LIMIT 10;

---

-- 7. Repository Age vs Popularity
-- Business Question:
-- How does repository age relate to total stars?

---

SELECT name, repo_age_years, stars
FROM repos
ORDER BY repo_age_years DESC;

---

-- 8. Most Forked Repositories
-- Business Question:
-- Which repositories have the highest community contribution (forks)?

---

SELECT name, forks
FROM repos
ORDER BY forks DESC
LIMIT 10;

---

-- 9. Repositories with Most Issues
-- Business Question:
-- Which repositories have the highest number of open issues?

---

SELECT name, issues
FROM repos
ORDER BY issues DESC
LIMIT 10;

---

-- 10. Language Distribution
-- Business Question:
-- What is the distribution of repositories across programming languages?

---

SELECT language, COUNT(*) AS repo_count
FROM repos
GROUP BY language
ORDER BY repo_count DESC;