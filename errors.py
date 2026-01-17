# error => Hata

#print(a) ==> NameError

#int("1a2") ==> ValueError

#print(10/0) ==> ZeroDivisionError

#print("Denem"e) ==> SyntaxError

# error handling ==> Hata Yönetimi


# try: 
#     x = int(input("x: "))
#     y = int(input("y: "))
#     print(x/y)
# # except ZeroDivisionError:
# #     print("y için 0 değeri girilemez.")
# # except ValueError:
# #     print("x ve y için sayısal değer girmelisiniz.")
# except (ZeroDivisionError,ValueError) as e:
#     print("x ve y için yanlış değerler girildi.")
#     print(e)
# else:
#     print("Her şey yolunda.")

while True:
    try:
        x=int(input("x: "))
        y=int(input("y: "))
        print(x/y)
    #except (ZeroDivisionError,ValueError) as e:
    except Exception as e:
        print("Yanlış bilgi girdiniz: ",e)
    else:
        print("Her şey yolunda.")
        break
    finally:
        print("try except sonlandırıldı.")
        
    # else bloğu except bloğu çalışmazsa çalışır. finally bloğu her halükarda çalışır.
    
    
    
