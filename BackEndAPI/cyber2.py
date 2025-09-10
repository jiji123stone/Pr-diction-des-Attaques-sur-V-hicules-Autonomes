# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# %%
df=pd.read_csv('C:/Users/21627/Downloads/archive (8)/Car_Hacking.csv')
df.head()




# %%
df.isnull().sum()

# %%
 
df = df.drop(columns=['CAN ID'])

# %%
sns.countplot(x="Label", data=df)
 

# %%


# %%
label_mapping = {'R': 0, 'gear': 1, 'Fuzzy': 2, 'DoS': 3, 'RPM': 4}
df['Label']=df['Label'].map(label_mapping)


# %%
plt.figure(figsize=(12, 8))  # Taille du graphique
sns.boxplot(data=df)  # Boxplot pour toutes les colonnes

# Ajout de titres et étiquettes
plt.title("Visualisation des Outliers avec Boxplots")
plt.xlabel("Colonnes")
plt.ylabel("Valeurs")

# Affichage du graphique
plt.show()

# %%
sns.histplot(x="Label", data=df,
bins=5, kde=True, stat='density')

# %%
from sklearn.preprocessing import RobustScaler
numerical_columns = [ 'DATA[0]', 'DATA[1]', 'DATA[2]', 'DATA[3]', 'DATA[4]', 'DATA[5]', 'DATA[6]', 'DATA[7]']

# Initialiser le RobustScaler
scaler = RobustScaler()

# Appliquer le scaler sur les colonnes numériques
df_scaled = df.copy()
df_scaled[numerical_columns] = scaler.fit_transform(df[numerical_columns])


# %%
# Afficher le DataFrame après scaling
print("Dataset après application de RobustScaler:")
df_scaled.head()

# %%
from sklearn.model_selection import train_test_split
X = df_scaled.drop(columns=['Label'])  # Toutes les colonnes sauf 'label'
y = df_scaled['Label']                 # Colonne cible

# Division des données en ensembles d'entraînement et de test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


# %%
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Liste des modèles à tester
models = [
    ("Random Forest", RandomForestClassifier(random_state=42)),
    #("AdaBoost", AdaBoostClassifier(random_state=42)),
    #("Gradient Boosting", GradientBoostingClassifier(random_state=42)),
    #("Logistic Regression", LogisticRegression(random_state=42)),
    #("SVM", SVC(random_state=42)),
    #("KNN", KNeighborsClassifier()),
    #("Decision Tree", DecisionTreeClassifier(random_state=42)),
    #("Naive Bayes", GaussianNB()),
    #("XGBoost", XGBClassifier(random_state=42))
]

# Boucle pour entraîner et évaluer chaque modèle
for model_name, model in models:
    # Entraînement du modèle
    model.fit(X_train, y_train)
    
    # Prédiction sur les données de test
    y_pred = model.predict(X_test)
    
    # Évaluation du modèle
    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)
    
    # Affichage des résultats
    print(f"\nRésultats pour {model_name}:")
    print(f"Précision: {accuracy}")
    print(f"Rapport de classification:\n{report}")
    print(f"Matrice de confusion:\n{conf_matrix}")


# %%
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Liste des modèles à tester
models = [
    #("Random Forest", RandomForestClassifier(random_state=42)),
    ("AdaBoost", AdaBoostClassifier(random_state=42)),
    #("Gradient Boosting", GradientBoostingClassifier(random_state=42)),
    #("Logistic Regression", LogisticRegression(random_state=42)),
    #("SVM", SVC(random_state=42)),
    #("KNN", KNeighborsClassifier()),
    #("Decision Tree", DecisionTreeClassifier(random_state=42)),
    #("Naive Bayes", GaussianNB()),
    #("XGBoost", XGBClassifier(random_state=42))
]

# Boucle pour entraîner et évaluer chaque modèle
for model_name, model in models:
    # Entraînement du modèle
    model.fit(X_train, y_train)
    
    # Prédiction sur les données de test
    y_pred = model.predict(X_test)
    
    # Évaluation du modèle
    accuracy_AdaBoost = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)
    
    # Affichage des résultats
    print(f"\nRésultats pour {model_name}:")
    print(f"Précision: {accuracy_AdaBoost}: ")
    print(f"Rapport de classification:\n{report}")
    print(f"Matrice de confusion:\n{conf_matrix}")


