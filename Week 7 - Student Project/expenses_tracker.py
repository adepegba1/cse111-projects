import csv
import os
"""
Expense Tracker Program

This program helps users record, monitor, and manage expenses effectively.

Features:
- Add new expenses with category, amount, description, and date.
- Set a budget limit for each expense category.
- View total expenses across all categories.
- Get a breakdown of expenses by category.
- Receive alerts when spending exceeds the set budget.

Purpose:
Designed for individuals or small businesses to track spending, control budgets, 
and make informed financial decisions.
"""

# The user must save a csv file on the same path with the program
filename = "expenses.csv" # file created on my system with the name

# budget limit dictionary
budget_limit = {}

# Index constants based on CSV header order
AMOUNT_INDEX = 1
CATEGORY_INDEX = 0

def add_expense(category, amount, description, date):
	"""
		Add new expenses to the expenses.csv document
		Parameter:
			Amount(float): The amount of the expenses
			Category(str): The category of the expenses
			Description(str): Optional description for the expenses
			Date(str): The date in which the expenses took place
	"""
	return [category, amount, description, date]

def load_expenses():
	"""
		This function return print all the expenses in the database
	"""
	# open the expenses.csv file
	with open(filename, "rt") as csv_file:
		# read the data to with csv object reader
		reader = csv.reader(csv_file)
		# read the data in the csv file row by row
		for row in reader:
			# printing the output of the file row by row
			print(row)

def	save_expenses(data):
	"""
		Save expense data to the expenses.csv file
		Parameter:
			Data: The information from the add_expenses function
	"""
	# This is used to check if there is header on the file
	file_exists = os.path.isfile(filename) and os.stat(filename).st_size > 0
	# the header of the expenses.csv file
	header = ["Category", "Amount", "Description", "Date"]
	# open the expenses.csv file for writing
	with open(filename, mode="a", newline="") as csv_file:
		# calling the csv writer object
		writer = csv.writer(csv_file)
		# check if the file contain header, if yes, skip this line of code
		if not file_exists:
			# writing the header to the expenses.csv if no header is present
			writer.writerow(header)
		# Save the data into the expenses data
		writer.writerow(data)

def	get_total_expenses(filename):
	"""
		This function is to add all the expenses list together and return the sum
	"""
	# Initailzing the sum value to 0
	total_expenses = 0
	#open the expenses.csv to reader the amount of each expense
	with open(filename, "rt") as file:
		# move to the next line not checking the header
		next(file)
		# read the expenses.csv
		reader = csv.reader(file)
		# getting the information on the expenses list row by row
		for row in reader:
			# retrieving the amount in each row of the expenses.csv list
			amount = float(row[AMOUNT_INDEX])
			# adding the amount to sum
			total_expenses += amount
		#return the sum for the user to see it
		return total_expenses

def	get_category_summary(filename):
	"""
		This function return a dictionary for the category and total spending
	"""
	# create a dictionary to store the category and total spending
	category_total = {}
	# open the expenses.csv file
	with open(filename, "rt") as expenses:
		# move to the next line. 
		next(expenses)
		# reading the csv file
		reader = csv.reader(expenses)
		# looking at each list row by row
		for row in reader:
			# getting the catergory in each row
			category = row[CATEGORY_INDEX]
			# getting the amount also from each row
			amount = float(row[AMOUNT_INDEX])
			# if the catergory is in the dictionary
			if category in category_total:
				# add amount to the category
				category_total[category] += amount
			# if the catergory not in the dictionary, add it to the dictionary
			else:
				# add the new category to the dictionary
				category_total[category] = amount
		# return the dictionary 
		return category_total

			
	
