#Write a program to perform the following operations on a List: 1. Create an empty list 2. A list with elements 3. Use * operator 4. Reverse a list
empty_list = []
print(f"1. Empty list: {empty_list}")
my_list = [10,20,"hello", True, 30.5]
print(f"2. List with elements: {my_list}")
repeated_list = [1,2]*3
print(f"3. List repeated using * operator: {repeated_list}")
list_to_reverse_1 = [1,2,3,4,5]
list_to_reverse_1.reverse()
print(f"4. Reversed list (using reverse() method): {list_to_reverse_1}")
list_to_reverse_2 = ['a', 'b', 'c', 'd']
reversed_list_slice = list_to_reverse_2[::-1]
print(f"4. Reversed list (using slicing): {reversed_list_slice}")
#Write a Python program to count the number of strings where the string length is two or more, and the first and last characters are the same from a given list of strings.
def count_matching_words(words):
    count = 0
    for word in words:
        if len(word) >= 2 and word[0] == word[-1]:
            count += 1
    return count
word_list1 = ['aba', 'xyz', 'level', 'madam', 'a', 'racecar']
result1 = count_matching_words(word_list1)
print(f"Number of matching words in {word_list1}: {result1}")

word_list2 = ['hello', 'world', 'python', 'ana', 'data', 'mom']
result2 = count_matching_words(word_list2)
print(f"Number of matching words in {word_list2}: {result2}")

word_list3 = ['aa', 'b', 'cc', 'd']
result3 = count_matching_words(word_list3)
print(f"Number of matching words in {word_list3}: {result3}")
#Write a Python program to find the sum and average of the list. The average of the list is defined as the sum of the elements divided by the number of the elements. Also, find the largest and the smallest number in the list.
def analyze_list(numbers):
    if not numbers:
        return None, None, None, None
    total_sum = sum(numbers)
    average = total_sum / len(numbers)
    largest = max(numbers)
    smallest = min(numbers)
    return total_sum, average, largest, smallest
my_list = [10,5,20,15,8,25,3]
list_sum, list_average, list_largest, list_smallest = analyze_list(my_list)
if list_sum is not None:
    print(f"The list: {my_list}")
    print(f"Sum of the list: {list_sum}")
    print(f"Average of the list: {list_average}")
    print(f"Largest number of the list: {list_largest}")
    print(f"Smallest number of the list: {list_smallest}")
else:
    print("The list is empty.")
empty_list = []
list_sum, list_average, list_largest, list_smallest = analyze_list(empty_list)
if list_sum is not None:
    print(f"The list: {empty_list}")
    print(f"Sum of the list: {list_sum}")
    print(f"Average of the list: {list_average}")
    print(f"Largest number of the list: {list_largest}")
    print(f"Smallest number of the list: {list_smallest}")
else:
    print("\nThe empty list is correcty handled.")