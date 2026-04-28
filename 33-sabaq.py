#* Tcikllar For while breake continue ishindegi ameller


# Fordin strukturasi
# Elementleri in terabelli
# Toliq amelge asirilgan cod
# range funkciyasi
'''for i in range (5):                                                                 #* RANGE DEGENIMIZ AYTILG'AN SOZDI NESHE MARTE QAYTALAW
    print ('i din manisi:',i)
qonaqlar = ['Gayrat','Azamat','Ersultan','Ali']
for i in qonaqlar:
    print('Salem', i)
    print ('xosh' , i)

#*For cikkline misallar -----------------------------------------------------------------
sanlar = list(range(1,11))
for san in sanlar:
    print(f'{san} nin kvadrati {san ** 2} ge ten')
#*-----------------------------------WHILE------------------------------------------------------
#* Toliq strukturasi:
#*While shart:
#* amelge asirilgan cod 
parol = ''
while parol != '123456':
    parol = input('Paroldi jazin:')
print('parol duris')

urinislar = 0
duris_parol = '12345'
while urinislar < 3:
    parol = input('Paroldi jazin?')
    if parol == duris_parol:
        print('paroldi taptiniz')
        break
    urinislar +=1
else:
    print('Siz 3 marte qate parol kirittiniz')
#*------------------------------------------------------------------------------------------------
summa = 0
for i in range(1,10):
    san = int(input(f'{i + 0}-san jazin'))    
    summa += san
    print('qosindisi:' , summa)
#*-----------------------------------------------------------------------------------------------
avtolar = ['bmw','audi','mers','volvo','hundai']

for avto in avtolar:
    if avto.lower() == 'bmw':
        print(avto.upper())
    else:
        print(avto.capitalize())

for i in range (1,10):
    if i == 5:
        print('5 sani tabildi')
        break
    print(i)'''





'''input('San jazin:')
for i in range (5):                                                                
 
for i in San_jazin:
    print('1,2,3,4,5', i)'''
    

#*----------------------------------------------------------Uyge tapsirma !---------------------------------------------


'''while True:
    soz = input("Soz jazin: ")
    if soz == "Stop":
       break
    print("Soz qate, qayta urinin")'''









#*-------------------------------------------------------New lesson-------Project---------------------------------------

'''for i in range (5):
    num = int(input("San jazin:"))
    if num % 2 == 0:
        print("Jup san:",num)'''


#*------------------------------------------------------Second project--------------------------------------------------
'''for a in range(1,21):
    if a % 19 == 0:
        continue
    print(a)'''



#*------------------------------------------------------third project----------------------------------------------------
'''while True:
    num = int(input("San jazin:"))
    if num == 0:
       print("Bul toqtatiwshi belgi")
       break
    elif num > 0:
        print("Plus san")
    else:
        print("Minus san")      '''





#*-------------------------------------------------Practis----------------------------------------------------------------
#*----Number one----

'''for i in range(1,31):

    if i % 2==0 and i % 3 == 0:

        print(i)

    elif i % 5 == 0:
        continue
    else:
        print('Apiwayi san:' ,i)'''

#*----Number two----
'''import time

login = "AXV"
parol = "12345"

urinislar = 0
while urinislar <3:
    l = input ("login:")
    p = input ("parol:")

    if l == login and p == parol:
        print("Xosh keldiniz!")
        exit()

    elif l != login:
        print("Login qate. Login:AXV")

    elif p != parol:
        print("Parol qate parol juda ansat")

    urinislar += 1
    
    print("Sizde qate urinis 30 sekund kutin")

    for i in range(30,0,-1):
        print(f"\rQalgan waqit: {i} sekund", end="")

        time.sleep(1)

    print()'''

#*---------------------------------------------homework---------------------------------------------

'''for i in range (1,51):
    print(i)
    if i % 3 == 0:
        print("Bul san 3 ke bolinedi",i)t'''




#*------------------------------------------------ 35-sabaq ----------------------------------------
#*----------------------------------------------- Jamlengen sikllar --------------------------------

'''for i in range(1,6):
    for j in range(1,6):
        print(i*j,end=" ")
    print()

#*--------------------------------------------------------------------------------------------------

for i in range(1,6):
    for j in range(i):
        print("*",end="")

        print()

#*--------------------------------------------------------------------------------------------------

for i in range(3):
    print("Sirtqi sikl baslandi")

    for j in range(2):
        print("    👆Ishki sikl baslandi")
    print("Sirtqi sikl juwmaqlandi ")

#*---------------------------------------------------------------------------------------------------

for i in range(3):
    for j in range(2):
        print("Hello")

i = 0,1,2

#*--------------------------------------------------------------------------------------------------

for i in range(1,4):
    print(i)

#*----------------------------------------------------------------------------------------------

for i in range(1,4):
    for j in range(1,4):
        print(i,j)'''

#*--------------------------------------------------------------------------------------------------

'''duris_san = 7

basqish_sani = int(input("Neshe basqish bolsin"))

for basqish in range(1, basqish_sani + 1): #3 basqish bar degeni
    print(f"\n{basqish}-basqish baslandi")

    for urinis in range(1,3): #harbir basqishta 2 urinis bar
        san = int(input(f"{urinis} "))

        if san == duris_san:
            print("Tawdiniz.")

            break
        else:
            print("Qate")

    else:
        #tawaalmadin kiyingi basqishqa otiw
        continue

    break #taba almasa oyin juwmaqlanadi
else:
    print("Game over!")'''




