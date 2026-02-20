# num = int(input("enter a number: "))
# for i in range(num):
#     for j in range(i+1):
#         print(f"{i}={j}" ,end= " ")
#     print()

# num =1 
# for i in range(7):
#     for j in range (i + 1):
#         print(num , end=" ")
#         num +=1
#     print()


num = int(input("enter any number for row:"))
for i in range(num):
    for j in range(num-i-1):
        print(" ", end=" ")
    for j in range (i +1 ):
        print("\u2665",end=" ")
    print()
