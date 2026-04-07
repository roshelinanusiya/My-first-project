import pandas as pd
data={
  "name":["Anu","Subash","Rushiba","Swany","Harshitha"],
  "Marks":[85,92,78,70,88]
  "Department":["DS","CS","IT","CS","ECE","IT"]
}
df=pd.DataFrame(data)
print("Dataset:\n",df)
print("\nAverage Marks:",df["Marks"].mean())
print("\nHighest Marks:",df["Marks"].max())
print("\nLowest Marks:",df["Marks"].min())
print("\nAverage Marks by Department:")
print("\ndf.groupby("Department")["Marks"].mean())
