"""
Personal Finance Budget Tracker
BIT1054 - Fundamental of Computational Thinking: Python
Final Project - Group Assignment

A Python application that helps users manage their personal finances
by tracking income, expenses, and providing budget analysis.

Authors: [Your Group Members' Names]
Student IDs: [Your Student IDs]
Date: July 30, 2025
"""

import datetime
import json
import os

class BudgetTracker:
    """
    Main class for the Budget Tracker application
    Demonstrates computational thinking concepts:
    - Decomposition: Breaking down financial management into smaller components
    - Abstraction: Hiding complex data operations behind simple methods
    - Algorithmic thinking: Step-by-step processes for budget calculations
    """
    
    def __init__(self):
        """Initialize the Budget Tracker with empty data structures"""
        self.income = []
        self.expenses = []
        self.categories = {
            'Food': 0,
            'Transportation': 0,
            'Entertainment': 0,
            'Education': 0,
            'Health': 0,
            'Shopping': 0,
            'Bills': 0,
            'Others': 0
        }
        self.data_file = 'budget_data.json'
        self.load_data()
    
    def display_menu(self):
        """Display the main menu options to the user"""
        print("\n" + "="*50)
        print("    PERSONAL FINANCE BUDGET TRACKER")
        print("="*50)
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Summary")
        print("4. View Category Breakdown")
        print("5. Set Budget Goals")
        print("6. Generate Financial Report")
        print("7. View Transaction History")
        print("8. Save & Exit")
        print("="*50)
    
    def get_user_choice(self):
        """Get and validate user menu choice"""
        while True:
            try:
                choice = int(input("Enter your choice (1-8): "))
                if 1 <= choice <= 8:
                    return choice
                else:
                    print("Please enter a number between 1 and 8.")
            except ValueError:
                print("Please enter a valid number.")
    
    def add_income(self):
        """Add income entry with validation"""
        print("\n--- ADD INCOME ---")
        
        # Get income source
        source = input("Enter income source (e.g., Job, Allowance, Scholarship): ").strip()
        if not source:
            print("Income source cannot be empty!")
            return
        
        # Get amount with validation
        while True:
            try:
                amount = float(input("Enter amount (RM): "))
                if amount <= 0:
                    print("Amount must be positive!")
                    continue
                break
            except ValueError:
                print("Please enter a valid number!")
        
        # Get date
        date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
        if not date:
            date = datetime.date.today().strftime("%Y-%m-%d")
        
        # Validate date format
        try:
            datetime.datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format! Using today's date.")
            date = datetime.date.today().strftime("%Y-%m-%d")
        
        # Add to income list
        income_entry = {
            'source': source,
            'amount': amount,
            'date': date
        }
        self.income.append(income_entry)
        print(f"✓ Income of RM{amount:.2f} from {source} added successfully!")
        self.save_data()
    
    def add_expense(self):
        """Add expense entry with category selection"""
        print("\n--- ADD EXPENSE ---")
        
        # Display categories
        print("Available Categories:")
        categories = list(self.categories.keys())
        for i, category in enumerate(categories, 1):
            print(f"{i}. {category}")
        
        # Get category selection
        while True:
            try:
                cat_choice = int(input(f"Select category (1-{len(categories)}): "))
                if 1 <= cat_choice <= len(categories):
                    category = categories[cat_choice - 1]
                    break
                else:
                    print(f"Please enter a number between 1 and {len(categories)}.")
            except ValueError:
                print("Please enter a valid number!")
        
        # Get description
        description = input("Enter expense description: ").strip()
        if not description:
            print("Description cannot be empty!")
            return
        
        # Get amount with validation
        while True:
            try:
                amount = float(input("Enter amount (RM): "))
                if amount <= 0:
                    print("Amount must be positive!")
                    continue
                break
            except ValueError:
                print("Please enter a valid number!")
        
        # Get date
        date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
        if not date:
            date = datetime.date.today().strftime("%Y-%m-%d")
        
        # Validate date format
        try:
            datetime.datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format! Using today's date.")
            date = datetime.date.today().strftime("%Y-%m-%d")
        
        # Add to expense list and update category
        expense_entry = {
            'category': category,
            'description': description,
            'amount': amount,
            'date': date
        }
        self.expenses.append(expense_entry)
        self.categories[category] += amount
        print(f"✓ Expense of RM{amount:.2f} for {description} added to {category}!")
        self.save_data()
    
    def calculate_totals(self):
        """Calculate total income and expenses"""
        total_income = sum(entry['amount'] for entry in self.income)
        total_expenses = sum(entry['amount'] for entry in self.expenses)
        return total_income, total_expenses
    
    def view_summary(self):
        """Display financial summary"""
        print("\n--- FINANCIAL SUMMARY ---")
        total_income, total_expenses = self.calculate_totals()
        balance = total_income - total_expenses
        
        print(f"Total Income:  RM{total_income:.2f}")
        print(f"Total Expenses: RM{total_expenses:.2f}")
        print("-" * 30)
        print(f"Current Balance: RM{balance:.2f}")
        
        if balance > 0:
            print("✓ You have a positive balance! Great job managing your finances!")
        elif balance == 0:
            print("⚠ You're breaking even. Consider building some savings.")
        else:
            print("⚠ You're spending more than you earn! Review your expenses.")
        
        # Savings rate calculation
        if total_income > 0:
            savings_rate = (balance / total_income) * 100
            print(f"Savings Rate: {savings_rate:.1f}%")
    
    def view_category_breakdown(self):
        """Display expenses by category with percentage breakdown"""
        print("\n--- EXPENSE CATEGORY BREAKDOWN ---")
        total_expenses = sum(self.categories.values())
        
        if total_expenses == 0:
            print("No expenses recorded yet.")
            return
        
        print(f"{'Category':<15} {'Amount':<12} {'Percentage'}")
        print("-" * 40)
        
        for category, amount in self.categories.items():
            if amount > 0:
                percentage = (amount / total_expenses) * 100
                print(f"{category:<15} RM{amount:<10.2f} {percentage:.1f}%")
        
        print("-" * 40)
        print(f"{'Total':<15} RM{total_expenses:<10.2f} 100.0%")
    
    def set_budget_goals(self):
        """Allow users to set monthly budget goals for categories"""
        print("\n--- SET BUDGET GOALS ---")
        budget_goals = {}
        
        for category in self.categories.keys():
            while True:
                try:
                    goal = input(f"Set monthly budget for {category} (RM) or Enter to skip: ").strip()
                    if not goal:
                        break
                    goal_amount = float(goal)
                    if goal_amount >= 0:
                        budget_goals[category] = goal_amount
                        break
                    else:
                        print("Budget must be non-negative!")
                except ValueError:
                    print("Please enter a valid number!")
        
        # Save budget goals
        if budget_goals:
            with open('budget_goals.json', 'w') as f:
                json.dump(budget_goals, f, indent=2)
            print("✓ Budget goals saved successfully!")
        
        # Compare with current spending
        self.compare_with_budget(budget_goals)
    
    def compare_with_budget(self, budget_goals):
        """Compare current spending with budget goals"""
        if not budget_goals:
            return
        
        print("\n--- BUDGET VS ACTUAL COMPARISON ---")
        print(f"{'Category':<15} {'Budget':<12} {'Actual':<12} {'Status'}")
        print("-" * 55)
        
        for category, budget in budget_goals.items():
            actual = self.categories[category]
            if actual <= budget:
                status = "✓ On Track"
            else:
                status = f"⚠ Over by RM{actual - budget:.2f}"
            
            print(f"{category:<15} RM{budget:<10.2f} RM{actual:<10.2f} {status}")
    
    def generate_financial_report(self):
        """Generate a comprehensive financial report"""
        print("\n" + "="*60)
        print("                    FINANCIAL REPORT")
        print("="*60)
        print(f"Report Generated: {datetime.date.today()}")
        
        # Summary section
        total_income, total_expenses = self.calculate_totals()
        balance = total_income - total_expenses
        
        print(f"\n📊 FINANCIAL OVERVIEW")
        print(f"Total Income:    RM{total_income:.2f}")
        print(f"Total Expenses:  RM{total_expenses:.2f}")
        print(f"Net Balance:     RM{balance:.2f}")
        
        # Income breakdown
        print(f"\n💰 INCOME SOURCES")
        income_sources = {}
        for entry in self.income:
            source = entry['source']
            income_sources[source] = income_sources.get(source, 0) + entry['amount']
        
        for source, amount in income_sources.items():
            print(f"- {source}: RM{amount:.2f}")
        
        # Top expenses
        print(f"\n💸 TOP EXPENSE CATEGORIES")
        sorted_categories = sorted(self.categories.items(), key=lambda x: x[1], reverse=True)
        for category, amount in sorted_categories[:5]:
            if amount > 0:
                print(f"- {category}: RM{amount:.2f}")
        
        # Financial health indicators
        print(f"\n📈 FINANCIAL HEALTH INDICATORS")
        if total_income > 0:
            expense_ratio = (total_expenses / total_income) * 100
            print(f"- Expense-to-Income Ratio: {expense_ratio:.1f}%")
            
            if expense_ratio < 80:
                print("- Status: Excellent financial management! 🌟")
            elif expense_ratio < 100:
                print("- Status: Good, but consider increasing savings 👍")
            else:
                print("- Status: Review expenses to avoid overspending ⚠️")
    
    def view_transaction_history(self):
        """Display all transactions in chronological order"""
        print("\n--- TRANSACTION HISTORY ---")
        
        # Combine income and expenses with type indicator
        all_transactions = []
        
        for entry in self.income:
            all_transactions.append({
                'date': entry['date'],
                'type': 'Income',
                'description': entry['source'],
                'amount': entry['amount']
            })
        
        for entry in self.expenses:
            all_transactions.append({
                'date': entry['date'],
                'type': 'Expense',
                'description': f"{entry['category']} - {entry['description']}",
                'amount': -entry['amount']  # Negative for expenses
            })
        
        # Sort by date
        all_transactions.sort(key=lambda x: x['date'])
        
        if not all_transactions:
            print("No transactions recorded yet.")
            return
        
        print(f"{'Date':<12} {'Type':<8} {'Description':<30} {'Amount'}")
        print("-" * 65)
        
        running_balance = 0
        for transaction in all_transactions:
            running_balance += transaction['amount']
            amount_str = f"RM{abs(transaction['amount']):.2f}"
            if transaction['type'] == 'Expense':
                amount_str = f"-{amount_str}"
            else:
                amount_str = f"+{amount_str}"
            
            print(f"{transaction['date']:<12} {transaction['type']:<8} {transaction['description']:<30} {amount_str}")
        
        print("-" * 65)
        print(f"Current Balance: RM{running_balance:.2f}")
    
    def save_data(self):
        """Save all data to JSON file"""
        data = {
            'income': self.income,
            'expenses': self.expenses,
            'categories': self.categories
        }
        
        try:
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def load_data(self):
        """Load data from JSON file if it exists"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                
                self.income = data.get('income', [])
                self.expenses = data.get('expenses', [])
                
                # Update categories from loaded expenses
                loaded_categories = data.get('categories', {})
                for category in self.categories:
                    self.categories[category] = loaded_categories.get(category, 0)
                    
        except Exception as e:
            print(f"Error loading data: {e}")
            print("Starting with fresh data.")
    
    def run(self):
        """Main application loop"""
        print("Welcome to Personal Finance Budget Tracker!")
        print("Helping you manage your finances with computational thinking! 💰")
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == 1:
                self.add_income()
            elif choice == 2:
                self.add_expense()
            elif choice == 3:
                self.view_summary()
            elif choice == 4:
                self.view_category_breakdown()
            elif choice == 5:
                self.set_budget_goals()
            elif choice == 6:
                self.generate_financial_report()
            elif choice == 7:
                self.view_transaction_history()
            elif choice == 8:
                print("\nSaving data and exiting...")
                self.save_data()
                print("Thank you for using Personal Finance Budget Tracker!")
                print("Keep up the great financial management! 🌟")
                break
            
            input("\nPress Enter to continue...")


def main():
    """Main function to start the application"""
    try:
        budget_tracker = BudgetTracker()
        budget_tracker.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Please restart the application.")


if __name__ == "__main__":
    main()



