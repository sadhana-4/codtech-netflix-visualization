# Task 3: Netflix Content Visualization

Reference copy of the original CodTech project prepared with AI assistance. Third-party sources and their terms remain credited below.
- **Name:** SADHANA BM
- **Intern ID:** CIS817
- **Internship duration:** `4 weeks`
- **Project name:** Netflix Content Visualization

**CodTech Data Science Internship**

## Run on Windows
Extract the project folder. Double-click **dashboard.html** to open it in Chrome or Edge. The whole dashboard works offline; there is no install, account, or server to start.

To rebuild after changing the CSV or template, open Command Prompt in this folder and run `py build.py` (or `python build.py` if that is your Python command). To run the optional browser checks: `py -m pip install playwright`, `py -m playwright install chromium`, then `py test_dashboard.py`.

## What to demo
1. Open the dashboard. The snapshot contains **7,787 titles**: **5,377 movies** and **2,410 TV shows**.
2. Set Country to **India**. The count becomes **990** catalog records tagged with India. Select TV Show or a release year to narrow it further.
3. Show how all charts and the table respond, then clear filters. With no filters, the leading country tag is the United States (3,297 titles), and 2019 has the most recorded additions (2,153).
4. Click Next in the title table to show pagination. Search for a title and explain that release year and date added are different.

## Method
Python reads the CSV and embeds the seven dashboard fields in the generated HTML. Browser-native JavaScript filters the embedded records, then recomputes totals and grouped counts. Country and category are comma-separated tags; a title can count once per unique tag. Ten unknown addition dates are excluded from the addition-year chart but remain in title counts. Addition years are displayed in chronological order; each chart scales its bars to its own largest displayed count.

## Dataset and limitations
[Shivam Bansal’s Netflix Movies and TV Shows dataset](https://www.kaggle.com/datasets/shivamb/netflix-shows) is listed as CC0 by Kaggle. The supplied CSV is the [2021-04-20 TidyTuesday mirror](https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-04-20), which credits the original. This exact mirror includes addition dates through early 2021. It is a historical third-party catalog snapshot, not a complete or current offering. Country fields are dataset tags, not geographic availability; counts do not reflect views or audience preference.

## Viva in 20 seconds
“I made an offline dashboard to explore a historical Netflix catalog. I used Python to clean and embed the CSV, then JavaScript to update totals, country and category rankings, and an additions-by-year chart as the user filters. I kept release year separate from the year a title was added to Netflix.”

**Likely question:** Why can the country counts add up to more than the number of titles?  
**Answer:** A title can have multiple country tags. It contributes once to each of its country tags but once to the overall title count.

## Files
- `dashboard.html`: standalone demo
- `dashboard.template.html`, `build.py`: editable source
- `netflix_titles.csv`: historical source dataset
- `test_dashboard.py`: optional browser smoke tests


## Output evidence

See [outputs/](outputs/) for captures and visual results. Run the project yourself and make sure you can explain the output before submitting.

![Output from running the demo](outputs/dashboard.png)
