# SkillMatch 🎯

SkillMatch is a Python-based job matching and data visualization tool designed to bridge the gap between static job listings and user-specific career exploration[cite: 9, 78]. [cite_start]Originally built as a 2nd-semester Python lab project at the Ghulam Ishaq Khan Institute of Engineering Sciences and Technology (GIKI) [cite: 1][cite_start], this tool processes local HTML job postings, filters them based on user-inputted skills and salary requirements, and generates insightful market trend analytics[cite: 9, 10].

## 🚀 Features

Data Extraction: Parses locally stored HTML files to extract job titles, company names, salaries, and required skills.
Intelligent Filtering: Matches available jobs against user-provided skills and a minimum salary expectation.
Visual Analytics: Generates multiple charts to visualize market trends, including:
  A bar chart of skill frequency across all jobs.
  A horizontal bar chart of salaries for matched jobs.
  A pie chart highlighting the most in-demand skills.
  Pie charts detailing top hiring companies.
  CSV Export: Allows users to easily export their matched, curated job list to a `matched_jobs.csv` file.

## 🛠️ Built With

This project leverages the following Python libraries:
  `BeautifulSoup` (`bs4`)**: Used for parsing HTML content to extract job listings and related details.
  `matplotlib.pyplot`**: Used for generating data visualizations (bar and pie charts).
  `pandas`: Used for structuring data and exporting matched job results to a CSV file.

## ⚙️ How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Ripxy/SkillMatch.git](https://github.com/Ripxy/SkillMatch.git)
