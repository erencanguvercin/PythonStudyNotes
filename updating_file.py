# Okuma modunda açıldı ama sonradan güncelleme yapılacağı için + eklendi. Yani hem okuma hem yazma modu


# with open("newFile.txt","r+",encoding="utf-8") as file:
#     print(file.read())
#     print(file.tell())

# with open("newFile.txt","r+",encoding="utf-8") as file:
#     file.seek(52)
#     print(file.write("\nDeneme"))
# with open("newFile.txt","r+",encoding="utf-8") as file:
#     print(file.read())
    

# Sayfa sonunda güncelleme ???????????????????
# Append ekleme moduyla dosya açılınca cursor sayfanın en sonuna gider.


# with open("newFile.txt","a",encoding="utf-8") as file:
#     file.write("\nEmel Turan")
    
    
# Sayfa başında güncelleme ???????????????????

# with open("newFile.txt","r+",encoding="utf-8") as file:
#     content = file.read()
#     content = "Efe Turan\n" + content
#     file.seek(0)
#     file.write(content)
#     print(content)


# Sayfa ortasında güncelleme ???????????????????

with open("newFile.txt","r+",encoding="utf-8") as file:
    list = file.readlines()
    print(list)
    list.insert(1,"Ali Korkmaz\n")
    file.seek(0)
    
    # Bunu yapmak yerine
    # for i in list:
    #     file.write(i)
    
    # Liste şeklinde verdirerek yazdırabiliriz.
    file.writelines(list)