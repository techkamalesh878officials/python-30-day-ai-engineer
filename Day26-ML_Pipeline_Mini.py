#Day26
import pandas as pd
import joblib
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.linear_model import LogisticRegression#model 1
from sklearn.ensemble import RandomForestClassifier#model 2
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score,classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
data=load_wine()
lwd=pd.DataFrame(data.data,columns=data.feature_names)
lwd['target']=data.target
x=lwd.drop('target',axis=1)#independent variable
y=lwd['target']#dependent variable
print(f'''Day 26 - ML Pipeline

Dataset
Shape   : {lwd.shape}
Classes : {y.value_counts().sort_index().tolist(),data.target_names.tolist()}
Missing : {lwd.isnull().sum().sum()}''')
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,stratify=y,random_state=42)#stratify=y used to preserve class proportions across train and test splits
print(f'''
Split
X_train : {x_train.shape}
X_test  : {x_test.shape}
      ''')
searches={
    "Logistic Regression": GridSearchCV(
        Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000, random_state=42))]),
        {"model__C": [0.01,0.1,1,10]}, cv=5, scoring="accuracy"),
    "Random Forest": GridSearchCV(
        Pipeline([("scaler", StandardScaler()), ("model", RandomForestClassifier(random_state=42))]),
        {"model__n_estimators": [50, 100], "model__max_depth": [3, 5, None]}, cv=5, scoring="accuracy"),
}
print('Tuning :-')
best_name, best_score = None, -1
for name, gs in searches.items():
    gs.fit(x_train, y_train)
    print(f"{name} : best params {gs.best_params_}, CV : {gs.best_score_:.4f}")
    if gs.best_score_ > best_score:
        best_name, best_score = name, gs.best_score_
print(f'Winner : {best_name} \nBest Score : {best_score:.2f}')
best=searches[best_name].best_estimator_
y_pred=best.predict(x_test)
print("\nTest Evaluation :-")
print(f"Accuracy: {accuracy_score(y_test, y_pred,):.4f}")
print(f"Confusion Matrix:\n{confusion_matrix(y_test, y_pred)}")
print(f"\nClassification Report:\n{classification_report(y_test, y_pred, target_names=data.target_names)}")
#here,the best altered model save and load by using joblib for future use:- 
joblib.dump(best, "wine_model.jl")
print("Saved model: wine_model.jl")
loaded=joblib.load("wine_model.jl")
sample=x_test.iloc[:3]
print("Reloaded predictions:", loaded.predict(sample).tolist())
print("Actual              :", y_test.iloc[:3].tolist())
print("\nPredictions (first 5):")
print(f"{'Sample':<8} {'Actual':<8} {'Predicted':<11} {'Probabilities'}")
print("-"*55)
probs=loaded.predict_proba(x_test.iloc[:5])
preds=loaded.predict(x_test.iloc[:5])
for i in range(5):
    prob_list = [round(float(p),3) for p in probs[i]]
    print(f"{i + 1:<8} {y_test.iloc[i]:<8} {preds[i]:<11} {prob_list}")
