# ANALYSIS AND PREDICTION OF GROUNDWATER LEVELS IN TELANGANA USING HISTORICAL MONITORING DATA

## PROJECT REPORT

**Submitted by:**

1. Sannareddy Sivani – SE24UMCS051
2. Vemula Purvitha – SE24UMCS053
3. Sahithi Garishe – SE24UMCS054
4. Nishitha Acham – SE24UMCS072
5. Spoorthy Bommera – SE24UMCS095

**Department of Computer Science and Engineering**  
Mahindra University  
Academic Year: 2026–2027

---

# ABSTRACT

Groundwater is an important natural resource that supports agricultural, domestic and industrial activities. Understanding changes in groundwater levels is essential for monitoring water availability and supporting sustainable water-resource management.

This project focuses on analysing historical groundwater-level observations from Telangana and developing machine-learning models to estimate groundwater levels using historical monitoring data. The dataset initially contained 38,291 records covering the period from 1994 to 2025. After identifying and removing 104 exact duplicate records, 38,187 records were retained for analysis.

The project involves data preprocessing, exploratory data analysis, geographical and seasonal comparisons, station-wise trend analysis, statistical testing and machine-learning model development. Historical groundwater readings are used to generate lag-based features for prediction. Linear Regression models using one and two historical readings are evaluated against a persistence baseline.

The two-lag Linear Regression model achieved a test Mean Absolute Error (MAE) of 1.6748 metres, Root Mean Squared Error (RMSE) of 2.1610 metres and R² score of 0.6128 on the 2025 test data. Although the persistence baseline achieved a lower MAE, the two-lag model performed better in terms of RMSE and R².

A Streamlit-based application was also developed to provide an interactive interface for groundwater-level estimation and visualisation. The project demonstrates how historical environmental data and machine-learning techniques can support the analysis of groundwater patterns in Telangana.

**Keywords:** Groundwater, Telangana, Data Science, Machine Learning, Linear Regression, Exploratory Data Analysis, Groundwater Prediction.

---

# 1. INTRODUCTION

Groundwater is one of the major sources of water for agricultural, domestic and industrial purposes. In Telangana, groundwater plays an important role in meeting water requirements, particularly in areas where dependence on rainfall and surface-water resources is significant.

Groundwater levels vary over time due to several factors, including rainfall, seasonal conditions, agricultural activities, water extraction and geographical characteristics. Analysing historical groundwater observations can help identify patterns and understand variations across different monitoring locations.

With the availability of historical monitoring datasets, data science and machine-learning techniques can be used to examine groundwater-level behaviour and estimate groundwater levels using previous observations.

This project analyses historical groundwater monitoring data from Telangana. It combines exploratory data analysis, statistical techniques and machine-learning models to study groundwater patterns and develop a prediction system.

## 1.1 Problem Statement

The project aims to analyse historical groundwater-level observations across Telangana, identify temporal, seasonal and geographical patterns, examine changes at selected monitoring stations and develop machine-learning models to estimate groundwater levels using historical readings.

## 1.2 Objectives

The main objectives are:

1. To collect and organise historical groundwater-level observations for Telangana.
2. To perform data cleaning and preprocessing.
3. To conduct exploratory data analysis to understand groundwater-level distributions and patterns.
4. To examine groundwater-level variations across districts and seasons.
5. To analyse changes at selected long-term monitoring stations.
6. To perform statistical tests on paired groundwater observations.
7. To develop and evaluate machine-learning models using historical groundwater readings.
8. To compare model performance with a persistence baseline.
9. To develop an interactive Streamlit application for groundwater-level estimation and visualisation.

## 1.3 Project Contribution

The project implements an end-to-end data science workflow for groundwater-level analysis. It combines historical dataset preparation, exploratory analysis, station-wise trend analysis, statistical testing, lag-based machine-learning prediction and application development.

An important aspect of the project is the comparison of machine-learning models against a simple persistence baseline. This helps evaluate whether the developed prediction approach provides meaningful improvements over a straightforward historical estimate.

---

# 2. DATA SOURCE AND RELATED WORK

## 2.1 Data Source