def check_budget_alerts(category_totals, budget_limits):
	"""
		Compares spending with budget limits and prints alerts
		Parameters:
			Category_totals: A dictionary for the summary of category
			Budget_limits: A dictionary for the budget set by the user
	"""
	# looping through the category_total dictionary
	for category, total_amount in category_totals.items():
		# Getting the limit for a category
		limit = budget_limits.get(category, None)
		# if the limit is None. i.e category budget limit has not be set
		if limit is None:
			print(f"No budget set for this {category}")
		# if the spending is greater than the limit
		elif total_amount > limit:
			print(f"❌ ALERT: {category} spending exceeded budget!"
		 f"Spent {total_amount}, limit was {limit}.")
		# if the spending is less than the limit
		else:
			print(f"✅ {category} spending is within budget."
		 f"Spent {total_amount}, limit is {limit}.")

def set_budget_limit(dict,category, amount):
	# dictionary that is used to set the budget for each expenses category
	dict[category] = amount
	return dict


def	main():
	"""
	This is the main function that combine all the fuctions together. This function 
	continue to run until the user type 6 to quit the program
	"""
		
	print("Welcome to the Expenses Tracker Application!!!")	
	
	while True:
		print("""
		1. Add new expenses / budget limit
		2. View category expenses / budget
		3. View the total spending
		4. View expenses list
		5. View category budget alert
		6. Quit\n""")
		try:
			action = int(input("Choose an option: "))
		except ValueError:
			print("Invalid input. Please enter a number 1-6")
			continue
		if action == 6:
			print("Program exit. Goodbye")
			break
		
		if action == 1:
			print("\n1. Add new expenses\n2. Set budget limit")
			try:
				action_2 = int(input("Chose an option: "))
			except ValueError:
				print("Invalid option.")
				continue
			if action_2 == 1:
				# category, save with title case and remove trailing spaces
				category = input("Expenses Category: ").title().strip()
				# amount and save it as a float datatypes
				try:
					amount = float(input("Amount: "))
				except ValueError:
					print("Invalid amount")
					continue
				# description and save to lowercase
				description = input("Description: ").lower()
				# Date
				date = input("Date (YYYY-MM-DD): ")
				# calling the add_expenses and save to data
				data = add_expense(category, amount, description, date)

				print("\nConfirm the expenses you entered")
				print(f"Catergory: {category}, Amount: {amount}, Description: {description}, Date: {date}")
				# Asking the user either to save it or not and also making the value to be title case
				# and removing any trailing spaces
				save_action = input("\nDid you want to save the expenses? (Yes or No): ").title().strip()
				if save_action == "Yes":
					#calling the save_expenses function
					save_expenses(data)
					print("\nExpense Saved")
				elif save_action == "No":
					print("\nNot Saved")
				# invalid command entered
				else:
					print("\nInvalid option")
			# Add a budget limit to a category
			elif action_2 == 2:
				print("\nAdd a budget limit to the expenses")
				# category, save with title case and remove trailing spaces	
				category = input("Category: ").title().strip()
				# amount and save it as a float datatypes
				try:
					amount = float(input("Budget Limit: "))
				except ValueError:
					print("Invalid amount")
					continue
				# calling the set_budget_limit and add it to the dictionary
				set_budget_limit(budget_limit,category, amount)
				print("\nBudget limit set!")
			else:
				print("Invalid option")
		# View catergory expenses / budget
		elif action == 2:
			print("1. View category breakdown\n2. View budget category limit")
			try:
				action_2 = int(input("\nChoose an option: "))
			except ValueError:
				print("Invalid option")
				continue
			if action_2 == 1:
				category_total = get_category_summary(filename)
				print(category_total)
			elif action_2 == 2:
				print(budget_limit)
			else:
				print("Invalid option")
		# View the total spending
		elif action == 3:
			total_expenses = get_total_expenses(filename)			
			print(f"The total expenses is {total_expenses:.2f}")
		# View the expenses list
		elif action == 4:
			load_expenses()
		# Check the alert for all the category	
		elif action == 5:
			category_total = get_category_summary(filename)
			check_budget_alerts(category_total, budget_limit)
			
		else:
			print("Invalid option")
	# 	print("Program Exit. Goodbye")
	

if __name__ == "__main__":
	main()