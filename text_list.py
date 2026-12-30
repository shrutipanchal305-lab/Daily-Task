# 1. Take text input from user
text = input("Enter a sentence: ")

# 2. Count characters
characters = len(text)

# 3. Count words
words = len(text.split())

# 4. Count vowels
vowels = "aeiouAEIOU"
vowel_count = 0

for ch in text:
    if ch in vowels:
        vowel_count += 1

# 5. Display results
print("\n===== TEXT ANALYSIS =====")
print("Total Characters:", characters)
print("Total Words:", words)
print("Total Vowels:", vowel_count)

# 6. Reverse the sentence
reverse_text = text[::-1]
print("Reversed Sentence:", reverse_text)

# 7. Take list input from user
items = input("\nEnter list items separated by commas: ")

# Convert input into list
my_list = items.split(",")

# Remove extra spaces
my_list = [item.strip() for item in my_list]

# 8. Remove duplicates while preserving order
unique_list = []

for item in my_list:
    if item not in unique_list:
        unique_list.append(item)

# 9. Display original and unique list
print("\n===== LIST MANIPULATION =====")
print("Original List:", my_list)
print("List After Removing Duplicates:", unique_list)