The project uses historical groundwater-level monitoring observations related to Telangana.

**Primary Data Source:** Central Ground Water Board (CGWB), Ministry of Jal Shakti, Government of India.

**Official Website:**  
https://cgwb.gov.in/en/ground-water-level-monitoring

The monitoring observations were consolidated into a master dataset for analysis. The dataset includes geographical information, observation dates, monitoring seasons and groundwater-depth measurements.

## 2.2 Related Work

Machine-learning techniques have increasingly been used in groundwater-level forecasting and environmental data analysis.

Previous research in this area has explored techniques such as Linear Regression, Artificial Neural Networks, Support Vector Regression, Random Forest and other ensemble approaches.

These studies demonstrate that historical observations and environmental variables can provide useful information for groundwater-level estimation. However, model performance depends on the geographical region, data availability, selected input variables and evaluation strategy.

The present project explores a historical-reading-based prediction approach using lag features and compares the resulting models with a persistence baseline.

**Note:** Verified research-paper references should be added to this section before final submission.

## 2.3 Relevance to the Present Project

This project focuses specifically on groundwater monitoring observations from Telangana. It combines geographical and seasonal analysis with machine-learning-based estimation.

Rather than assuming that a complex model is necessarily better, the project evaluates different lag configurations and compares their performance against a simple baseline.

---

# 3. DATASET AND PREPROCESSING

## 3.1 Dataset Overview

The dataset contains historical groundwater monitoring observations across different locations in Telangana.

| Description | Value |
|---|---:|
| Geographical coverage | Telangana |
| Time period | 1994–2025 |
| Original records | 38,291 |
| Exact duplicate records removed | 104 |
| Records after duplicate removal | 38,187 |
| Monitoring seasons | 4 |

The dataset contains observations associated with different districts, administrative blocks and villages.

## 3.2 Important Dataset Variables

| Variable | Description |
|---|---|
| State | State name |
| District | District name |
| Block | Administrative block |
| Village | Village name |
| Latitude | Geographic latitude |
| Longitude | Geographic longitude |
| Date | Observation date |
| Date_parsed | Parsed observation date |
| WL_m_bgl | Groundwater depth in metres below ground level |
| Season | Monitoring season |
| Year | Observation year |

## 3.3 Target Variable

The target variable used in this project is:

**WL_m_bgl – Groundwater Level in Metres Below Ground Level**

It represents the vertical depth of groundwater below the ground surface.

- Higher values indicate a deeper groundwater level.
- Lower values indicate a groundwater level closer to the ground surface.

## 3.4 Data Preprocessing

The following preprocessing activities were performed:

1. Loaded the historical groundwater dataset using Pandas.
2. Examined the dataset structure, column names and data types.
3. Checked missing values in important variables.
4. Identified and removed 104 exact duplicate records.
5. Processed observation dates and extracted relevant time information.
6. Examined unusual groundwater-level readings.
7. Retained unusual observations for verification rather than automatically deleting them.
8. Prepared the data for exploratory analysis and machine-learning modelling.

The original dataset was retained separately to preserve the source observations.

## 3.5 Monitoring Seasons

The dataset includes four monitoring seasons:

- January
- Pre-monsoon
- August
- Post-monsoon

These seasonal observations are useful for studying groundwater-level variation throughout different periods of the year.

## 3.6 Data Quality Considerations

The number of monitoring observations varies across years, seasons and locations. Therefore, the dataset should not automatically be interpreted as a balanced representation of all groundwater locations in Telangana.

The analysis considers these variations when interpreting the results.

---

# 4. METHODOLOGY

The project follows an end-to-end workflow consisting of data preprocessing, exploratory data analysis, statistical analysis, feature engineering, model development, evaluation and application development.

## 4.1 Exploratory Data Analysis

Exploratory Data Analysis (EDA) was performed to understand the characteristics and distribution of groundwater-level observations.

The analysis included:

- Examining groundwater-level distributions.
- Identifying unusually high and low readings.
- Studying annual groundwater-level patterns.
- Comparing groundwater levels across districts.
- Examining seasonal groundwater-level variations.
- Analysing observations across monitoring locations.
- Creating graphical visualisations to identify patterns.

