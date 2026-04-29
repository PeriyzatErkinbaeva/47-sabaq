#------------------------Igzamindegimaselelerdi ameliy koriw-------------------------------
#------------------------------------DICT(Key-Value)---------------------------------------
#Uliwmaliq Strukturasi
'''
a = {'Ati':'Jalgas', 'Jasi': '13'}
print (a['Jasi'])
print (a['Ati'])
'''
#1dict.items() listtegi barliq key ham valuelerdi tuple korinisine aylandiradi
'''
student = {'Ati':'Ali','Jasi': 24, 'Kursi': 3}
for key, value in student.items():
    print('{key}: {value}')

'''



#2dict.keys() bul metod tek gilitlerdi shigaradi
'''student = {'Ati':'Ali','Jasi': 24, 'Kursi': 3}
print(student.keys())'''
#3dict.value() bul metdo tek manislerin shigaradi
# student = {'Ati':'Ali','Jasi': 24, 'Kursi': 3}
# print(student.values())
#4dict.get() gilit boyinsha manisin shigaradi
'''student = {'Ati':'Ali','Jasi': 24, 'Kursi': 3}
print(student.get('Ati'))
print(student.get('Jasi'))'''
#5dict.pop() beriligen giltti listten oshirip onin manisin shigaradi
'''student = {'Ati':'Ali','Jasi': 24, 'Kursi': 3}
jasi = student.pop('Jasi')
print(jasi)
print(student)'''
#dict.update() basqa bir listtegi magliwmatlardi bir qilip jamleydi
'''student = {'Ati':'Ali','Jasi': 24, 'Kursi': 3}
student.update({'Tuwilgan_jeri':'Tashkent','Manzili': 'Chilonzor'})
print(student)'''
#dict.clear() listti tazalaydi
'''student = {'Ati':'Ali','Jasi': 24, 'Kursi': 3}
student.clear()
print(student)'''
#dict.copy() kopiyasin jaratadi
'''student = {'Ati':'Ali','Jasi': 24, 'Kursi': 3}
student = student.copy()
print(student)'''
#set.defuld() eger key bolmasa oni defuld qilip qabillaydi
'''student = {'Ati':'Ali','Jasi': 24, '': 3}
jasi = student.setdefault('Kursi', 6)
print(student)'''


#COPY:CTRL+C Paste:CTRL+V WIN+D



#10
#Fibonachi izbe izligi boyinsha sanlardi qosiw
'''def fibonachi_generatori(n):
    a,b = 0,1
    for _ in range(n):
        yield a
        a, b = b, a+b
n = 20
print(f'Fibonachi izbe izligi ({n} dana):{list(fibonachi_generatori(n))}')''' 
#Testti qarama qarsi oqip beretugun cod
'''a = input('Qalegen soz jazin')
print(a[::-1])'''


#definition - aniqlastiriw
'''len(),range(),max(),min(),sum()'''
#return - qaytariw
'''def Azamat(start,stop):
  summa=0
  for i in range(start,stop+1):
    summa+=i
  return summa
Azamat(1,5)

def azamat_2():
  start = int(input('start = '))
  stop = int(input('stop = '))
  summa  = 0
  for i in range(start,stop+1):
    summa+=i
  return summa
print(azamat_2())
'''

'''a = 'Hello,my name is Rasul'
print(a)
print(a)
'''
'''def Maftuna(start,stop):
  summa = 0
  for i in range(start,stop+1):
    summa+=i
  return summa


print(Maftuna(start=1,stop=10))

print(Maftuna(9,10))'''

'''
a = 'hello'
print(len(a))
'''
#1
'''def sum_range(start,end):
  summa = 0
  if start>end:
    for i in range(end,start+1):
      summa+=i
  else:
    for i in range(start,end+1):
      summa+=i
  return summa
'''
# a = int(input('start = '))
# b = int(input('stop = '))
'''
print(sum_range(a,b))'''

#второй способ
'''def sum_range_2(start,end):
  if start>end:
    start,end=end,start
  summa=0
  for i in range(start,end+1):
    summa+=i
  return summa'''
'''print(sum_range_2(a,b))'''

#2
'''def fact(a):
  factorial = 1
  for i in range(1,a+1):
    factorial*=i
  return factorial

user = int(input('a = '))'''
'''print(fact(user))
print(fact())'''

'''numbers = [1,2,3,4,5,9,10,1]
summa = 0
for i in numbers:
  summa+=i
print(summa)



'''

# sanlar  = [87,95,47,10,65,3,1,9,4,40]
# # max
# ulkensan = max(sanlar)
# print(ulkensan)