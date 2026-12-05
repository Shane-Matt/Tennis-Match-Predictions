# Tennis-Match-Predictions

A python project that uses statistical modelling and machine learning to analyse historical ATP tennis results and predict match outcomes

The project combines Elo ratings, ATP rankings, surface-specific performance, recent form, head to head records and player experience to predict the probability of either player winning

## Project Features
- Historical statistics: View player win percentage overall and on hard, clay and grass courts
- Date filtering: Analyse results for a selected year, year and month, or the complete 2020-2024 dataset
- Head-to-head analysis: Compare two players' previous results, including surface-specific records
- Elo ratings: Calculate player ratings using a starting rating of 1500 and a K-factor of 16
- Machine-learning predictions: Estimate match-winning probabilities using a trained logistic regression model
- Model comparison: Compare machine-learning predictions with probabilities calculated using Elo alone

## Dataset
This project uses 13,174 ATP matches from 2020-2024
The data includes match results, tourney information, surface and player rankings
Historical ATP tennis match data originally compiled by Jeff Sackmann (github.com/JeffSackmann) and data source: Aneeshers - Tennis Sackmann Archive

## Machine Learning - Model 1
First model uses logistic regression, implemented with scikit-learn
Six features are calculated for each match:
1. Elo difference - diff between players' pre-match Elo ratings
2. Ranking difference - diff in ATP rankings
3. Surface win percentage difference - diff in historical win rates on relevent surface
4. Recent form difference - diff in win % across last 5 recorded matches
5. Head-to-head difference - diff in previous head-to-head wins
6. Experience difference - diff in total previously recorded matches

Missing numerical values handled using median imputation, and features standardised before training

#### Training the model: 2020-2022
#### Validating the model: 2023
#### Testing the model: 2024

## Model 1 Results
2023 validation accuracy: 63.76%

2024 test accuracy: 64.37%

2024 Elo-only baseline: 63.65%

6 feature logic regression achieved improvement of approx 0.72 % pointsover the Elo-only baseline on 2024 dataset

These are provisional results.I have sorted historical matches by tournament date initially and then by their round, but i have discovered that the tournament start dates dont guarantee chronological match ordering

I investigated round robin matches as they dont always happen in a order, i found out that in 2020-2024, there was 1,261 RR matches.

I then examined match_num column and compared them to actual matches, and found Djokovic's matches were out of place,      

     20200106        286    RR        Novak Djokovic         Gael Monfils

     20200106        285    RR          Benoit Paire        Dusan Lajovic

     20200106        284    RR        Novak Djokovic       Kevin Anderson

     20200106        283    RR         Dusan Lajovic         Lloyd Harris

this showed me that my sorting method is flawed and could result in wrong historical Elo calcs. 

I have identified this as a potential source of data leakage as introduced chronological inconsistencies. The interactive predictor also averages predictions from both player orders; this adjusted method has not been separately evaluated on test dataset

## How to Run
1. Install dependencies
Run the following command

python -m pip install -r requirements.txt

2. Run prediction program
python predict.py

Program asks users to enter two player names, select the court surface and choose a historical statistics period

It then displays historical results, head-to-head statistics, Elo-only winning probabilities and machine-learning probabilities

## Limitations and Future Development
Current project uses historical data only from 2020-2024 and doesnt retrieve live ATP match results

Interactive predictions uses statistics accumulated through the end of 2024, independently of the historical statistics period selected by the user

Planned to improve on more accurate chronological ordering, expand historical data, additional machine-learning models and further testing of prediction accuracy and probability calibration

## Data Attribution and Licence
Historical ATP tennis match data originally compiled by Jeff Sackmann [Jeff Sackmann](https://github.com/JeffSackmann)
[Tennis Sackmann Archive](https://github.com/Aneeshers/tennis-sackmann-archive), obtained from Tennis Sackmann Archive
The dataset is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)

This project uses the data for non-commercial educational research. Redistribution and adaptations of the licensed data must comply with the original licence, including attribution, non-commercial restrictions, ShareAlike obligations and notices of modifications where applicable

This project is not affiliated with or endorsed by Jeff Sackmann or Tennis Abstract
