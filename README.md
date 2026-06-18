# 🤖 Week 3: AI Recommendation Logic

## Objective

The objective of **Week 3** is to build a simple AI recommendation system that suggests suitable career paths based on the user's skills and interests.

## Technologies Used

- Python 3

## Features

- Accepts user skills as input
- Matches skills with predefined job profiles
- Calculates similarity scores
- Displays the Top 3 career recommendations
- Easy-to-use console interface

## How It Works

The program stores predefined job roles and their required skills. It compares the user's skills with each job profile, calculates a match score, sorts the results, and recommends the most suitable career options.

## Career Roles

- Data Scientist
- AI Engineer
- Backend Developer
- Web Developer
- DevOps Engineer
- Cyber Security Analyst

## How to Run

1. Open the terminal.
2. Navigate to the project folder.
3. Run:

```bash
python3 project3.py
```

## Sample Input

```text
python, sql, machine learning
```

## Sample Output

```text
Top Career Recommendations

1. Data Scientist
Match Score: 100%

2. AI Engineer
Match Score: 67%

3. Backend Developer
Match Score: 67%
```

## Project Structure

```text
week3/
│── project3.py
└── README.md
```

## Conclusion

This project demonstrates the basics of AI recommendation systems by matching user skills with predefined job profiles using similarity logic. It provides a simple foundation for understanding recommendation engines and personalized career suggestions.