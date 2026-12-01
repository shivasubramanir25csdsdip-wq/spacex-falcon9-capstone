from pathlib import Path
import pandas as pd, sqlite3
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/"data"/"spacex_launch_dash.csv")
print("Dataset shape:",df.shape)
print("Class counts:",df["class"].value_counts().to_dict())
print("Overall success rate:",round(df["class"].mean()*100,1),"%")
con=sqlite3.connect(ROOT/"data"/"spacex_capstone.sqlite")
df.to_sql("launches",con,if_exists="replace",index=False)
q='SELECT "Launch Site",COUNT(*) launches,SUM(class) successful,ROUND(AVG(class)*100,1) success_pct FROM launches GROUP BY "Launch Site"'
print(pd.read_sql_query(q,con))
X=df[["Flight Number","Launch Site","Payload Mass (kg)","Booster Version Category"]]; y=df["class"]
prep=ColumnTransformer([("num",Pipeline([("imp",SimpleImputer(strategy="median")),("scale",StandardScaler())]),["Flight Number","Payload Mass (kg)"]),("cat",Pipeline([("imp",SimpleImputer(strategy="most_frequent")),("oh",OneHotEncoder(handle_unknown="ignore"))]),["Launch Site","Booster Version Category"])])
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
models={"Logistic Regression":LogisticRegression(max_iter=2000,class_weight="balanced"),"SVM":SVC(C=1,kernel="rbf",class_weight="balanced"),"Decision Tree":DecisionTreeClassifier(max_depth=4,min_samples_leaf=2,random_state=42,class_weight="balanced"),"KNN":KNeighborsClassifier(n_neighbors=5)}
for name,est in models.items():
 pipe=Pipeline([("prep",prep),("model",est)]); pipe.fit(Xtr,ytr); pred=pipe.predict(Xte)
 print(name, "accuracy",round(accuracy_score(yte,pred),3),"precision",round(precision_score(yte,pred,zero_division=0),3),"recall",round(recall_score(yte,pred,zero_division=0),3),"F1",round(f1_score(yte,pred,zero_division=0),3))
 print("Confusion matrix:",confusion_matrix(yte,pred).tolist())
