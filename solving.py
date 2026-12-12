# take imput element append into the list
# seperate in +ve , -ve and zero numbers , print it
# calculate the cube of +ve number and print it

numbers = []
for i in range(10):
    n = int(input("enter numbers : "))
    numbers.append(n)

print("original list: ", numbers)

select_positive = list(filter(lambda x: x > 0, numbers))
cube_positive = list(map(lambda x: x *  x * x, select_positive))

print("positive numbers: ", select_positive)
print("cube of +ve numbers: ", cube_positive)

select_negative = list(filter(lambda x: x < 0, numbers))
print("-ve numbers: ", select_negative)

select_zero = list(filter(lambda x: x == 0, numbers))
print("zero numbers: ", select_zero)


print("=====================================================================================")

# take ten element input form user and append in the list
# seperate it the even and odd element in different list
# calculate the square the even and odd element in seperate list

numbers = []
for i in range(10):
    n = int(input("enter numbers : "))
    numbers.append(n)

print("original list: ", numbers)

select_even = list(filter(lambda x: x % 2 == 0, numbers))
square_even = list(map(lambda x: x * x, select_even))

print("even numbers: ", select_even)
print("square of even numbers: ", square_even)

select_odd = list(filter(lambda x: x % 2 != 0, numbers))
square_odd = list(map(lambda x: x * x, select_odd))

print("odd numbers: ", select_odd)
print("square of odd numbers: ", square_odd)

print("=====================================================================================")

# take ten element input form user and append in the list
# seperate it the even and odd element in different list
# calculate the square the even and odd element in seperate list

num_list = []

for i in range(10):
    num = int(input("enter a number : "))
    num_list.append(num)

print("original list : " , num_list)

even_list = []
odd_list = []

sqr_even_list = []
sqr_odd_list = []

for el in num_list:
    if el % 2 == 0:
        even_list.append(el)
        sqr_even_list.append(el*el)
    
    else:
        odd_list.append(el)
        sqr_odd_list.append(el*el)

print("even number list : " , even_list)
print("odd number list : " , odd_list)
print("even number square : " , sqr_even_list)
print("odd number square : " , sqr_odd_list)

print("=====================================================================================")

# count the total vowels and consonent in a given sentence
sent = input("Enter a sentence or a paragraph : ")
vowel_count = 0
consonent_count = 0

for ch in sent:
    if ch == "a" or ch == "e" or ch == "i" or ch == "i" or  ch == "u" or ch == "A" or ch == "E" or ch == "I" or  ch == "O" or ch == "U":
        print("vowels : " , ch)
        vowel_count += 1

    else:
        #print("consonent : " , ch)
        consonent_count += 1

print("total vowel in sentence or paragraph : " , vowel_count)
print("total consonent in the sentece or paragraph : " , consonent_count)

print("=====================================================================================")

# count the total vowels and consonent in a given sentence
sent = input("Enter a sentence or a paragraph : ")
vowel_count = 0
consonent_count = 0

for ch in sent:
    if ch in "aeiouAEIOU":
        print("vowels : " , ch)
        vowel_count += 1

    else:
        consonent_count += 1

print("total vowel in sentence or paragraph : " , vowel_count)
print("total consonent in the sentece or paragraph : " , consonent_count)

print("=====================================================================================")