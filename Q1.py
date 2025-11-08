# Given an integer n, print numbers from 1 to n where multiples of 3 print "Fizz", multiples of 5 print "Buzz", and multiples of both 3 and 5 print "FizzBuzz" instead of the number.
def fizzBuzz(n):
    for i in range(1, n + 1): 
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


n = int(input("Enter a number "))  
fizzBuzz(n)     
