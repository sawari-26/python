import csv
with open("C:\\Users\\sawar\\Downloads\\git\\python\\cafe.csv", newline='') as file:
    data = csv.reader(file, delimiter=',')
    for row in data:
        print(''.join(row))