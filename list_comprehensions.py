numbers = []
for x in range(10):
    numbers.append(x)
print(numbers)
    
    
numbers = [x for x in range(10)]
print(numbers)

square_numbers = [x**2 for x in range(10)]
print(square_numbers)

square_numbers_mod3= [x**2 for x in range(10) if x%3==0]
print(square_numbers_mod3)

myList = [x for x in "Hello"]
print(myList)

years = [1983,1999,2008,1956,1986]

ages = [2025-x for x in years]
print(ages)

results = [x if x%2==0 else "TEK" for x in range(1,10)]
print(results)

results = [(x,y,z) for x in range(1,10) for y in range(1,10) for z in range(1,10)]
print(results)