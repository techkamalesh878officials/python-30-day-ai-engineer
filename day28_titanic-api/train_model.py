#day27
import pandas as pd
import seaborn as sns
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split,cross_val_score,GridSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.metrics import accuracy_score,confusion_matrix,classification_report
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.pipeline import Pipeline
try:
    tds = sns.load_dataset("titanic")
except Exception as e:
    print("Could not load dataset (check internet connection):", e)
    raise SystemExit
num_cols = ['pclass','age','sibsp','parch','fare']
cat_cols = ['sex','embarked']
x=tds[num_cols+cat_cols]
y=tds['survived']
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,stratify=y,random_state=42)#train_test_split process
print(f'''Dataset
-------
Shape          : {tds.shape}
Features       : {x.shape[1]}
\t{y.value_counts().to_string()}\t
Missing values : {tds.isnull().sum().sum()}
Duplicates     : {tds.duplicated().sum()}
''')
sur_cl=tds.groupby('class', observed=True)['survived'].mean()
sur_sx=tds.groupby('sex')['survived'].mean()
print(f'''Stats:
------
Survived rate by sex   : \n{sur_sx.to_string()}
\nSurvived rate by Class : \n{sur_cl.to_string()}''')
num_pipeline=Pipeline(
    [('imputer',SimpleImputer(strategy='median')), ('scaler',StandardScaler())]
)
cat_pipeline=Pipeline([
    ('imputer',SimpleImputer(strategy='most_frequent')),
    ('encoder',OneHotEncoder(handle_unknown='ignore', sparse_output=False)),
])
preprocessor=ColumnTransformer(
    transformers=[
        ('num', num_pipeline, num_cols),('cat', cat_pipeline, cat_cols),])#,remainder='drop',
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000,random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42),
    }
print(f'''\nCross-Validation (5-fold, on training data only)
-------------------------------------------------''')
best_name,best_score,best_pipeline=None,-1,None
for name, clf in models.items():
  pipe=Pipeline([('preprocess', preprocessor),('classifier',clf)])
  scores=cross_val_score(pipe,x_train,y_train,cv=5,scoring="accuracy")
  print(f"{name:<20}: mean {scores.mean():.4f}  std {scores.std():.4f}")
  if scores.mean()>best_score:
    best_name,best_score,best_pipeline=name,scores.mean(),pipe
print(f"\nBest Model: {best_name} (CV mean: {best_score:.4f})")

best_pipeline.fit(x_train, y_train)
y_pred = best_pipeline.predict(x_test)

pipe_rf = Pipeline([('preprocess', preprocessor), ('classifier', RandomForestClassifier(random_state=42))])
gs = GridSearchCV(pipe_rf, {'classifier__n_estimators': [100, 200], 'classifier__max_depth': [3, 5, None]}, cv=5, scoring='accuracy')
gs.fit(x_train, y_train)
print("\nGridSearchCV (Random Forest)")
print("Best params   :", gs.best_params_)
print(f"Best CV score : {gs.best_score_:.4f}")

best = gs.best_estimator_
pred = best.predict(x_test)
print("\nTest evaluation")
print(f"Accuracy: {accuracy_score(y_test, pred):.4f}")
print("Confusion matrix:")
print(confusion_matrix(y_test, pred))
print(classification_report(y_test, pred, target_names=['died', 'survived']))

joblib.dump(best, "titanic_model.joblib")
print("Saved model: titanic_model.joblib")
loaded = joblib.load("titanic_model.joblib")
#inputs
pclass_in=int(input('\nEnter pclass in number : '))
sex_in=input('Enter male or female   : ')
age_in=int(input('Enter Age              : '))
sibsp_in=int(input('Enter sibsp in number  : '))
parch_in=int(input('Enter parch in number  : '))
fare_in=float(input('Enter fare in number   : '))
emb_in=input('Enter embarked (S/C/Q) : ')
p = pd.DataFrame([{'pclass': pclass_in, 'sex': sex_in, 'age': age_in, 'sibsp': sibsp_in, 'parch': parch_in, 'fare': fare_in, 'embarked': emb_in}])
prob = loaded.predict_proba(p)[0][1]
print(f"\nCustom passenger ({age_in}, {sex_in}, {pclass_in}st class): {'survived' if prob >= 0.5 else 'did not survive'} (probability {prob:.2f})")

names = loaded.named_steps['preprocess'].get_feature_names_out()
imp = pd.Series(loaded.named_steps['classifier'].feature_importances_, index=names).sort_values(ascending=False)
print("\nTop 5 features (Random Forest importance)")
for f, v in imp.head(5).items():
    print(f"{f:<15}: {v:.4f}")