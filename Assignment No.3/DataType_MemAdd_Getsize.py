import sys

No1 = int(input("Enter Integer number :  "))
No2 = float(input("Enter Float number :  "))
No3 = input("Enter String : ")
No4 = bool(input("Enter Boolean number : "))

print("Integer :")
print("Data Type:", type(No1))
print("Memory Address:", id(No1))
print("Size in Bytes:", sys.getsizeof(No1))

print("Float :")
print("Data Type:", type(No2))
print("Memory Address:", id(No2))
print("Size in Bytes:", sys.getsizeof(No2))

print("String :")
print("Data Type:", type(No3))
print("Memory Address:", id(No3))
print("Size in Bytes:", sys.getsizeof(No3))

print("Boolean :")
print("Data Type:", type(No4))
print("Memory Address:", id(No4))
print("Size in Bytes:", sys.getsizeof(No4))