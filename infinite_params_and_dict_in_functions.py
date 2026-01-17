def add(*params):
    return sum(params)

print(add(10,20,30))
print(add(10,20))
print(add(10,20,30,40))

def displayUser(**args):
    for k,v in args.items():
        print(f"Key: {k}, Value: {v}")
        
# info={"name":"Eren","surname":"Can"}
# info2={"name":"Filiz","surname":"Can","phoneNumber":"123123123"}
# displayUser(info)
# displayUser(info2)


#DİKKAT: Yukarıdaki şekilde yazınca TypeError veriyor.

displayUser(name="Eren",surname="Can")
displayUser(name="Filiz",surname="Can",phone="123123")

# args: arguments, kwargs: key word arguments
def myFunc(a,b,*args,**kwargs):
    print(a)
    print(b)
    print(args)
    print(kwargs)
    
myFunc(1,2,3,65,00,70,58,key1="Eren",key2="Baba",key3="Sivas")
