# Zephyrlink Fibre | Revenue and retention
Nakul Jitendra Patil · Workora Data Analytics Task 5

Leadership can explore 68,059 simulated broadband invoices from December 2025 to November 2026. Select the start and end months, region and plan category. Hover over a revenue point for the exact value. Reset filters restores the full period.

## Open offline
Extract the ZIP first. Open Zephyrlink_Dashboard.html in a modern browser. No Python installation or internet connection is needed. This copy contains the practice data.

## Streamlit
Use Python 3.12. In this directory run

    python -m pip install -r requirements.txt
    python validate.py
    python -m streamlit run app.py

The app loads the four CSVs from data/ through model.py and renders template.html. Keep these files together. Run python model.py to regenerate the offline file. Only use the supplied trusted simulated dataset. For Streamlit Community Cloud, use app.py as the entry point with requirements.txt beside it.

## Interpretation
Revenue is the sum of billed charges. Average ticket size divides that sum by invoice count. Active users are distinct accounts billed in the final selected month, including departures. Churn divides distinct customers leaving in the period by distinct customers billed over the same period. Comparing differently sized periods can mislead. Bars start at zero and scale to the largest visible value in each panel.

Ultra lost 113 of 605 billed accounts (18.68%). Standard lost 501 of 3,951 (12.68%). A pilot for Ultra should measure both churn and retained margin, while Standard deserves attention for its larger number of departures. The dataset cannot identify why a customer left.

## Workora submission
Choose one option. Share the deployed, interactive Streamlit URL or share Workora_Task_5_Walkthrough.mp4 through Google Drive with anyone-with-link viewer access. Confirm the link works while signed out. A source repository alone does not meet this brief. The 2 minute 40 second walkthrough uses synthetic speech and captions.
