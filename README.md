# Data Cleaner Agent

A Python-based Data Cleaning and Data Analysis Project using Pandas and Streamlit.

## Project Overview
Data Cleaner Agent is an interactive application designed to inspect datasets, identify common data-quality issues, clean data, and support exploratory data analysis.

## Key Features
- Upload CSV and Excel files
- Preview datasets
- Detect missing values and duplicate records
- Handle missing values using median and mode
- Remove duplicate records
- Identify potential outliers using the IQR method
- Generate data visualizations
- Filter and search dataset records
- Perform basic data validation
- Generate downloadable data quality reports
- Export cleaned datasets

## Technologies Used
- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Matplotlib
- OpenPyXL

## Project Workflow
1. Upload a dataset.
2. Preview and inspect the data.
3. Detect data-quality issues.
4. Apply cleaning operations.
5. Explore data through visualizations.
6. Download cleaned data and reports.

## Sample Dataset Results
- Rows before cleaning: 101
- Rows after cleaning: 100
- Duplicate records removed: 1
- Missing values: 7 reduced to 0
- Potential outlier flagged: Salary value 500,000

## Project Presentation
[Download / View Professional PPT](Data_Cleaner_Agent_Professional_Presentation.pptx)

## How to Run the Project

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app_final.py
```

## Project Files
- `app_final.py` – Main application
- `presentation_dataset.csv` – Sample dataset
- `requirements.txt` – Required libraries
- `README.md` – Project documentation
- `Data_Cleaner_Agent_Professional_Presentation.pptx` – Project presentation

## Note
Smart Insights in this version are rule-based suggestions. No AI model is integrated.

## Author
**Gayatri Gautam Awate**
