import pandas as pd
import json
df = pd.read_csv("student.csv", sep="\s+")
print("Original Data:\n")
print(df)
df['Total'] = df[['Maths', 'Science', 'English']].sum(axis=1)
df['Average'] = (df['Total'] / 3).round(2)
def calculate_grade(avg):
if avg >= 90:
return 'A'
elif avg >= 75:
return 'B'
elif avg >= 60:
return 'C'
else:
return 'D'
df['Grade'] = df['Average'].apply(calculate_grade)
df.to_csv("processed_students.csv", index=False)
student_data = df.to_dict(orient="records")
with open("students.json", "w") as file:
json.dump(student_data, file, indent=4)
print("\nProcessed Data:\n")
print(df)
print("\nData successfully processed and saved!")