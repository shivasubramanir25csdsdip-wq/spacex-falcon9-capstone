# SpaceX Falcon 9 First-Stage Landing Analysis

## Dataset provenance
This package uses the prepared 56-record `spacex_launch_dash.csv` extract published in the public repository:
https://github.com/Abhigyan-RA/SpaceX-capstone
The extract contains Flight Number, Launch Site, landing class (0/1), Payload Mass, Booster Version and Booster Version Category. It is a compact prepared course dataset, not a full current SpaceX API dump. Cite the original IBM/Coursera capstone and the public repository when reusing it.

## Run
1. Install: `pip install -r requirements.txt`
2. Run analysis: `python src/run_analysis.py`
3. Run dashboard: `python src/spacex_dash_app.py`
4. Open `outputs/folium_launch_sites.html` for the interactive Folium map (if Folium is installed).
5. Open `notebooks/SpaceX_Capstone_Analysis.ipynb` in Jupyter.

## Project contents
- `data/`: source CSV and SQLite database
- `notebooks/`: reproducible analysis notebook
- `src/sql/`: SQL query files
- `src/run_analysis.py`: data checks and classification workflow
- `src/spacex_dash_app.py`: Plotly Dash dashboard
- `outputs/`: generated charts, SQL result tables and model metrics

## Experimental design
- Target: `class` (1 = successful landing, 0 = unsuccessful landing), as encoded in the prepared dataset.
- Predictors: Flight Number, Launch Site, Payload Mass (kg), Booster Version Category.
- Split: stratified 75% train / 25% test, random_state=42.
- Models: Logistic Regression, SVM, Decision Tree and KNN.
- Metrics: accuracy, precision, recall and F1.

## Limitations
The dataset has only 56 rows. A single holdout score has high variance and must not be treated as production-grade performance. The extract has no launch dates, so time trends cannot be calculated. Some rows have zero payload values; these are retained as represented in the source extract. A stronger study should retrieve and validate the complete course API dataset, add dates and orbit fields, use repeated stratified cross-validation, and test on later launches.

## Academic integrity
This is an independently reproduced analysis package built from a publicly available prepared course dataset. It is not a claim that the learner personally completed the original Coursera labs. Review, understand, and adapt the files before submitting; follow your instructor's rules for external assistance and attribution.


## Learner GitHub URL
After uploading this folder to a repository you own, paste your personal repository URL here in the presentation/submission. Do not use the source repository URL as your own.
