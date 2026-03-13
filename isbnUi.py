"""
This script serves as a user interface for requesting
book titles from isbnMicro.py using text files.
"""

import os
import time

input_file = "isbn_request.txt"
output_file = "isbn_response.txt"

def request_book_title(isbn):
	with open(input_file, "w", encoding="utf-8") as file:
		file.write(isbn)
	print(f"Request sent for ISBN: {isbn}")

	while True:
		if os.path.exists(output_file) and os.path.getsize(output_file) > 0:
			time.sleep(1)
			with open(output_file, "r+", encoding="utf-8") as file:
				response = file.read().strip()
				file.seek(0)
				file.truncate()
			return response
		time.sleep(1)

if __name__ == "__main__":
	while True:
		print("Select an action:")
		print("1. Request a book title by ISBN")
		print("2. Quit")

		user_choice = input("Enter your choice (1 or 2): ")

		if user_choice == "1":
			requested_isbn = input("Enter an ISBN-10 or ISBN-13: ").strip()
			time.sleep(1)
			result = request_book_title(requested_isbn)
			print(f"Response from microservice: {result}")
		elif user_choice == "2":
			print("Exiting script.")
			break
		else:
			print("Invalid choice. Please enter 1 or 2.")
