my_list = [1, 2, 3, 4, 5]
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

my_list.insert(1, 15)

my_list.extend([50, 60, 70])

my_list.pop(12)

my_list.sort()

for i, num in enumerate(my_list):
    if num == 30:
        print(i)
print("Full List: ", my_list)