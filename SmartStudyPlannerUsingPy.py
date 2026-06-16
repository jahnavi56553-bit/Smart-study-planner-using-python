subjects = []
priorities = []

n = int(input("Enter number of subjects: "))

for i in range(n):
    subject = input(f"Enter subject {i+1}: ")
    priority = int(input("Priority (3=High, 2=Medium, 1=Low): "))

    subjects.append(subject)
    priorities.append(priority)

total_hours = float(input("Enter available study hours per day: "))

# Calculate total priority
priority_sum = sum(priorities)

print("\n------ SMART STUDY PLAN ------")

for i in range(n):
    allocated_time = (priorities[i] / priority_sum) * total_hours
    print(f"{subjects[i]} : {allocated_time:.2f} hours")

print("\nStudy Plan Generated Successfully!")