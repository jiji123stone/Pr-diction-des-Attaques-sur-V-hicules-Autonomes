# %%
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt
import seaborn as sns

# %%
df=pd.read_csv( 'C:/Users/21627/Downloads/AV-GPS-Dataset-2.csv') 
df.head()

# %%
sns.countplot(x="Data Type", data=df)



# %% [markdown]
# Data Type indicates the types of the data: whether it is a normal data or a GPS spoofing attack data. The normal data are denoted by "0" and the attack data are denoted by "1".

# %%
colonnes_a_conserver = [
    "Yaw (deg)",               # Rotation autour de l'axe vertical (en degrés)
    "Velocity (m/s)",          # Vitesse réelle du véhicule (en m/s)
    "Distance To Home (m)",    # Distance restante pour retourner au point de départ (en mètres)
    "Heading (deg)",           # Direction angulaire de la boussole (en degrés)
    "GPS Latitude",            # Latitude actuelle du véhicule
    "GPS Longitude",           # Longitude actuelle du véhicule
    "X-Track Error (m)",       # Erreur de suivi transversal (en mètres)
    "Data Type"                # Type de données : 0 (normal) ou 1 (attaque)
]

df1 = df[colonnes_a_conserver]

df1.head()

# %%
df1.isnull().sum()

# %%
 

# %%
df1.isnull().sum()

# %%
from sklearn.preprocessing import MinMaxScaler
min_max_scaler=MinMaxScaler()
df_scaled=min_max_scaler.fit_transform(df1)
df_scaled = pd.DataFrame(df_scaled, columns=df1.columns)

# %%
df_scaled.head()

# %%
from sklearn.model_selection import train_test_split
X = df_scaled.iloc[:,:-1].values
Y = df_scaled.iloc[:, -1].values


# %%
X_train, X_test, Y_train, Y_test = train_test_split(X, Y,
test_size=0.3, random_state=1)


# %%
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense


# %%
from keras.layers import Dropout

# %%
 

model = Sequential([
    Dense(64, activation='relu', input_shape=(X_train.shape[1],)),
    #Dropout(0.5),  # Ajout de Dropout pour la régularisation
    Dense(32, activation='relu'),
    #Dropout(0.5),  # Ajout de Dropout pour la régularisation
    Dense(1, activation='sigmoid')  # Pour une classification binaire
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
loss, accuracy = model.evaluate(X_test, Y_test)
print(f"Précision sur l'ensemble de test : {accuracy * 100:.2f}%")

# %%
# Évaluation du modèle
loss, accuracy = model.evaluate(X_test, Y_test)
print(f"Précision sur l'ensemble de test : {accuracy * 100:.2f}%")

# %%
import numpy as np

# Fonction pour faire des prédictions sur de nouvelles données
def predict_new_data_GPS(new_data):
    # Normalisez les nouvelles données en utilisant le même scaler utilisé pour X_train
    new_data = min_max_scaler.fit_transform([new_data])  # Ajoutez [] pour traiter un échantillon unique
    # Prédisez avec le modèle
    prediction = model.predict(new_data)
    # Arrondissez la prédiction à 0 ou 1
    predicted_label = (prediction > 0.5).astype("int32")
    print(f"Prédiction pour les nouvelles données : {predicted_label[0][0]}")
    
    
    return predicted_label[0][0]

# Exemple d'utilisation
nouvelle_observation = [0	,3.3	,-75.203238,	763.0	,32.231842 ,	-110.909234	,34.4	,356.0] # Remplacez par les caractéristiques de l'observation
predict_new_data_GPS(nouvelle_observation)


# %%
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# %%
model_Log = LogisticRegression()

# Entraînement du modèle
model_Log.fit(X_train, Y_train)

# Prédictions sur l'ensemble de test
y_pred = model_Log.predict(X_test)

# Évaluer les performances du modèle
accuracy = accuracy_score(Y_test, y_pred)
conf_matrix = confusion_matrix(Y_test, y_pred)
print(accuracy)

# %%
import pickle
with open("Model_Logistic.pkl", "wb") as f:
    pickle.dump(model_Log, f)

with open("MinMaxScaler.pkl", "wb") as f:
    pickle.dump(min_max_scaler, f)
#with open("RnnModel.pkl","wb") as f:
 #   pickle.dump(model, f)
    