# %%
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Liste des modèles à tester
models = [
    #("Random Forest", RandomForestClassifier(random_state=42)),
    #("AdaBoost", AdaBoostClassifier(random_state=42)),
 
    #("SVM", SVC(random_state=42)),
    ("KNN", KNeighborsClassifier()),
    #("Decision Tree", DecisionTreeClassifier(random_state=42)),
    #("Naive Bayes", GaussianNB()),
    #("XGBoost", XGBClassifier(random_state=42))
]

# Boucle pour entraîner et évaluer chaque modèle
for model_name, model in models:
    # Entraînement du modèle
    model.fit(X_train, y_train)
    
    # Prédiction sur les données de test
    y_pred = model.predict(X_test)
    
    # Évaluation du modèle
    accuracy_knn = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)
    
    # Affichage des résultats
    print(f"\nRésultats pour {model_name}:")
    print(f"Précision: {accuracy_knn}")
    print(f"Rapport de classification:\n{report}")
    print(f"Matrice de confusion:\n{conf_matrix}")


# %%
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Liste des modèles à tester
models = [
    #("Random Forest", RandomForestClassifier(random_state=42)),
    #("AdaBoost", AdaBoostClassifier(random_state=42)),
    #("Gradient Boosting", GradientBoostingClassifier(random_state=42)),
    #("Logistic Regression", LogisticRegression(random_state=42)),
    #("SVM", SVC(random_state=42)),
    #("KNN", KNeighborsClassifier()),
    ("Decision Tree", DecisionTreeClassifier(random_state=42)),
    #("Naive Bayes", GaussianNB()),
    #("XGBoost", XGBClassifier(random_state=42))
]

# Boucle pour entraîner et évaluer chaque modèle
for model_name, model in models:
    # Entraînement du modèle
    model.fit(X_train, y_train)
    
    # Prédiction sur les données de test
    y_pred = model.predict(X_test)
    
    # Évaluation du modèle
    accuracy_decTree = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)
    
    # Affichage des résultats
    print(f"\nRésultats pour {model_name}:")
    print(f"Précision: {accuracy_decTree}")
    print(f"Rapport de classification:\n{report}")
    print(f"Matrice de confusion:\n{conf_matrix}")


# %%
import matplotlib.pyplot as plt

# Accuracy values for the models
accuracies = [accuracy_decTree, accuracy_knn, accuracy_AdaBoost, accuracy]
models = ['Decision Tree', 'KNN', 'AdaBoost', 'Random Forest']

# Plotting the histogram
bars = plt.bar(models, accuracies, color=['blue', 'green', 'red', 'purple'])

# Adding accuracy values on top of the bars
for bar, accuracy in zip(bars, accuracies):
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01, f'{accuracy:.2f}',
             ha='center', va='bottom', fontsize=12)

plt.xlabel('Models')
plt.ylabel('Accuracy')
plt.title('Model Accuracies')
plt.ylim(0, 1)  # Since accuracy ranges from 0 to 1
plt.show()



# %%
 
from sklearn.tree import DecisionTreeClassifier
 
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Entraînement et évaluation du modèle Decision Tree
model_decTree = DecisionTreeClassifier(random_state=42)
model_decTree.fit(X_train, y_train)
y_pred_decTree = model_decTree.predict(X_test)
accuracy_decTree = accuracy_score(y_test, y_pred_decTree)
report_decTree = classification_report(y_test, y_pred_decTree)
conf_matrix_decTree = confusion_matrix(y_test, y_pred_decTree)

print(f"\nRésultats pour Decision Tree:")
print(f"Précision: {accuracy_decTree}")
print(f"Rapport de classification:\n{report_decTree}")
print(f"Matrice de confusion:\n{conf_matrix_decTree}")

 


# %%
def PredictTreeDec(X):
    df0 = pd.DataFrame([X], columns=[ 'DATA[0]'	,'DATA[1]',	'DATA[2]',	'DATA[3]',	'DATA[4]',	'DATA[5]',	'DATA[6]',	'DATA[7]'])

    X_scaled=scaler.transform(df0)
    y = model_decTree.predict(X_scaled)
    print(y)
    return y

    

# %%
PredictTreeDec([93,78,33,156,99,72,117,146])

# %%
import pickle
with open("RobustScaler.pkl", "wb") as f:
    pickle.dump(scaler, f)
with open("TreeDecModel_1.pkl","wb") as f:
    pickle.dump(model_decTree, f)
    