The visualisations help understand variations in groundwater depth across time, geographical locations and seasons.

**Figure 1:** Groundwater-level distribution.  
![Groundwater Level Distribution](../results/depth.png)

**Figure 2:** Average groundwater depth by year.  
![Annual Groundwater Trend](../results/annual.png)

**Figure 3:** District-wise groundwater-level comparison.  
![District Comparison](../results/district.png)

**Figure 4:** Seasonal groundwater-level comparison.  
![Seasonal Comparison](../results/season.png)

## 4.2 Station-Wise Trend Analysis

Station-wise analysis was performed to examine recent groundwater-level changes at selected monitoring stations.

A set of 33 monitoring stations was selected for the recent 2022–2025 trend analysis based on the availability of suitable observations.

The analysis compared groundwater-depth measurements across the selected stations to identify increases and decreases over the study period.

The results showed:

- 17 stations recorded an increase in groundwater depth.
- 16 stations recorded a decrease in groundwater depth.
- The mean change in groundwater depth was approximately 0.136 metres.

These results describe the selected station sample and should not be interpreted as a conclusion about every monitoring location in Telangana.

## 4.3 Statistical Analysis

Statistical tests were performed to examine whether the observed groundwater-level changes across the selected monitoring stations were statistically significant.

The following tests were used:

### A. Paired t-test

The paired t-test was used to examine whether the mean difference between paired groundwater-level observations was statistically significant.

### B. Wilcoxon Signed-Rank Test

The Wilcoxon signed-rank test was used as a non-parametric alternative to examine paired differences without assuming normally distributed differences.

### Statistical Test Results

| Statistical Test | p-value |
|---|---:|
| Paired t-test | 0.5168 |
| Wilcoxon signed-rank test | 0.6592 |

Both p-values were greater than the significance threshold of 0.05.

Therefore, the analysis did not provide sufficient statistical evidence of an overall change in groundwater depth within the selected station sample.

---

# 5. MACHINE-LEARNING MODEL DEVELOPMENT

## 5.1 Prediction Objective

The machine-learning component aims to estimate groundwater depth using historical groundwater-level observations and related geographical and seasonal information.

The target variable is `WL_m_bgl`.

## 5.2 Feature Engineering

Historical groundwater readings were used to create lag-based features.

The two-lag model used the following features:

- Year
- Season
- District
- Latitude
- Longitude
- Previous_Year_WL
- Two_Years_Ago_WL

These features provide historical, geographical and seasonal information to the prediction model.

## 5.3 Models Evaluated

The project explored different approaches.

### A. Persistence Baseline

The persistence baseline estimates the next groundwater reading using the previous available groundwater reading.

It provides a simple reference point for evaluating the machine-learning models.

### B. Linear Regression – One Lag

This model uses one previous groundwater reading as an input feature to estimate groundwater depth.

### C. Linear Regression – Two Lags

This model uses two previous groundwater readings to estimate groundwater depth.

The objective is to examine whether including additional historical information improves prediction performance.

Decision Tree and Random Forest models were also explored during experimentation.

## 5.4 Dataset Splitting Strategy

A chronological data-splitting approach was used to preserve the time order of observations.

| Dataset | Period |
|---|---|
| Training | 1995–2022 |
| Validation | 2023–2024 |
| Testing | 2025 |

The training dataset contained 29,909 records, while the validation dataset contained 1,950 records.

The final 2025 test evaluation used 618 records. Some records did not have the required historical lag information and were excluded from the two-lag evaluation.

Using a chronological split helps evaluate the model on observations from a later period rather than randomly mixing observations from different years.

## 5.5 Model Evaluation Metrics

The models were evaluated using the following metrics.

### Mean Absolute Error (MAE)

MAE measures the average absolute difference between actual and predicted groundwater-depth values. Lower values indicate smaller average prediction errors.

### Root Mean Squared Error (RMSE)

RMSE measures the square root of the average squared prediction error. It gives greater weight to larger errors.

### R² Score

The R² score indicates how much of the variation in the target variable is explained by the model. Higher values generally indicate better explanatory performance.

