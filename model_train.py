import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

data = {
    "hours": [1,2,3,4,5,6,7,8],
    "result": [0,0,0,0,1,1,1,1]
}

df = pd.DataFrame(data)

X = df[["hours"]]
y = df["result"]

model = LogisticRegression()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))

print("Model trained & saved")