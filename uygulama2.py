




website = "http://www.sadikturan.com"
course = "Python Kursu: Baştan Sona Python Programlama Rehberiniz (40 saat)"

word=" Hello World "
print(len(word))
print(word.strip())
print(len(word.strip()))

changedWebsite = ''.join(website.split(".")[1])
print(changedWebsite)
print(course.lower())
print(website.count('a'))
print(website.startswith("www") and website.endswith(".com"))
print(website.find(".com"))
print(course.isalnum())
word = "Contents".center(50,"*")
word = "Contents".ljust(50,"*")
word = "Contents".rjust(50,"*")
print(word)
result = course.replace(" ","-")
print(result)
result = "Hello World".replace("World","There")
print(result)
print(course.split(" "))