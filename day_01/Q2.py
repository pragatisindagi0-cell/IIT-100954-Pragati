numbers = input("enter the numbers seperated by commas:")
num_list = numbers.split(",")
even_count = 0
odd_count = 0
for num in num_list:
    n = int(num.strip())
    if n % 2 ==0:
        even_count +=1
    else:
        odd_count +=1

print("Even numbers count:", even_count)
print("Odd numbers count:", odd_count)