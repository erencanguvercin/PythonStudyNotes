# Identity Operator: is

x = y = [1,2,3]
z = [1,2,3]

print(x==y)
print(x==z)
print(x is y)
print(x is z)

x = [1,2,3]
y = [2,4]

# x listesinin 2. indeksindeki elemanı sil (del operator)
del x[2]
y[1] = 1
y.reverse()

print(x==y)
print(x is y)
print(x is not y)


# Membership Operator: in

x = ['apple','banana']
print('banana' in x)
print('ban' in x)

name = 'Eren Can'
print('Ca' in name)
print('der' not in name)