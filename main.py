import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

df = pd.read_csv("WineQT.csv")

x =df[[
    "fixed acidity",
    "volatile acidity",
    "citric acid",
    "residual sugar",
    "chlorides",
    "free sulfur dioxide",
    "total sulfur dioxide",
    "density",
    "pH",
    "sulphates",
    "alcohol"
]]

y=df["quality"]

x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

model = RandomForestRegressor(random_state=42)


model.fit(x_train,y_train)

y_pred = model.predict(x_test)

score = r2_score(y_test,y_pred)

print(f"R2 Score: {score:.2f}")

print("\nEnter Wine Details")
fixed_acidity = float(input("Fixed Acidity: "))
volatile_acidity = float(input("Volatile Acidity: "))
citric_acid = float(input("Citric Acid: "))
residual_sugar = float(input("Residual Sugar: "))
chlorides = float(input("Chlorides: "))
free_sulfur_dioxide = float(input("Free Sulfur Dioxide: "))
total_sulfur_dioxide = float(input("Total Sulfur Dioxide: "))
density = float(input("Density: "))
ph = float(input("pH: "))
sulphates = float(input("Sulphates: "))
alcohol = float(input("Alcohol: "))

user_data = pd.DataFrame([{
    "fixed acidity": fixed_acidity,
    "volatile acidity": volatile_acidity,
    "citric acid": citric_acid,
    "residual sugar": residual_sugar,
    "chlorides": chlorides,
    "free sulfur dioxide": free_sulfur_dioxide,
    "total sulfur dioxide": total_sulfur_dioxide,
    "density": density,
    "pH": ph,
    "sulphates": sulphates,
    "alcohol": alcohol
}])

prediction = model.predict(user_data)

print(f"\nPredicted Wine Quality: {prediction[0]:.2f}")
