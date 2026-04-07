import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Product Performance data.csv")
print(df.head())
print(df.info())

plt.figure(figsize=(8,5))
sns.histplot(df['Product_Price'], kde=True)
plt.title("Product Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(x=df['Product_Price'], y=df['Product_Rating'])
plt.title("Price vs Rating")
plt.xlabel("Product Price")
plt.ylabel("Rating")
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x=df['Discount_Rate'])
plt.title("Discount Rate Distribution")
plt.show()

#Save Cleaned Dataset

df.to_csv("Cleaned_Prduct_Perfomance_data.csv",index=False)
print("Cleaned dataset saved as Cleaned_Prduct_Perfomance_data.csv")