from bs4 import BeautifulSoup #extracts data from html file
import matplotlib.pyplot as plt
import pandas as pd


#Step 1: opens the HTML file
def load_local_html(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")
    return soup


#Step 2: Extracts the data from HTML
def extract_job_data(soup):
    jobs = []
    job_listings = soup.find_all("div", class_="job")

    for job in job_listings:
        title_tag =job.find("h2", class_="title")
        company_tag =job.find("div", class_="company_name")
        salary_tag =job.find("div", class_="salary")

        if title_tag and company_tag and salary_tag:
            title = title_tag.text.strip()
            company =company_tag.text.strip()
            salary_str =salary_tag.text.strip().replace("$", "").replace(",", "")

            try:
                salary = int(salary_str)
            except ValueError:
                print(f"⚠️ Could not parse salary for job: {title} — raw value: '{salary_str}'")
                salary = 0

            tags = [tag.text.strip().lower() for tag in job.find_all("span")] or [] #using soup finding all jog tags or [] is failsafe if no tags are found

            jobs.append({
                "title": title,
                "company": company,
                "salary": salary,
                "tags": tags
            })

    return jobs


#Step 3: gets users skills
def get_user_skills():
    skills= input("Enter your skills (comma-separated): ")
    return [skill.strip().lower() for skill in skills.split(',')] #string method in Python that splits a string into a list, using the specified delimiter (in this case, a comma ,).


#Step 4: Matches jobs based on user skills and suggested salary
def match_jobs(jobs, skills, min_salary):
    matched_jobs= [] #Creates an empty list to store jobs that match user input.

    for job in jobs:
        match_count = 0
        for skill in skills:
            if skill in job["tags"]:
                match_count += 1  #Increments the count if skill is found in job tags

        if match_count > 0 and job["salary"] >= min_salary:
            matched_jobs.append({
                "title":job["title"],
                "company":job["company"],
                "salary":job["salary"],
                "matched_skills":match_count
            })
    matched_jobs.sort(key=lambda job: job["matched_skills"], reverse=True) #sort builtin function
    return matched_jobs


#Step 5: Displays matching jobs
def display_matching_jobs(matching_jobs):
    if not matching_jobs:
        print("❌ No jobs found that match your skills and salary requirement.")
    else:
        print("\n📋 Top Matching Jobs:\n" + "-" * 30)
        for job in matching_jobs:
            print(f"Job Title: {job['title']}")
            print(f"Company: {job['company']}")
            print(f"Salary: ${job['salary']}")
            print(f"Matched Skills: {job['matched_skills']}")
            print("-" * 30)


#Step 6: Visualize trends
def visualize_trends(job_data, matching_jobs):
    # Collect skill frequencies from all jobs
    skill_counts = {}
    for job in job_data:
        for tag in job['tags']:
            if tag in skill_counts:
                skill_counts[tag] += 1
            else:
                skill_counts[tag] = 1

    # Bar Chart: Most in demand skills
    if skill_counts:
        sorted_skills = sorted(skill_counts.items(), key=lambda x: x[1], reverse=True)
        skills = []
        counts = []

        for skill, count in sorted_skills:
            skills.append(skill)
            counts.append(count)

        plt.figure(figsize=(12, 6))
        plt.bar(skills, counts, color='skyblue')
        plt.title("Skill Demand (Top Skills by Frequency)", fontsize=14)
        plt.xlabel("Skills", fontsize=12)
        plt.ylabel("Frequency", fontsize=12)
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.show()

    #Bar chart: for salary of matched jobs
    job_titles = [job['title'] for job in matching_jobs]
    salaries = [job['salary'] for job in matching_jobs]

    if job_titles and salaries:
        plt.figure(figsize=(12, 6))
        plt.barh(job_titles, salaries, color='lightcoral')
        plt.title("Salary Distribution of Matched Jobs", fontsize=14)
        plt.xlabel("Salary (in dollars)", fontsize=12)
        plt.ylabel("Job Titles", fontsize=12)
        plt.tight_layout()
        plt.show()

    # Pie Chart: Skill Demand
    if skill_counts:
        sorted_skills = sorted(skill_counts.items(), key=lambda x: x[1], reverse=True) #sorts in descending
        skill_names = []
        skill_freq = []
        for skill, count in sorted_skills:
            skill_names.append(skill)
            skill_freq.append(count)

        plt.figure(figsize=(8, 8))
        plt.pie(skill_freq, labels=skill_names, autopct='%1.1f%%', startangle=140, colors=plt.cm.Paired.colors)
        plt.title("Most In-Demand Skills (Percentage Breakdown)", fontsize=14)
        plt.tight_layout()
        plt.show()

    # Pie Chart: Top Companies by Job Listings (Matched Only)
    company_counts = {}
    for job in matching_jobs:
        company_counts[job['company']] = company_counts.get(job['company'], 0) + 1

    if company_counts:
        # Sort the company count dictionary by the number of jobs (largest first)
        sorted_companies = sorted(company_counts.items(), key=lambda item: item[1], reverse=True)

        # creates two empty lists
        company_names = []
        company_freq = []

        # use loop to fill the lists
        for item in sorted_companies:
            company_names.append(item[0])  #company names
            company_freq.append(item[1])  #amount of jobs from each company

        plt.figure(figsize=(8, 8))
        plt.pie(company_freq, labels=company_names, autopct='%1.1f%%', startangle=140, colors=plt.cm.Paired.colors)
        plt.title("Top Companies by Job Listings (Matched Only)", fontsize=14)
        plt.tight_layout()
        plt.show()

    #Pie Chart: All companies by job listings (all jobs)
    all_company_counts = {}
    for job in job_data:
        all_company_counts[job['company']] = all_company_counts.get(job['company'], 0) + 1

    if all_company_counts:
        # Sorts the companies by the number of jobs (highest to low)
        sorted_companies = sorted(all_company_counts.items(), key=lambda item: item[1], reverse=True)

        # empty lists to store company names and job counts
        company_names = []
        job_counts = []

        # Add the names and counts to the lists
        for item in sorted_companies:
            company_names.append(item[0])  # the company name
            job_counts.append(item[1])  # the job count

        plt.figure(figsize=(8, 8))
        plt.pie(job_counts, labels=company_names, autopct='%1.1f%%', startangle=140, colors=plt.cm.tab20.colors)
        plt.title("All Companies by Job Listings (Overall Openings)", fontsize=14)
        plt.tight_layout()
        plt.show()


#Step 7: Save matching jobs to CSV
def save_to_csv(matching_jobs, filename="matched_jobs.csv"):
    df = pd.DataFrame(matching_jobs) #converts the list into a dataframe using pandas
    df.to_csv(filename, index=False)
    print(f"✅ Matching jobs saved to {filename}")


#Main
if __name__ == "__main__":
    print("📄 Loading job listings from HTML...")
    soup = load_local_html("sample_jobs_with_salary.html")
    jobs = extract_job_data(soup)

    user_skills = get_user_skills()

    try:
        min_salary = int(input("Enter your minimum expected salary (in dollars): ").strip())
    except ValueError:
        print("⚠️ Invalid input. Using default minimum salary: $0")
        min_salary = 0

    print("\n🔍 Matching jobs with your skills and salary expectation...")
    matching_jobs = match_jobs(jobs, user_skills, min_salary)

    display_matching_jobs(matching_jobs)

    save = input("\n💾 Do you want to save matched jobs to CSV? (y/n): ").strip().lower()
    if save == 'y':
        save_to_csv(matching_jobs)

    print("\n📊 Visualizing trends...")
    visualize_trends(jobs, matching_jobs)
