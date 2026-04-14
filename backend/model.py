import pandas as pd
import numpy as np
import json

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

from keras.models import Sequential
from keras.layers import Dense
from keras.preprocessing.text import Tokenizer
from keras.preprocessing.sequence import pad_sequences

# ---------------- LOAD DATA ----------------
df = pd.read_csv("../dataset/processed.csv")

print("Columns:", df.columns)

# ---------------- TEXT INPUT ----------------
X_text = df['code'].astype(str)
y = df['score']

# ---------------- TOKENIZER ----------------
tokenizer = Tokenizer(num_words=5000)
tokenizer.fit_on_texts(X_text)

X_seq = tokenizer.texts_to_sequences(X_text)
X = pad_sequences(X_seq, maxlen=500)

# ---------------- SPLIT ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------- ANN MODEL ----------------
model = Sequential()
model.add(Dense(128, activation='relu', input_shape=(500,)))
model.add(Dense(64, activation='relu'))
model.add(Dense(1))

model.compile(optimizer='adam', loss='mse')

# ---------------- TRAIN ----------------
model.fit(X_train, y_train, epochs=10, batch_size=32)

# ---------------- EVALUATE ----------------
y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\n📊 MODEL PERFORMANCE:")
print("MSE:", mse)
print("MAE:", mae)
print("R2 Score:", r2)

# ---------------- SAVE METRICS ----------------
with open("metrics.json", "w") as f:
    json.dump({
        "mse": float(mse),
        "mae": float(mae),
        "r2": float(r2)
    }, f)

print("✅ Metrics saved!")

# ---------------- SAVE TOKENIZER ----------------
with open("tokenizer.json", "w") as f:
    f.write(tokenizer.to_json())   # ✅ IMPORTANT FIX

print("✅ Tokenizer saved!")

# ---------------- SAVE MODEL ----------------
model.save("model.h5")

print("✅ ANN Model trained and saved!")