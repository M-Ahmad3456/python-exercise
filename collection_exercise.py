# Part A Strings
#task 1

"""slogan = "   pakistan zindabad   "
clean_slogan = slogan.strip()

print(clean_slogan)
print(clean_slogan.upper())
print(clean_slogan.title())
print(len(slogan), len(clean_slogan))"""

# task 2

"""city = "Bahawalpur"

print(city[:4])
print(city[4:])
print(city[-3:])
print(city[2:6])
print(city[0] + city[-1])"""

# Task 3
"""name = "Ayesha"
age = 21
fee = 4500.5

print(f"{name} ({age}) paid Rs. {fee:.2f}")"""


# Task 4
"""colors = "red,green,blue,white"
color_list = colors.split(",")

print(color_list, len(color_list))
print(" | ".join(color_list))"""


# Task 5
"""phone = "0300-1234567"

print(phone.startswith("03"))
print(phone.find("-"))
print(phone.count("3"))
print(phone[5:].isdigit())
print(phone.isdigit())"""


# Task 6
"""line = "I love Python. Python is easy."

print(line.replace("Python", "Django"))
print("easy" in line)
print("hard" not in line)"""


# part B Lists

# Task 7
"""marks = [78, 92, 65, 88, 54, 92]

print(len(marks))
print(marks[0], marks[-1])
print(marks[1:5])
print(max(marks), min(marks), sum(marks))"""


# Task 8
"""cart = ["bread", "milk"]
cart.append("eggs")
cart.insert(0, "butter")
cart.extend(["jam", "tea"])
cart.remove("milk")
popped_item = cart.pop()

print(popped_item, cart)"""


# Task 9
"""ages = [21, 19, 23, 19, 25, 19]

print(ages.count(19))
print(ages.index(23))
ages.sort()
print(ages)
ages.sort(reverse=True)
print(ages)"""


# Task 10
"""a = ["x", "y"]
b = a
c = a.copy()
b.append("z")

print(a, b, c)"""
# a changed because b = a does not create a new list; both a and b point to the exact same list in memory.

# Task 11
"""sentence = "learn python and build web apps"
words = sentence.split()

print(len(words))
print(words[2])
print(words[-2:])
words.sort()
print(words)"""


# Task 12
"""days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
days[1:3] = ["Holiday"]

print(days, len(days))
days.clear()
print(days)"""


# part C Tuples

# Task 13
"""week = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

print(type(week), len(week))
print(week[-2:])
print(week[:5])"""


# Task 14
"""t1 = ("Lahore")
t2 = ("Lahore",)

print(type(t1), type(t2))
print(len(t1), len(t2))"""


# Task 15
"""record = ("BSCS-12", "Sara", 20, "Multan", "A")
roll, name, *rest = record
print(roll, name, rest)

first, *middle, last = (5, 10, 15, 20)
print(first, middle, last)"""


# Task 16
"""prices = (250, 400, 150)

temp_list = list(prices)
temp_list[1] = 450
prices = tuple(temp_list)
print(prices)

prices += (600,)
print(prices)"""


# Task 17
"""votes = ("A", "B", "A", "C", "A")

print(votes.count("A"))
print(votes.index("C"))
print(votes + ("B", "B"))
print(("Hi",) * 3)"""

# part D Sets

# Task 18
"""rolls = [101, 102, 101, 103, 102, 104]
unique_rolls = set(rolls)

print(len(rolls), len(unique_rolls))
sorted_rolls = list(unique_rolls)
sorted_rolls.sort()
print(sorted_rolls)"""


# Task 19
"""fruits = {"mango", "apple"}

fruits.add("guava")
print(len(fruits))

fruits.add("mango")
print(len(fruits))

fruits.update(["peach", "apple", "plum"])
print(len(fruits))
print("plum" in fruits)"""


# Task 20
"""cities = {"Lahore", "Multan", "Quetta"}
cities.remove("Multan")
cities.discard("Karachi")

print(len(cities))
print("Multan" in cities)"""
# cities.remove("Karachi") will show a KeyError because "Karachi" is not present in the set.

# Task 21
"""cricket = {"Ali", "Sara", "Hamza", "Usman"}
hockey = {"Usman", "Bilal", "Sara"}

print(len(cricket.union(hockey)))
print(len(cricket.intersection(hockey)))
print(len(cricket.difference(hockey)))
print(len(hockey.difference(cricket)))
print(len(cricket.symmetric_difference(hockey)))"""