#*-----------------------------  1-Uy jumisi  -------------------------------------------------------


'''for i in range(1,5):
        print(i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i,i)'''


#*----------------------------  2-Uy jumisi  --------------------------------------------------------


'''duris_san = 10

dareje = int(input("Qansha basqish bolsin:"))

for basqish in range(1, dareje + 1): #3 basqish bar degeni
    print(f"\n{basqish}-Basqish baslandi")

    for urinis in range(1,3): #harbir basqishta 2 urinis bar
        san = int(input(f"{urinis} "))

        if san == duris_san:
            print("Duris.")

            break
        else:
            print("Qate")

    else:
        #tawaalmadin kiyingi basqishqa otiw
        continue

    break #taba almasa oyin juwmaqlanadi
else:
    print("Utildin'z!")'''


#*---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


#*================================MASSIVLER==============================

#*=================================Listler================================


'''
==============================MAGLIWMAT TURLERI==========================


int             1,23,4,5,6,1000,764646,46549846516,654654646846346

str             kdjfgd,sdjbkdfjbg,jg,dnfb

float           1.65,445.6

bool            True,False
'''

# a = 545

# b = 1.56

# c = True

# d = "Hello"



#-------------------------------MASSIVLERGE MISAL:------------------------


# A = [1.5,545,"Hello",True]

# print(A)

# Miyweler = ["Alma","Anar","Almurt","Shabdal",98]

# print(Miyweler[3])

# print(Miyweler[-1])



#===========================MASSIV FUNKCYALARI=======================


'''Append

Extend

Remove

Len

Copy

Reverse

Sort

Count

Index

Clear

Pop

Insert 



#====================================Misallar==========================================


#APPEND

Sanlar = [1,2,3,4,5,6]

Sanlar.append(17)

print(Sanlar)



#Insert

sanlar = [1,2,3]

sanlar.insert(1,100)

print(sanlar)



#Remove

sanlar = [1,2,3,2]

sanlar.remove(2)

print(sanlar)



#POP

sanlar = [1,2,3]

sanlar.pop(3)

print(sanlar)


#Clear

sanlar = [1,2,3,4,5,6,7]

sanlar.clear()

print(sanlar)


#Index

sanlar = [10,20,30]

print(sanlar.index(30))



#Count

sanlar = [1,2,2,3,2,4]

print(sanlar.count(4))



#sort

haripler = [1,9,4,6,7,3,5,1]

sanlar = ['a','i','b','c','d']

sanlar.sort()

print(sanlar)



#reverse

sanlar = [1,'j',9]

sanlar.reverse()

print(sanlar)



#Copy

a = [1,2,3,4,5]

b = a.copy()

print(b)



#Copy ushin misal


a = [1,2,3]

b = a.copy()

b.append(4)

print(a)

print(b)


#2-Misal------------------------------------------------------------


a = [1,2,3]

b = a

b.append(4)

print(a)
print(b)


#Extend


a = [1,2]
b = [3,4]

a.extend(b)

print(a)


#Len

sanlar = [1,2,3,4,5,6]

print(len(sanlar))'''




#*------------------------------------------  Tapsirma  ------------------------------------------------------

'''magazin = []

while True:
    print("1. Zat qosiw")
    print("2. Zatti oshiriw")
    print("3. Hamme zatti koriw")
    print("4. Izlew")
    print("5. Toqtatiw")

    tanlaw = input("Saylan:" )


    if tanlaw == '1':
        ati = input("Qospaqshi bolgan zattin atin jazin: ")
        magazin.append(ati)
        print("Qosildi")

    elif tanlaw == '2':
        ati = input("Oshirmekshi bolgan zattin atin jazin")
        if ati == magazin:
         magazin.remove(ati)
         print("Oshirildi")                                              pitpedi

        else:
           ("Tawilmadi")

    elif tanlaw == '3':
        print("Magazindegi zatlar")
        for i in'''










#*-------------------------------------------------------  Ameliy tapsirmalar  ----------------------------------------------------------------------





'''a = [10,20,30,40,50]
a.pop(0)
a.pop(-1)
print(a)

a = [10,20,30,40,50]
a.reverse()
print(a)'''




'''num = int(input("San jazin"))
if num  ==0:
       print("2 ge bolinetugin sanlar")
else:
    print(num)'''











'''sanlar = [1,20,3,40,5,60,7,80,9,100]
sanlar.insert(0,'a')
sanlar.insert(3,'b')
sanlar.insert(6,'c')
sanlar.insert(9,'d')
sanlar.insert(12,'e')
sanlar.insert(15,'f')
print(sanlar)




sanlar = [10,20,30,40,50]
terisqaray = sanlar[::-1]
harip = ["e,d,c,b,a"]
duzetiw2 = sorted(harip)
duzetiw = sorted(sanlar)
sanlar.extend(harip)

print(f"Duzetiw: {duzetiw}"f"\nTerisqaray: {terisqaray}"f"\nHaripler: {harip}"f"\nDuzetiw: {duzetiw2}"f"\nBarligi: {sanlar}")'''






