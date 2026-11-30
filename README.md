# Telangana Groundwater Level Prediction Using Machine Learning

## 1. Project Overview

Groundwater is an important source of water for agriculture, domestic consumption and industrial activities. Monitoring changes in groundwater levels is essential for understanding groundwater conditions and supporting sustainable water management.

This project analyses historical groundwater monitoring data from Telangana, India, and develops a machine learning model to estimate groundwater depth using historical observations and geographical information.

An interactive web application built using Streamlit allows users to enter groundwater-related information and obtain model-based predictions.

## 2. Project Objectives

- Analyse historical groundwater-level patterns across Telangana.
- Study variations across districts and seasons.
- Perform data cleaning, preprocessing and exploratory data analysis.
- Develop and evaluate machine learning models.
- Compare model performance using evaluation metrics.
- Build an interactive groundwater prediction application.

## 3. Dataset Description

Dataset Name: Telangana Groundwater Monitoring Dataset

Source: Central Ground Water Board (CGWB), Ministry of Jal Shakti, Government of India.

Geographical Coverage: Telangana, India.

Time Period: 1994–2025.

Original Records: 38,291.

Records After Duplicate Removal: 38,187.

Target Variable: WL_m_bgl.

The dataset contains groundwater monitoring observations along with geographical and temporal information.

### Important Dataset Features

- State: State name.
- District: District name.
- Block: Block name.
- Village: Village name.
- Latitude: Geographic latitude.
- Longitude: Geographic longitude.
- Date: Monitoring date.
- WL_m_bgl: Groundwater depth in metres below ground level.
- Season: Monitoring season.
- Date_parsed: Parsed date.
- Year: Observation year.

Note: Higher WL_m_bgl values indicate a deeper groundwater level below the ground surface.

## 4. Data Preprocessing

The following preprocessing steps were performed:

- Examined the dataset structure and data types.
- Checked for missing values and duplicate records.
- Removed 104 exact duplicate records.
- Prepared date and year information for temporal analysis.
- Used groundwater depth (WL_m_bgl) as the prediction target.
- Created historical lag features for machine learning.

The original raw dataset was retained separately.

## 5. Exploratory Data Analysis

Exploratory Data Analysis was performed to understand groundwater patterns.

The analysis includes:

- Annual average groundwater depth trends.
- Distribution of groundwater depth observations.
- District-wise groundwater-level comparisons.
- Seasonal groundwater-level variations.
- Historical groundwater trends for selected monitoring stations.

Visualisations are available in the results/ directory.

## 6. Machine Learning Methodology

The project uses historical groundwater observations to estimate groundwater depth.

Selected Model: Two-lag Linear Regression.

### Input Features

- Year
- Season
- District
- Latitude
- Longitude
- Previous_Year_WL
- Two_Years_Ago_WL

Target Variable: WL_m_bgl.

A chronological training, validation and testing strategy was used to evaluate the model on later observations.

### Model Evaluation Results

Test MAE: 1.6748 m

Test RMSE: 2.1610 m

Test R-squared Score: 0.6128

The model explains approximately 61.28% of the variance in the test data.

MAE represents the average absolute prediction error.

RMSE measures prediction error while giving greater weight to larger errors.

R-squared indicates how much variation in the target variable is explained by the model.

## 7. Interactive Web Application

The project includes a Streamlit application that allows users to:

- Enter a district and season.
- Provide geographical coordinates.
- Enter previous groundwater-level observations.
- Select a prediction year.
- Obtain an estimated groundwater depth.
- Explore historical annual groundwater trends.
- Explore district-wise groundwater depth.
- Explore seasonal groundwater variations.

The application also displays the model's test evaluation metrics.

Important: Predictions are model estimates, not actual groundwater measurements. Predictions beyond 2025 are experimental and have not been validated against actual groundwater measurements.

## 8. Project Structure

The repository is organised as follows:

telangana-groundwater-analysis/

    data/
        telangana_groundwater_master_raw.csv

    docs/
        dataset_documentation.md

    models/
        telangana_groundwater_model.pkl

    notebooks/
        EDS_project2.ipynb

    results/
        annual.png
        depth.png
        district.png
        groundwater.png
        image.png
        predictionerror.png
        residual.png
        season.png
        model_performance.txt
        model_comparison.csv

    src/
        app.py

    .gitignore
    README.md
    requirements.txt

## 9. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Streamlit
- Joblib
- Google Colab
- Visual Studio Code
- Git and GitHub

## 10. Installation and Execution

### Step 1: Clone the Repository

git clone https://github.com/sivaaaniii/telangana-groundwater-analysis.git

### Step 2: Navigate to the Project Directory

cd telangana-groundwater-analysis

### Step 3: Install Dependencies

pip install -r requirements.txt

### Step 4: Run the Streamlit Application

streamlit run src/app.py

The application will open in your browser, usually at:

http://localhost:8501

### Requirements

Python and the libraries listed in requirements.txt are required to run the application.

## 11. Limitations

- Groundwater observations may vary in availability across districts and years.
- Predictions depend on the quality and availability of historical observations.
- The selected monitoring-station analysis does not represent every groundwater location in Telangana.
- Predictions beyond 2025 are experimental and have not been validated against actual measurements.
- Model estimates should not replace official groundwater monitoring or field assessments.

## 12. Future Scope

- Include additional groundwater and rainfall-related variables.
- Explore advanced machine learning and time-series forecasting approaches.
- Improve prediction performance through further feature engineering.
- Expand the analysis using additional monitoring observations.
- Develop more detailed geographical visualisations.

## 13. References

1. Central Ground Water Board (CGWB), Ministry of Jal Shakti, Government of India. Ground Water Level Monitoring.

   https://cgwb.gov.in/en/ground-water-level-monitoring

2. Scikit-learn Documentation.

   https://scikit-learn.org/

3. Streamlit Documentation.

   https://docs.streamlit.io/

4. Pandas Documentation.

   https://pandas.pydata.org/docs/

## 14. Project Demonstration

GitHub Repository:

https://github.com/sivaaaniii/telangana-groundwater-analysis

## 🎥 Project Demonstration Video

Watch the complete demonstration of our Telangana Groundwater Level Prediction project:

[Click here to watch the project demonstration](https://drive.google.com/file/d/14dTgwe_zOcQMpMx7W5n4waUabWImq0yD/view?usp=sharing)

## 15. Conclusion

This project demonstrates the use of data analysis and machine learning techniques to study historical groundwater-level observations in Telangana.

The developed Two-lag Linear Regression model provides groundwater-depth estimates, while the Streamlit application makes the analysis accessible through an interactive interface.

The project provides an analytical approach to exploring historical groundwater patterns and supporting further groundwater-related studies.