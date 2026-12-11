# 📊 Welcome Survey EDA

Interactive exploratory data analysis (EDA) of a welcome survey filled in by participants of a data science course.

**Live app:** https://welcome-survey-eda.streamlit.app

## What it shows

The analysis is split into four sections, selectable in the sidebar:

| Section | Questions explored |
|---|---|
| **Basic data** | Age groups, gender and other demographics |
| **Education & Work experience** | Education level, industry, years of experience |
| **Learning preferences & Motivation** | How participants like to learn and why they joined |
| **Hobbies & Personal preferences** | Interests and personal traits |

Each section includes interactive charts and a **Key Insights** box summarising the main findings. A random sample of the raw data is shown at the bottom.

## Example insight

> Regardless of gender, the largest group of participants was aged **35–44**, followed by **45–54**.

## Tech stack

- Python 3.11
- Streamlit (app and layout)
- pandas (data cleaning and aggregation)
- Plotly (interactive charts)

## Run locally

```bash
git clone https://github.com/gosia-git13/welcome-survey-eda.git
cd welcome-survey-eda
pip install -r requirements.txt
streamlit run app.py
```

---

Built as part of the *Data Scientist with AI* course.