---

# 6. EXPERIMENTS AND RESULTS

## 6.1 Validation Results

The two-lag Linear Regression model achieved the following validation results:

| Metric | Validation Result |
|---|---:|
| MAE | 1.5207 m |
| RMSE | 2.1852 m |
| R² | 0.5816 |

These results indicate that the model captured a portion of the variation in groundwater depth during the validation period.

## 6.2 Test Results

The final test evaluation was performed using 2025 observations.

| Metric | Two-Lag Linear Regression |
|---|---:|
| MAE | 1.6748 m |
| RMSE | 2.1610 m |
| R² | 0.6128 |

The model achieved an R² score of 0.6128, indicating that it explained approximately 61.28% of the variation in the evaluated test observations.

## 6.3 Comparison with Persistence Baseline

The two-lag Linear Regression model was compared with a persistence baseline.

| Model | Test MAE | Test RMSE | Test R² |
|---|---:|---:|---:|
| Persistence Baseline | 1.5335 | 2.3113 | 0.5571 |
| Linear Regression – Two Lags | 1.6748 | 2.1610 | 0.6128 |

The comparison shows that:

- The persistence baseline achieved a lower MAE.
- The two-lag Linear Regression model achieved a lower RMSE.
- The two-lag Linear Regression model achieved a higher R² score.

Therefore, the two-lag model did not outperform the persistence baseline across every evaluation metric. However, it showed improvements in RMSE and R².

This comparison highlights the importance of evaluating machine-learning models using multiple performance metrics rather than relying on a single measure.

## 6.4 Result Interpretation

The model results demonstrate that previous groundwater readings contain useful information for estimating subsequent groundwater depth.

Using two historical readings provided additional predictive information compared with a simpler approach.

However, the persistence baseline remained competitive and achieved a lower average absolute error.

The results also indicate that historical groundwater readings alone may not capture every factor affecting groundwater behaviour.

## 6.5 Key Observations

The major observations from the project are:

1. The consolidated dataset contained 38,291 original records.
2. After removing 104 exact duplicates, 38,187 records remained.
3. Groundwater depth varied across monitoring observations, districts and seasons.
4. The selected 33 monitoring stations showed both increasing and decreasing groundwater depths.
5. Statistical tests did not identify a statistically significant overall change in the selected station sample.
6. The two-lag Linear Regression model achieved a test R² score of 0.6128.
7. The persistence baseline achieved a lower test MAE than the two-lag model.
8. Historical readings provide useful information for groundwater-level estimation, but additional environmental variables may improve future predictions.

---

# 7. STREAMLIT APPLICATION

## 7.1 Application Overview

A Streamlit-based application was developed to provide an interactive interface for groundwater-level estimation and visualisation.

The application allows users to explore historical groundwater information and obtain groundwater-depth estimates through a prediction interface.

The application integrates the trained machine-learning model saved in the project repository.

## 7.2 Application Features

The main features include:

1. Groundwater-level prediction using the saved machine-learning model.
2. Input of geographical and seasonal information.
3. Input of historical groundwater readings.
4. Display of predicted groundwater depth.
5. Display of model performance metrics.
6. Visualisation of annual groundwater trends.
7. District-wise groundwater comparison.
8. Seasonal groundwater-level comparison.

## 7.3 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine-learning model development |
| Matplotlib | Data visualisation |
| Streamlit | Interactive web application |
| Joblib | Saving and loading the trained model |
| Google Colab / Jupyter Notebook | Data analysis and experimentation |

## 7.4 Application Screenshots

**Figure 5:** Application home page.  
![Application Home Page](../results/app_home.png)

**Figure 6:** Historical groundwater trend visualisation.  
![Historical Groundwater Trend](../results/annual.png)

**Figure 7:** District-wise and seasonal analysis.  
![District-wise Groundwater Analysis](../results/district.png)

![Seasonal Groundwater Analysis](../results/season.png)

**Figure 8:** Groundwater-level prediction interface and output.  
![Prediction Output](../results/prediction_output.png)

## 7.5 Running the Application

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application from the project root directory:

```bash
python -m streamlit run src/app.py
```

