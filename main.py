#1
categories = {
    "food": 0.09,
    "electronics": 0.19,
    "books": 0.05
}

def calc_price(product_type, price):
    if product_type in categories:
        tax_rate = categories[product_type]
        total_price = price + (price * tax_rate)
        print(total_price)
    else:
        print("Unknown product type")
        return None

print("Ex1: ")
calc_price("food", 100)
calc_price("electronics", 200)
calc_price("clothing", 150)
print("\n")


#2
commands = {
    "start": lambda: print("Starting..."),
    "stop": lambda: print("Stopping..."),
    "restart": lambda: print("Restarting...")
}

def handle_command(cmd):
    action = commands.get(cmd)
    if action:
        action()  # call the stored function
    else:
        print("Unknown command")

print("Ex2: ")
handle_command("start")
handle_command("pause")
print("\n")

#3
def filter_and_sort(numbers):
    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n)
    return sorted(result, reverse = True)

print("Ex3: ")
print(filter_and_sort([5, 3, 8, 6, 2, 7, 4, 1]))

#4
def is_palindrome(word):
    word = word.lower()
    is_palindrome = word == word[::-1]
    print("Este palindrom" if is_palindrome else "Nu este palindrom")

is_palindrome("Radar")
is_palindrome("Copac")

#5
def remove_duplicates(numbers):
    result = set(numbers)
    print(result)

print("Ex5: ")
remove_duplicates([1, 2, 2, 3, 4, 4, 5, 1])

#6
def sum_of_digits(number):
    number = str(number)
    total = 0
    for digit in number:
        total += int(digit)

    print("Suma cifrelor este:", total)

print("Ex6: ")
sum_of_digits(123)

#list comprehension 
number = 123
number_str = str(number)
res = [print(x) for x in number_str]
print(res)
