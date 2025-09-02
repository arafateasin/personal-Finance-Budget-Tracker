# Personal Finance Budget Tracker – Comprehensive Documentation

## 1. Team & Work Division

| Name     | Student ID | Section   | Program   | Role/Responsibility                                             |
| -------- | ---------- | --------- | --------- | --------------------------------------------------------------- |
| Member 1 | [ID]       | [Section] | [Program] | UI Design, Income Management                                    |
| Member 2 | [ID]       | [Section] | [Program] | Expense Tracking, Data Persistence                              |
| Member 3 | [ID]       | [Section] | [Program] | Financial Analysis, Calculations                                |
| Member 4 | [ID]       | [Section] | [Program] | Reporting, Testing, Documentation, UML, Diagrams (Hardest Part) |

**Note:** Member 4 is assigned the most challenging part: comprehensive documentation, UML, diagrams, and ensuring all features are well-explained.

---

## 2. Project Overview

A Python application to help users (especially students) manage their finances by tracking income, expenses, and providing budget analysis, with a focus on SDG Goal 4 (Quality Education) and Goal 8 (Decent Work and Economic Growth).

---

## 3. SDG Goals Alignment

- **SDG 4: Quality Education** – Promotes financial literacy and computational thinking.
- **SDG 8: Decent Work and Economic Growth** – Encourages responsible financial behavior, reducing stress and supporting academic and career success.

---

## 4. Tech Stack

- **Language:** Python 3.6+
- **Libraries:** datetime, json, os (all built-in)
- **Data Storage:** JSON files
- **Platform:** Cross-platform (Windows, macOS, Linux)

---

## 5. File Structure

```
ProjectPython/
│
├── main.py                    # Main application file
├── Project_Proposal.md        # Project proposal document
├── Project_Report.md          # Comprehensive project report
├── README.md                  # User guide
├── Presentation_Slides.md     # Presentation slides
├── budget_data.json           # Auto-generated data file (after first use)
├── budget_goals.json          # Auto-generated goals file (if goals are set)
└── sample_data.json           # Sample data for demonstration
```

---

## 6. UML Diagrams

### 6.1 Class Diagram

```plaintext
+-------------------+
|   BudgetTracker   |
+-------------------+
| - income: list    |
| - expenses: list  |
| - categories: dict|
| - data_file: str  |
+-------------------+
| + add_income()    |
| + add_expense()   |
| + view_summary()  |
| + set_budget_goals() |
| + generate_report() |
+-------------------+
```

### 6.2 Use Case Diagram

```plaintext
[User] --> (Add Income)
[User] --> (Add Expense)
[User] --> (View Summary)
[User] --> (Set Budget Goals)
[User] --> (Generate Report)
```

---

## 7. Flowchart

```plaintext
START
  |
  v
Display Menu
  |
  v
Get User Choice
  |
  +-------------------+
  |                   |
Add Income       Add Expense
  |                   |
  v                   v
Save Data         Save Data
  |                   |
  v                   v
  RETURN TO MENU
```

---

## 8. Pseudocode

### Add Income

```
1. Prompt user for income source
2. Validate input
3. Prompt user for amount
4. Validate amount
5. Prompt user for date (optional)
6. Validate date
7. Save income record
8. Confirm success
```

### Generate Report

```
1. Calculate total income and expenses
2. Determine balance
3. Display financial summary
4. Provide insights (e.g., savings rate)
```

---

## 9. Features Explained

### Core Features

1. **Income Tracking**: Record multiple income sources with dates and amounts.
2. **Expense Management**: Categorized expense tracking with 8 predefined categories.
3. **Financial Analysis**: Real-time balance calculations and savings rate analysis.
4. **Budget Goals**: Set monthly budget limits and track spending against goals.
5. **Comprehensive Reporting**: Detailed financial reports with insights.
6. **Transaction History**: Chronological view of all financial activities.
7. **Data Persistence**: Automatic saving and loading of financial data.

---

## 10. Future Improvements

1. **Graphical User Interface**: Using tkinter or a web framework.
2. **Data Visualization**: Charts and graphs for better insights.
3. **Export Features**: Export reports to PDF or Excel.
4. **Mobile Application**: On-the-go financial tracking.
5. **Machine Learning**: Predictive analysis for spending patterns.

---

## 11. Conclusion

The "Personal Finance Budget Tracker" is a practical tool that aligns with SDG goals, promotes financial literacy, and demonstrates computational thinking. It is a foundation for future enhancements and advanced projects.
