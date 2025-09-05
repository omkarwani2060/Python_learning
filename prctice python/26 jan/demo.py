
# Ask the user to input numbers separated by spaces
numbers = input("Enter numbers separated by spaces: ")

# Convert the input string into a list of integers
number_list = [int(num) for num in numbers.split()]

# Find the largest number in the list
largest_number = max(number_list)

# Print the largest number
print("The largest number is:", largest_number)



