# Overview

As a software engineer, my goal with this project was to push my skills in full-stack data tools and engineering by building an interactive, real-time analytics portal. Instead of just writing a basic script that prints data to a terminal, I wanted to learn how to process massive datasets efficiently on the backend while serving them up through a modern, responsive user interface that non-technical users can easily interact with.

For this analysis, I utilized a comprehensive dataset containing 50,000 student records that tracks different academic metrics, AI usage habits, and mental health factors. The dataset captures variables like weekly generative AI hours, major categories, GPA shifts, and student burnout levels. 

* **Dataset Source:**  https://www.kaggle.com/datasets/laveshjadon/ai-impact-on-students

# Data Analysis Results

Through this analysis, I explored three core questions and discovered the following trends:

* **Question 1: Does Prompt Engineering Skill Improve Academic Performance?**
  * **Answer:** Yes, it does. By grouping students by their skill levels and calculating their average GPA change, the data shows that "Advanced" prompters experience the highest positive grade growth over the semester. On the other hand, "Beginners" see almost flat academic progress, proving that technical AI mastery translates directly to better academic results.

* **Question 2: Does Heavy AI Usage Hurt Skill Retention?**
  * **Answer:** Yes, but only after a certain threshold. By converting the raw weekly usage hours into distinct time buckets, the analysis reveals that skill retention scores stay high and steady for students using AI under 10 hours a week. However, once usage climbs past 20+ hours a week, long-term conceptual retention drops significantly, highlighting a clear reliance trap.

* **Question 3: How Does Institutional Policy Affect Burnout?**
  * **Answer:** Surprisingly, strict rules cause more stress. By running a normalized cross-tabulation across the dataset, the metrics show that universities with a "Strict Ban" have a much higher percentage of students tracking in the "High Burnout" risk zone. Progressive frameworks like "Allowed with Citation" correlate with much healthier, low-to-medium stress levels.

# Development Environment

To build and test this analytics application, I used the following development environment:
* **VS Code (Visual Studio Code):** Used as the primary Integrated Development Environment (IDE) for script writing, debugging, and terminal management.
* **Streamlit Local Server:** Used to host and run the application interface locally on a web browser via port 8501.
* **Python 3.11+:** The core programming language used to develop the entire codebase.

### Libraries and Frameworks:
* **Pandas:** Used for core data manipulation, filtering, sorting, matrix grouping (`.groupby`), and cross-tabulations (`pd.crosstab`).
* **NumPy:** Utilized under the hood to handle vector operations and missing data structures efficiently.
* **Streamlit:** A specialized framework used to convert Python scripts into an interactive dashboard application with reactive widgets and navigation menus.
* **Plotly Express:** Used to generate interactive, fluid vector graphs (bar, line, and grouped charts) that support hover tooltips and dynamic zooming.

# Useful Websites

* [Streamlit Documentation](https://docs.streamlit.io/) - Incredibly helpful for figuring out layout columns and setting up the multi-page sidebar navigation.
* [Pandas API Reference](https://pydata.org) - My go-to resource for mastering the `pd.cut()` function for data conversion and learning how to properly normalize a `crosstab`.
* [Plotly Python Graphing Library](https://plotly.com) - Essential for learning how to style charts into clean, professional dark-mode graphics that match the app theme.

# Future Work

* **Integrate Machine Learning Predictive Models:** I want to add a feature using Scikit-Learn that allows a user to input their weekly study hours and major, and automatically predict their potential burnout risk score.
* **Add a Direct CSV Uploader Widget:** Instead of hardcoding the data file path into the system config, I plan to add an `st.file_uploader` button so users can drop any similar university dataset into the app live.
* **Incorporate Advanced Statistical Tests:** I would like to build in an automated hypothesis testing module (like a T-test or Pearson correlation calculation) to show the exact mathematical significance of the trends displayed on the graphs.
