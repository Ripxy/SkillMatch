# SkillMatch 🎯

[cite_start]SkillMatch is a Python-based job matching and data visualization tool designed to bridge the gap between static job listings and user-specific career exploration[cite: 9, 78]. [cite_start]Originally built as a 2nd-semester Python lab project at the Ghulam Ishaq Khan Institute of Engineering Sciences and Technology (GIKI) [cite: 1][cite_start], this tool processes local HTML job postings, filters them based on user-inputted skills and salary requirements, and generates insightful market trend analytics[cite: 9, 10].

## 🚀 Features

* [cite_start]**Data Extraction:** Parses locally stored HTML files to extract job titles, company names, salaries, and required skills[cite: 9, 30, 37].
* [cite_start]**Intelligent Filtering:** Matches available jobs against user-provided skills and a minimum salary expectation[cite: 10].
* **Visual Analytics:** Generates multiple charts to visualize market trends, including:
  * [cite_start]A bar chart of skill frequency across all jobs[cite: 58].
  * [cite_start]A horizontal bar chart of salaries for matched jobs[cite: 59].
  * [cite_start]A pie chart highlighting the most in-demand skills[cite: 60].
  * [cite_start]Pie charts detailing top hiring companies[cite: 61].
* [cite_start]**CSV Export:** Allows users to easily export their matched, curated job list to a `matched_jobs.csv` file[cite: 62, 63].

## 🛠️ Built With

[cite_start]This project leverages the following Python libraries[cite: 12]:
* [cite_start]**`BeautifulSoup` (`bs4`)**: Used for parsing HTML content to extract job listings and related details[cite: 13].
* [cite_start]**`matplotlib.pyplot`**: Used for generating data visualizations (bar and pie charts)[cite: 14].
* [cite_start]**`pandas`**: Used for structuring data and exporting matched job results to a CSV file[cite: 15].

## ⚙️ How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Ripxy/SkillMatch.git](https://github.com/Ripxy/SkillMatch.git)
