
import pandas as pd
import DB_connection
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

def fetch_student_data():

    conn = DB_connection.create_connection()

    query = """
    SELECT student_id, study_hours,
           attempt1_marks, attempt4_marks,
           attempt8_marks, attempt12_marks,
           attempt16_marks, attempt20_marks
    FROM Student_Records
    """

    data = pd.read_sql(query, conn)

    conn.close()

    return data


data = fetch_student_data()
print(data)

data["average_marks"] = data[[
    "attempt1_marks",
    "attempt4_marks",
    "attempt8_marks",
    "attempt12_marks",
    "attempt16_marks",
    "attempt20_marks"
]].mean(axis=1)

data["result"] = data["average_marks"].apply(
    lambda avg: "Pass" if avg >= 30 else "Fail"
)

print(data[["student_id", "average_marks", "result"]])


# Model Training

X = data[[
    "study_hours",
    "attempt1_marks",
    "attempt4_marks",
    "attempt8_marks",
    "attempt12_marks",
    "attempt16_marks",
    "attempt20_marks"
]]

y = data["result"]

if len(y.unique()) < 2:
    print("Error: Dataset must contain both Pass and Fail records.")

else:
    model = make_pipeline(
        StandardScaler(),
        LogisticRegression()
    )

    model.fit(X, y)

    print("\nModel trained successfully!")

    predictions = model.predict(X)

    data["predicted_result"] = predictions

    print("\nStudent Predictions:")
    print(data[["student_id", "result", "predicted_result"]])

    conn = DB_connection.create_connection()

    cursor = conn.cursor()

    for student_id, predicted_result in zip(data["student_id"], predictions):

        cursor.execute(
            "UPDATE Student_Records SET result = %s WHERE student_id = %s",
            (predicted_result, int(student_id))
        )

        print("Updated rows:", cursor.rowcount)
        
    conn.commit()

    cursor.close()
    conn.close()

    print("\nPredicted results saved to MySQL successfully!")