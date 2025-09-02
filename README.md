# Personal Finance Budget Tracker

**BIT1054 - Fundamental of Computational Thinking: Python**  
**Final Project - Group Assignment**

A comprehensive Python application that helps users manage their personal finances through income tracking, expense management, and financial analysis.

## 📋 Table of Contents

- [Features](#features)
- [System Requirements](#system-requirements)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [User Guide](#user-guide)
- [File Structure](#file-structure)
- [Team Members](#team-members)
- [Screenshots](#screenshots)

## ✨ Features

### Core Functionality

- **Income Tracking**: Record multiple income sources with dates and amounts
- **Expense Management**: Categorized expense tracking with 8 predefined categories
- **Financial Analysis**: Real-time balance calculations and savings rate analysis
- **Budget Goals**: Set monthly budget limits and track spending against goals
- **Comprehensive Reporting**: Detailed financial reports with insights
- **Transaction History**: Chronological view of all financial activities
- **Data Persistence**: Automatic saving and loading of financial data

### Technical Features

- **Input Validation**: Robust validation for all user inputs
- **Error Handling**: Comprehensive exception handling for reliable operation
- **JSON Data Storage**: Structured data persistence using JSON format
- **Object-Oriented Design**: Clean, maintainable code architecture
- **User-Friendly Interface**: Intuitive menu-driven system

## 🖥️ System Requirements

- **Python Version**: Python 3.6 or higher
- **Operating System**: Windows, macOS, or Linux
- **Required Modules**:
  - `datetime` (built-in)
  - `json` (built-in)
  - `os` (built-in)
- **Storage**: Minimal disk space required (< 1MB)
- **Memory**: Standard Python memory requirements

## 🔧 Installation

### Step 1: Verify Python Installation

Open your terminal/command prompt and check Python version:

```bash
python --version
```

If Python is not installed, download it from [python.org](https://www.python.org/downloads/)

### Step 2: Download Project Files

1. Download all project files to a folder on your computer
2. Ensure you have the following files:
   - `main.py` (main application file)
   - `Project_Proposal.md` (project proposal document)
   - `Project_Report.md` (comprehensive project report)
   - `README.md` (this file)

### Step 3: No Additional Dependencies

This application uses only Python's built-in modules, so no additional installations are required.

## 🚀 How to Run

### Option 1: Command Line (Recommended)

1. Open terminal/command prompt
2. Navigate to the project directory:
   ```bash
   cd "C:\Users\user\Documents\-- My University\ProjectPython"
   ```
3. Run the application:
   ```bash
   python main.py
   ```

### Option 2: Python IDE

1. Open your preferred Python IDE (IDLE, PyCharm, VS Code, etc.)
2. Open the `main.py` file
3. Run the file (F5 in IDLE, or use your IDE's run command)

### Option 3: Double-Click (Windows)

1. If Python is properly associated with .py files, you can double-click `main.py`
2. This will open a command prompt window with the application

## 📖 User Guide

### Getting Started

1. **First Run**: When you first run the application, it will start with empty data
2. **Navigation**: Use the numbered menu options (1-8) to navigate
3. **Data Entry**: Follow the prompts to enter your financial information
4. **Automatic Saving**: Your data is automatically saved after each transaction

### Menu Options Explained

#### 1. Add Income

- Record income from various sources (job, allowance, scholarship)
- Enter source name, amount, and date (optional - defaults to today)
- All inputs are validated for accuracy

#### 2. Add Expense

- Select from 8 predefined categories:
  - Food, Transportation, Entertainment, Education
  - Health, Shopping, Bills, Others
- Enter description and amount
- Category totals are automatically updated

#### 3. View Summary

- See total income, expenses, and current balance
- View savings rate percentage
- Get financial health indicators

#### 4. View Category Breakdown

- See expenses broken down by category
- View spending percentages for each category
- Identify your highest spending areas

#### 5. Set Budget Goals

- Set monthly spending limits for each category
- Compare actual spending with your goals
- Get alerts when you exceed budget limits

#### 6. Generate Financial Report

- Comprehensive financial overview
- Income source breakdown
- Top expense categories
- Financial health indicators and recommendations

#### 7. View Transaction History

- Chronological list of all transactions
- See income and expenses with running balance
- Track your financial activity over time

#### 8. Save & Exit

- Manually save your data (though auto-save is active)
- Exit the application safely

### Data Management

- **Automatic Saving**: Data is saved after each transaction
- **Data Location**: Stored in `budget_data.json` in the same folder
- **Backup**: You can manually copy the JSON file for backup
- **Reset**: Delete the JSON file to start fresh

### Tips for Best Use

1. **Regular Updates**: Enter transactions regularly for accurate tracking
2. **Detailed Descriptions**: Use clear descriptions for easier identification
3. **Set Realistic Goals**: Start with achievable budget goals
4. **Review Reports**: Check financial reports weekly for insights
5. **Category Accuracy**: Choose appropriate categories for better analysis

## 📁 File Structure

```
ProjectPython/
│
├── main.py                    # Main application file
├── Project_Proposal.md        # Project proposal document
├── Project_Report.md          # Comprehensive project report
├── README.md                  # This user guide
├── budget_data.json          # Auto-generated data file (after first use)
└── budget_goals.json         # Auto-generated goals file (if goals are set)
```

### File Descriptions

- **main.py**: Contains the complete Python application code
- **budget_data.json**: Stores your income, expense, and category data
- **budget_goals.json**: Stores your budget goals for each category
- **Documentation files**: Project proposal, report, and user guide

## 👥 Team Members

| Name       | Student ID | Section   | Program   | Role                               |
| ---------- | ---------- | --------- | --------- | ---------------------------------- |
| [Member 1] | [ID]       | [Section] | [Program] | UI Design, Income Management       |
| [Member 2] | [ID]       | [Section] | [Program] | Expense Tracking, Data Persistence |
| [Member 3] | [ID]       | [Section] | [Program] | Financial Analysis, Calculations   |
| [Member 4] | [ID]       | [Section] | [Program] | Reporting, Testing                 |
| [Member 5] | [ID]       | [Section] | [Program] | Documentation, Presentation        |

## 📸 Screenshots

### Main Menu

```
==================================================
    PERSONAL FINANCE BUDGET TRACKER
==================================================
1. Add Income
2. Add Expense
3. View Summary
4. View Category Breakdown
5. Set Budget Goals
6. Generate Financial Report
7. View Transaction History
8. Save & Exit
==================================================
```

### Financial Summary Example

```
--- FINANCIAL SUMMARY ---
Total Income:  RM2400.00
Total Expenses: RM1850.75
------------------------------
Current Balance: RM549.25
✓ You have a positive balance! Great job managing your finances!
Savings Rate: 22.9%
```

## 🔧 Troubleshooting

### Common Issues and Solutions

#### Application Won't Start

- **Issue**: Error when running `python main.py`
- **Solution**: Ensure Python is installed and accessible from command line
- **Check**: Run `python --version` to verify installation

#### Data Not Saving

- **Issue**: Data disappears when restarting application
- **Solution**: Check file permissions in the project directory
- **Note**: Application needs write access to create JSON files

#### Invalid Input Errors

- **Issue**: Application keeps asking for input
- **Solution**: Follow the input format requirements:
  - Amounts: Enter positive numbers only
  - Dates: Use YYYY-MM-DD format or press Enter for today
  - Menu choices: Enter numbers 1-8 only

#### File Not Found Errors

- **Issue**: Error messages about missing files
- **Solution**: Ensure `main.py` is in the current directory
- **Check**: Navigate to the correct folder before running

### Getting Help

If you encounter issues not covered here:

1. Check that all files are in the same directory
2. Verify Python installation and version
3. Ensure you have write permissions in the project folder
4. Try running from a different directory or copying files to a new location

## 🎯 Educational Objectives

This project demonstrates:

- **Computational Thinking**: Decomposition, abstraction, pattern recognition, and algorithmic thinking
- **Python Programming**: Object-oriented programming, file I/O, data structures, and error handling
- **Problem-Solving**: Real-world problem analysis and systematic solution development
- **Software Development**: Complete application lifecycle from planning to implementation

## 📝 License and Usage

This project is developed for educational purposes as part of the BIT1054 course at City University Malaysia. Feel free to use and modify the code for learning purposes.

---

**Developed by [Your Group Name]**  
**BIT1054 - Fundamental of Computational Thinking: Python**  
**City University Malaysia - Cyberjaya Campus**  
**July 2025**
