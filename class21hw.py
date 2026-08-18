marks = [78, 92, 55, 88, 63, 74, 100, 45, 67, 82]

print('Number of Students', len(marks))

total = 0                 
for mark in marks:        
    total += mark          

average = total / len(marks)
smallest = min(marks)
largest = max(marks)

print("Total:", total)
print("Average:", round(average, 2))
print("Smallest:", smallest)
print("Largest:", largest)