The application will open in a web browser.

---

# 8. LIMITATIONS AND FUTURE SCOPE

## 8.1 Limitations

The project has the following limitations:

1. The analysis depends on the availability and completeness of historical monitoring observations.
2. The number of observations varies across monitoring locations and years.
3. Recent station-wise trend analysis uses a selected subset of 33 monitoring stations.
4. The prediction models primarily rely on historical groundwater readings, geographical information and seasonal information.
5. Factors such as rainfall, temperature, soil characteristics and groundwater extraction were not incorporated into the final lag-based model comparison.
6. Model performance on the 2025 test period does not guarantee accuracy for future years.
7. Predictions beyond the evaluated historical period should be treated as experimental estimates rather than validated forecasts.

## 8.2 Future Scope

The project can be improved through the following extensions:

1. Incorporating rainfall, temperature, soil and water-usage information.
2. Exploring additional time-series forecasting and machine-learning techniques.
3. Increasing the number of monitoring stations used for trend analysis.
4. Evaluating model performance across multiple chronological test periods.
5. Performing additional feature engineering and hyperparameter tuning.
6. Improving the application with more interactive geographical visualisations.
7. Developing a more comprehensive location-based groundwater monitoring and prediction system.

---

# 9. CONCLUSION

This project analysed historical groundwater-level monitoring observations from Telangana and explored the application of data science and machine-learning techniques for groundwater-level estimation.

The work involved dataset consolidation, data preprocessing, exploratory data analysis, seasonal and district-wise comparisons, station-wise trend analysis, statistical testing, machine-learning model development and application development.

The analysis of 33 selected monitoring stations showed both increasing and decreasing groundwater-depth observations. The paired t-test and Wilcoxon signed-rank test did not provide sufficient statistical evidence of a significant overall change within the selected sample.

The two-lag Linear Regression model achieved an MAE of 1.6748 metres, RMSE of 2.1610 metres and R² score of 0.6128 on the 2025 test data. Although the persistence baseline achieved a lower MAE, the two-lag model performed better in terms of RMSE and R².

An interactive Streamlit application was also developed to make groundwater-level analysis and prediction accessible through a simple interface.

Overall, the project demonstrates how historical environmental monitoring data can be analysed using data science and machine-learning techniques. Further improvements through additional environmental variables, broader monitoring coverage and more extensive validation could help develop more reliable groundwater-level estimation systems.

---

# 10. PROJECT REPOSITORY AND DEMONSTRATION

**GitHub Repository:**  
https://github.com/sivaaaniii/telangana-groundwater-analysis

**Project Demonstration Video:**  
[Watch the Project Demonstration Video](https://drive.google.com/file/d/14dTgwe_zOcQMpMx7W5n4waUabWImq0yD/view?usp=sharing)

The GitHub repository contains the project source code, Jupyter notebook, dataset documentation, saved machine-learning model, application code, dependencies and results.

The demonstration video explains the problem statement, dataset, methodology, implementation, model evaluation, findings and working application.

---

# 11. TEAM CONTRIBUTIONS

The project was completed collaboratively by the team.

| Team Member | Contribution |
|---|---|
| Spoorthy Bommera | Data collection, understanding the dataset, and initial data exploration. |
| Sivani Sannareddy | Data cleaning, preprocessing, handling missing values, and exploratory data analysis. |
| Sahithi Garishe | Model development, implementation of machine learning algorithms, and model training. |
| Vemula Purvitha | Model evaluation, performance comparison, result interpretation, and visualization. |
| Nishitha Acham | Streamlit application development, system integration, testing, and report preparation/documentation. |

Each team member's contribution should reflect the work actually performed during the project.

---

# ACKNOWLEDGEMENT

We would like to express our sincere gratitude to our project guide and the faculty members of the Department of Computer Science and Engineering, Mahindra University, for their guidance, support and encouragement throughout this project.

We also acknowledge the Central Ground Water Board (CGWB), Ministry of Jal Shakti, Government of India, for providing the groundwater monitoring information used in this study.

Finally, we thank the developers and contributors of the open-source Python libraries and tools used in the implementation of this project.