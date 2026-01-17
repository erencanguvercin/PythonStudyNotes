import module

#result = help(module)

#result = help(module.func)

result = module.number
result = module.numbers
result = module.person["name"]
result = module.person["age"]
module.func("Selamlar")

p = module.Person()
p.speak()
print(result)

# import sys
# sys.path  ==> Modüllerin hangi dosya dizininde olduğu bulunur. Python ile gelen build-in mdoüllerin yolunu bulabilirsin Lib klasörü içerisinde. Kendi modülünü de o dosya konumuna atarsan çalıştığın dosya içerisinde taşımak zorunda kalmazsın. (Tercih meselesi). C dili ile yazılan başka bazı modülleri Lib klasöründe bulamayabilirsiniz.

# Lib klasöründe bulunamayan modülleri sys modülünü import ettikten sonra sys.builtin_module_names ile hangi modüllerin olduğu bilgisini alabilirsiniz.