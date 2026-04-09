import pandas as pd
from sklearn.linear_model import LinearRegression

def run_automl(file_path):
    df = pd.read_csv(file_path, encoding='latin1')

    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]

    model = LinearRegression()
    model.fit(X, y)

    score = model.score(X, y)

    return round(score * 100, 2)