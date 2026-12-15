students = int(input("How many students? "))

total = 0
highest = 0

for i in range(students):
    score = float(input(f"Enter score {i + 1}: "))
    total += score

    if score > highest:
        highest = score

average = total / students

print(f"Total: {total}")
print(f"Average: {average:.2f}")
print(f"Highest score: {highest}")