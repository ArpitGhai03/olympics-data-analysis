🚀 Olympics Data Analysis & Streamlit Dashboard

This project analyzes the historical Olympic dataset (athlete events) using exploratory data analysis (EDA) and presents the findings through an interactive Streamlit dashboard.

The goal of the project is to understand how time, sport, country, and athlete characteristics (age, height, weight, BMI) influence participation and medal outcomes.

📊 Dataset
- Source: Kaggle — "Olympic Athletes and Events" (athlete_events.csv)
- Coverage: Historical Summer (and Winter) Games spanning late 19th century to recent Games (data used: up to 2016)
- Key fields: Year, City, Season, Sport, Event, Athlete (Name), Sex, Age, Height, Weight, Team/NOC, Medal

🔍 Exploratory Data Analysis (EDA)
Analyses performed in `main.ipynb` include:
- Distribution analysis of numeric variables (Age, Height, Weight, BMI)
- Participation trends over time (unique athletes & unique events per year)
- Medal counts and top NOCs
- Medal rates by sport (medals per participant)
- Age-group medal analysis and sex comparisons
- BMI comparisons for medaled vs non-medaled athletes
- Height vs Weight relationships for selected sports
- Host city athlete counts and event growth over time

📈 Streamlit Dashboard Features
- Interactive charts (Plotly): medals per year, top countries, top sports, country×sport heatmap, age/BMI distributions
- Presets and filters: Year range, Countries, Sports, Sex, Medal status
- Download filtered subset as CSV

Interactive widgets available
- Year range slider — narrow analysis to specific Olympic eras
- Country selector — choose one or more NOCs/Teams
- Sport selector — focus on specific sports
- Sex filter — M / F
- Medal status — All / Medaled / Not medaled
- Preset quick-selects — All time, Modern era, Last 20 years, Summer only

🛠️ Tech Stack
- Python, Pandas, NumPy
- Matplotlib, Seaborn, Plotly
- Streamlit for interactive dashboard

🚀 Live Dashboard
- Streamlit Community Cloud: deploy by selecting `ArpitGhai03/olympics-data-analysis` repo and `streamlit_app.py` as the app file.

📁 Project Structure
```
olympics-data-analysis/
├── main.ipynb                  # cleaning + EDA + focused visualizations
├── streamlit_app.py            # interactive Streamlit dashboard
├── athlete_events.csv          # raw dataset
├── athlete_events_cleaned.csv  # cleaned dataset used by the app
├── requirements.txt
├── README.md
└── LICENSE
```

📌 Key Insights (summary)
- Athlete participation and number of events increased markedly through the 20th century
- A small group of NOCs (USA, GER, RUS/URS, GBR, etc.) hold the bulk of medals
- Majority of medals are won by athletes aged ~18–30; age distributions vary by sport
- Medal rates differ significantly across sports — some sports yield higher odds of medaling
- BMI distributions are broadly similar between medaled and non-medaled groups but show sport-specific patterns

📝 Notes
- This project is intended for educational and analytical purposes.
- The cleaned CSV is included for convenience; if you prefer not to publish the dataset, host it externally and point `streamlit_app.py` at the URL.

👤 Author
Arpit Ghai — arpitghai04@gmail.com

License: MIT (see `LICENSE`)