# Task 22
"""both_games = list(cricket.intersection(hockey))
both_games.sort()
print(both_games)

one_game = list(cricket.symmetric_difference(hockey))
one_game.sort()
print(one_game)"""


# Task 23
"""word = "mississippi"
unique_letters = set(word)

print(len(word), len(unique_letters))
letters_list = list(unique_letters)
letters_list.sort()
print(letters_list)"""


# Task 24
"""a = {}
b = set()

print(type(a), type(b))
b.add(5)
print(b)"""


# Task 25
"""x = {1, 2, 3, 4}
y = {3, 4, 5}
u = x.union(y)

print(len(u), len(x))
x.intersection_update(y)
x_sorted = list(x)
x_sorted.sort()
print(x_sorted)"""

# Part E Dictionaries

# Task 26
"""student = {"name": "Bilal", "city": "Lahore", "semester": 6}

print(student["name"])
print(student.get("city"))
print(student.get("phone"))
print(student.get("phone", "Not given"))"""


# Task 27
"""car = {"brand": "Suzuki", "model": "Alto", "year": 2024}

print(list(car.keys()))
print(list(car.values()))
print(list(car.items()))
print(len(car))"""


# Task 28
"""order = {"item": "Biryani", "plates": 2, "price": 700}

order["plates"] = 3
order["drink"] = "Lassi"
order.update({"price": 1050, "city": "Karachi"})
print(order)"""


# Task 29
"""laptop = {"brand": "HP", "ram": "16GB", "storage": "512GB", "color": "Silver"}

print(laptop.pop("storage"))
print(laptop.popitem())
del laptop["ram"]
print(laptop)"""


# Task 30
"""capitals = {"Punjab": "Lahore", "Sindh": "Karachi", "KPK": "Peshawar"}

print("Sindh" in capitals)
print("Karachi" in capitals)
print("Karachi" in capitals.values())"""


# Task 31
"""bike = {"brand": "Honda", "year": 2022, "year": 2025}
print(bike, len(bike))

person = dict(name="Usman", age=24)
print(person)"""


# Task 32
"""subjects = ("English", "Maths", "Urdu")
marks_sheet = dict.fromkeys(subjects, 0)
marks_sheet["Maths"] = 85

print(marks_sheet)"""


# Task 33
"""settings = {"theme": "dark"}

print(settings.setdefault("theme", "light"))
print(settings.setdefault("font", "Arial"))
print(settings)"""
# "theme" stayed "dark" because setdefault() only inserts the default value if the key does not already exist in the dictionary.


# Task 34
"""course = {"title": "Python", "fee": 5000}
same = course
backup = course.copy()
same["fee"] = 6000

print(course["fee"], same["fee"], backup["fee"])"""


# Task 35
"""school = {
    "class9": {"teacher": "Ms. Hina", "students": 32},
    "class10": {"teacher": "Mr. Asad", "students": 28}
}

print(school["class10"]["teacher"])
school["class9"]["students"] += 2
print(school["class9"])
print(school["class9"]["students"] + school["class10"]["students"])"""


# part F Mixed Challanges

# Task 36
"""result = {"name": "Hamza", "subjects": ["Eng", "Maths", "CS"], "marks": (80, 90, 85)}

print(result["name"].upper())
print(len(result["subjects"]))
print(result["subjects"][1])
total_marks = sum(result["marks"])
print(total_marks)
print(round(total_marks / len(result["marks"]), 2))"""


# Task 37
"""text = "the cat and the dog and the bird"
words = text.split()

print(len(words))
print(len(set(words)))
print(words.count("the"))"""


# Task 38
"""prices = {"rice": 180, "sugar": 160, "oil": 550, "flour": 120}

print(max(prices.values()), min(prices.values()))
items = list(prices.keys())
items.sort()
print(items)"""


# Task 39
"""name = "abdullah"
vowels = list(set(name) & set("aeiou"))
vowels.sort()

print(vowels, len(vowels))"""


# Task 40
"""book = {"Ali": "0300-1111111", "Sara": "0321-2222222"}
book["Bilal"] = "0333-3333333"
book["Ali"] = "0300-9999999"

print(book.get("Zara", "Not found"))
names = list(book.keys())
names.sort()
print(names, len(book))"""


# Task 41
"""word = "python"

print(word[-1] + word[1:-1] + word[0])
print(word[1:])
print("-".join([word] * 3))"""


# Task 42
"""visited = ("Lahore", "Multan", "Lahore", "Quetta", "Multan")

print(len(visited))
print(len(set(visited)))
print(visited.count("Lahore"))
print(dict.fromkeys(visited, True))"""