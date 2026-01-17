


website = "http://www.sadikturan.com"
course = "Python Kursu: Baştan Sona Python Programlama Rehberiniz (40 saat)"

# 1. 'course' karakter dizisinde kaç karakter bulunmaktadır?
result1 = len(course)
print(result1)

# 2. 'website' içinden www karakterlerini alın.
result2 = website[7:10]
print(result2)

result3 = website[-3:]
print(result3)

result4 = course[:15]
result5 = course[-15:]

print(result4+" ------------- "+result5)
print(str(len(result4))+" "+str(len(result5)))

result6 = course[-1::-1]
print(result6)

name, surname, age, job = "Bora","Yılmaz", 32, "mühendis"

result7 = f'Benim adım {name} {surname}, Yaşım {age} ve mesleğim {job}.'
print(result7)

word = "Hello world"
wordList = list(word)
wordList[word.find('w')]='W'
changedWord = "".join(wordList)
print(changedWord)

print('abc'*3)