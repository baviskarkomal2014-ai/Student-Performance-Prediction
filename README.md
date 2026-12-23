# Student Performance Prediction System

## Project Overview
The Student Performance Prediction System is a desktop-based application developed using Python, Tkinter, MySQL, and Machine Learning. It predicts whether a student is likely to Pass or Fail based on their study hours and academic performance across multiple assessment attempts.

## Features
- Student Registration
- Student Details Management
- Study Hours Input
- Academic Marks Collection
- MySQL Database Integration
- Student Performance Prediction using Logistic Regression
- Pass/Fail Result Prediction
- Automatic Result Storage in MySQL

## Technologies Used
- **Programming Language:** Python
- **GUI:** Tkinter
- **Database:** MySQL
- **Machine Learning:** Scikit-learn (Logistic Regression)
- **Libraries:** Pandas, NumPy, MySQL Connector

## Project Structure

```text
Student_Performance_Prediction/
│
├── Form1.py
├── Form2.py
├── Prediction_model.py
├── DB_connection.py
├── DB_Queries.sql
├── Student_Performance_DB.sql
└── .gitignore
```

## Input Parameters

The system collects the following information:

- Student Name
- Roll Number
- Course
- Current Year
- Daily Study Hours
- Marks obtained in 1st, 4th, 8th, 12th, 16th, and 20th attempts.

## Prediction Criteria

The system calculates the average marks of all six attempts.

- **Pass:** Average marks ≥ 30 out of 50
- **Fail:** Average marks < 30 out of 50

The Logistic Regression model uses study hours and academic marks to predict the student's performance.

## Database Setup

1. Install MySQL Server and MySQL Workbench.
2. Open MySQL Workbench and connect to your local MySQL server.
3. Open and execute `Student_Performance_DB.sql` to create the database, table, and sample records.
4. Open `DB_connection.py`.
5. Update the MySQL username and password according to your local configuration.

## Installation

Install the required Python libraries:

```bash
pip install pandas numpy scikit-learn mysql-connector-python
```

Tkinter is generally included with standard Python installations.

## How to Run

1. Open the project folder in VS Code.
2. Make sure MySQL Server is running.
3. Verify the database connection settings.
4. Run the following command:

```bash
python Form1.py
```

5. Register student details and enter academic information.
6. View the predicted performance result.

## Machine Learning Model

The project uses Logistic Regression for binary classification (Pass/Fail).

The model is trained using sample student records for demonstration purposes. The prediction is based on the academic inputs and study hours provided to the system.

## Future Enhancements

- Increase the size and diversity of the student dataset.
- Improve model accuracy through proper model evaluation.
- Add graphical performance reports.
- Develop a more advanced student performance analysis dashboard.

## Author

**Komal Patil**

## License

This project is developed for educational purposes.
