from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix

OUT = Path("outputs"); OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(17)
n = 2500
df = pd.DataFrame({
    "tenure_months": rng.integers(1, 73, n),
    "monthly_charges": rng.normal(68, 22, n).clip(15, 150),
    "support_tickets_90d": rng.poisson(1.5, n),
    "late_payments_6m": rng.poisson(.7, n),
    "contract_type": rng.choice(["Month-to-month","One year","Two year"], n, p=[.55,.27,.18]),
    "payment_method": rng.choice(["Card","Bank transfer","E-wallet"], n)
})
logit = (-2.0 - .035*df.tenure_months + .018*df.monthly_charges +
         .35*df.support_tickets_90d + .45*df.late_payments_6m +
         1.0*(df.contract_type=="Month-to-month"))
prob = 1/(1+np.exp(-logit))
df["churned"] = rng.binomial(1, prob)
df["customer_id"] = [f"C{i:05}" for i in range(n)]
df.to_csv(OUT/"customer_churn.csv", index=False)

features = ["tenure_months","monthly_charges","support_tickets_90d",
            "late_payments_6m","contract_type","payment_method"]
numeric = features[:4]; categorical = features[4:]
pre = ColumnTransformer([
    ("num", Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())]), numeric),
    ("cat", Pipeline([("impute",SimpleImputer(strategy="most_frequent")),("onehot",OneHotEncoder(handle_unknown="ignore"))]), categorical)
])
model = Pipeline([("preprocess",pre),("classifier",LogisticRegression(max_iter=1000,class_weight="balanced"))])
X_train,X_test,y_train,y_test = train_test_split(df[features],df.churned,test_size=.25,random_state=42,stratify=df.churned)
model.fit(X_train,y_train)
pred = model.predict(X_test); scores = model.predict_proba(X_test)[:,1]
(OUT/"model_metrics.txt").write_text(
    f"ROC-AUC: {roc_auc_score(y_test,scores):.3f}\\n\\n"+
    classification_report(y_test,pred)+
    "\\nConfusion matrix:\\n"+str(confusion_matrix(y_test,pred))
)
df["churn_probability"] = model.predict_proba(df[features])[:,1]
df["risk_band"] = pd.cut(df.churn_probability, bins=[-0.01,.35,.65,1], labels=["Low","Medium","High"])
df[["customer_id","churn_probability","risk_band","churned"]].to_csv(OUT/"customer_risk_scores.csv",index=False)
print((OUT/"model_metrics.txt").read_text())
print("Synthetic data is for demonstrating the workflow, not evidence of real-world model performance.")
