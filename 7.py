print("1. Linear Search")

arr = [10, 20, 30, 40, 50]
target = 30

for i in range(len(arr)):
    if arr[i] == target:
        print("Элемент табылды. Индексі:", i)
        break

print("\n2. Binary Search")

arr = [10, 20, 30, 40, 50]
target = 30

left = 0
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        print("Элемент табылды. Индексі:", mid)
        break
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1


print("\n3. Палиндром тексеру")

word = "level"

if word == word[::-1]:
    print(word, "- бұл палиндром")
else:
    print(word, "- бұл палиндром емес")

print("\n4. Екі санның үлкенін табу")

a = 15
b = 20

if a > b:
    print("Үлкен сан:", a)
else:
    print("Үлкен сан:", b)