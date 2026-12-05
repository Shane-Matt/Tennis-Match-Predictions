import pandas as pd
from features import features_df
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
#i want to train this model 2020-2022, validate it in 2023, then test it in 2024 [X = features, y = player1 win]

#year from each tourney date
features_df["year"] = features_df["tourney_date"].astype(str).str[:4].astype(int)

#training dataset
train_df = features_df[features_df["year"] <= 2022]

#training validation
validation_df = features_df[features_df["year"] == 2023]

#training testing
test_df = features_df[features_df["year"] == 2024]

#How many matches: train = 7112, validation = 2986, test = 3076 [all = 13174]

feature_columns = [
    "elo_diff",
    "rank_diff",
    "surface_win_percentage_diff",
    "recent_form_diff",
    "head_to_head_diff",
    "experience_diff"
]

X_train = train_df[feature_columns]
y_train = train_df["player1_won"]

X_validation = validation_df[feature_columns]
y_validation = validation_df["player1_won"]

X_test = test_df[feature_columns]
y_test = test_df["player1_won"]

#missing rank_diff in matches so need to add features for 0 missing values, 2020-2022[96], 2023[46], 2024[46]
#for this, i will calculate a median value in my training model only so 2023,2024, doesnt influence it

imputer = SimpleImputer(strategy = "median")
imputer.fit(X_train) # info from dataset
X_train_imputed = imputer.transform(X_train)

#filling in data for future null
X_validation_imputed = imputer.transform(X_validation)
X_test_imputed = imputer.transform(X_test)


#standardising high numbers

scaler = StandardScaler()
scaler.fit(X_train_imputed)
X_train_scaled = scaler.transform(X_train_imputed)

X_validation_scaled = scaler.transform(X_validation_imputed)
X_test_scaled = scaler.transform(X_test_imputed)


#TRAINING
model = LogisticRegression(max_iter = 1000)
model.fit(X_train_scaled, y_train)

y_validation_prediction = model.predict(X_validation_scaled)
validation_accuracy = accuracy_score(y_validation, y_validation_prediction)

#print(validation_accuracy *100)
#63.764233087742795

#print(y_validation.value_counts())
#1    1493
#0    1493

#validation balanced

#Testing model
y_test_prediction = model.predict(X_test_scaled)

test_accuracy = accuracy_score(y_test, y_test_prediction)

print("2024 Test Accuracy:", test_accuracy * 100, "%")

#64.36931079323797

# saving finished training model

import joblib
from pathlib import Path

Path("models").mkdir(exist_ok=True)

joblib.dump(
    {
        "model": model,
        "imputer": imputer,
        "scaler": scaler,
        "feature_columns": feature_columns
    },
    "models/tennis_model.joblib"
)

