# #1 დაწერეთ პირობა, რომელიც გაარკვევს შემოტანილი ასო არის თანხმოვანი თუ ხმოვანი
# მაგალითი:
# შემოიტანე სიმბოლო: ბ "ბ" თანხმოვანია
# =====================
# შემოიტანე სიმბოლო: ი "ი" ხმოვანია
# =====================
import random

## Detect Georgian Characters 
def checkGeo(str):
  geoLang = ["\u10A0","\u10FF"]
  if str >=geoLang[0] and str <=geoLang[1]: return True
  else: return False

print("\n------------------------- 1 ----------------------------")
print("ხმოვანია თუ თანხმოვანი? ")

vowels = ["ა","ი","ე","ო","უ"]
mystr = ""
strGame = True
while strGame:  
  str = input("შემოიტანე სიმბოლო (exit - დასრულება): ")
  if str == "exit":
    strGame = False
    break
  elif not checkGeo(str):
     print(f"შეიყვანე მხოლოდ დასაშვები სიმბოლოები! ") 
     continue   
  elif len(str) > 1:
    print(f"შეიყვანე მხოლოდ 1 სიმბოლო!")   
    continue        
  elif str in vowels:
    mystr = "ხმოვანია"          
  else:
    mystr = "თანხმოვანია" 
  
  print(f'"{str}" {mystr}') 

# #2 დაწერე პირობა რომელიც for ციკლის გამოყენებით გამოიტანს რიცხვებს 10-დან 0-მდე
print("\n------------------------- 2 ----------------------------")
print("for ციკლის გამოყენებით 10 დან 0 მდე რიცხვები")
for i in range(-10,0):
    print(i*(-1))
# #3 დაწერეთ ციკლი რომელიც დაბეჭდავს ლისტში მყოფ უდიდეს 3 რიცხვს და მათ ინდექსებს
# import random
# lst = [random.randint(1,20) for _ in range(10)] # ქმნის და ინახავს random მონაცემებს [1,4,2,3,6,5]
# print(lst)
# მაგალითი:
# [3, 14, 4, 1, 2, 11, 12, 18, 7, 18]
# მონაცემი 1: 18
# მონაცემი 2: 18
# მონაცემი 3: 14
print("\n------------------------- 3 ----------------------------")
print("ლისტში მყოფი 3(მინიმუმ 3) უდიდესი რიცხვი")
lst = [random.randint(1,20) for _ in range(10)]
numsCopy = lst.copy()
res = {}
minValue = min(numsCopy)
## 3 Max Vals
i = 0
while i < 3:       
    maxValues = max(numsCopy)
    maxIdx = numsCopy.index(maxValues)
    numsCopy[maxIdx] = minValue-1
    res[maxIdx] = maxValues   
    i+=1
## If Max Vals Equal
last_val= list(res.values())[-1]
while last_val in numsCopy: 
        maxIdx = numsCopy.index(last_val)
        numsCopy[maxIdx] = minValue-1
        res[maxIdx] = last_val  
print(lst)         
print(res)
# #4 დაწერეთ ციკლი რომელიც დაბეჭდავს ოთხუთხედს “#” (ასეთს) მოცემული სიმაღლისა და სიგანის
# მიხედვით
# მაგალითი:
# width=5
# height=2
# # # # # #
# # # # # #
print("\n------------------------- 4.1 ----------------------------")
print("width=5,height=2 # სიმბოლოები ")
width = 5
height = 2
for i in range(height):
    myStr = "# "*width
    print(myStr)    
# -------------
# width=2
# height=5
# # #
# # #
# # #
# # #
# # #
print("\n------------------------- 4.2 ----------------------------")
print("width=2,height=5 # სიმბოლოები ")
width = 2
height = 5
for i in range(height):
    myStr = "# "*width
    print(myStr)    
# #5 მომხმარებელს შემოყავს ორი რიცხვი x & y შექმენით ფუნქცია, რომელიც მიიღებს ამ ორ
# პარამეტრს და დაბეჭდავს ყველა არითმეტიკულ ოპერაციას
# მაგალითი:
# 5 + 2 = 7
# 5 - 2 = 3
# 5 * 2 = 10
# 5 / 2 = 2.5
# 5 // 2 = 2
# 5 % 2 = 1
print("\n------------------------- 5 ----------------------------")
print("x & y ყველა არითმეტიკული ოპერაცია")
def ArOperations(x,y):
    ops = {"plus":"+","minus":"-","mul":"*","div":"/","fdiv":"//","mod":"%"}
    for key,value in ops.items():
        res = eval(f"{x} {value} {y}")
        print(f"{x} {value} {y} = {res}")

ArOperations(5,2)      

# #6 გადააქციეთ დავალება #4 ფუნქციად,
# რომელსაც ექნება 2 პარამეტრი სიმაღლე, სიგანე
print("\n------------------------- 6 ----------------------------")
print("width = 5, height = 5, # გამოტანა")
def printStr(height,width):
    for _ in range(height):
        myStr = "# "*width
        print(myStr)
printStr(5,5)
# #7 დაწერეთ ფუნქცია, რომელიც მიიღებს 2 პარამეტრს:
# სტრიქონს და სიმბოლოს ფუნქციამ უნდა დაითვალოს თუ რამდენჯერ გვხვდება სიმბოლო სტიქონში.
# მაგალითი:
# in_str("John and Jane Doe", "J")
# >>> Character "J" in given string: 2 times
print("\n------------------------- 7 ----------------------------")
print("შეიყვანეთ სტრიქონი და სიმბოლო, ფუნქცია  დაითვლის თუ რამდენჯერ გვხვდება სიმბოლო სტიქონში, exit - დასრულება")
# myStr = "John and Jane Doe"
# sb = "J"
strGame = True
## In String ##  
def in_str(myStr,sb,count=0): 
    res = myStr.find(sb)  
    if res >= 0:
        count+=1  
        return in_str(myStr[res+1:],sb,count)
    return count  

while strGame:
 myStr = input("შეიყვანეთ სტრიქონი: ")

 if myStr == "exit":
    strGame = False
    break
 else:
    sb = input("შეიყვანეთ სიმბოლო: ")
    if sb == "exit":
     strGame = False
     break
    else:  
     if not myStr.isascii():
      print(f"შეიყვანეთ დასაშვები მონაცემები სტრიქონში! ")
      continue
     elif not sb.isascii():
      print(f"შეიყვანეთ დასაშვები მონაცემები სიმბოლოში! ")
      continue
     else:
      total = in_str(myStr,sb)

     print(f'Character "{sb}"  in given string: {total} times')

# #8 დაწერეთ ფუნქცია რომელიც დაითვლის სიტყვების რაოდენობას წინადადებაში.
# მაგალითი:
# wc("რამდენიმე სიტყვა რომლის დათვლასაც ვაპირებთ")
# >>> სიტყვების რაოდენობა წინადადებაში შეადგენს 5-ს.
print("\n------------------------- 8 ----------------------------")
print("ჩაწერეთ წინადადება რომ დავითვალოთ რამდენი სიტყვაა, exit - გამოსვლა")
import string
strGame = True
def count_words(myStr): 
    myStrS = myStr.strip()
    #allPun = ["'",'"',"!","?",".",",",";",":","...","-","_","„","“","[","]","{","}"]
    myNewStr = ""
    for s in myStrS:
       if s not in string.punctuation:
          myNewStr += s
    res = myNewStr.split() 
    print(res)
    count = 0
    for i in res:      
       if i.isalnum():
          count +=1
       else:
          print(i)   
    return count  

while strGame:
   myStr = input("ჩაწერეთ წინადადება: ")
   if myStr == "exit":
     strGame = False
     break
   else:
    total = count_words(myStr)

    print(f'სიტყვების რაოდენობა "{myStr}" წინადადებაში შეადგენს: {total} ს')

# #9 შექმენი თამაში hangman სიტყვის გამოცნობა...
# კომპიუტერი ირჩევს “შემთხვევით” სიტყვას და მომხმარებელს აქვს 10 ცდა სიტყვის გამოსაცნობად,
# მომხმარებელს აქვს ასოების ჩაწერის უფლება და ასევე სიტყვის ჩაწერის უფლება სრულად, თუ
# სიტყვას 10 ცდაში გამოიცნობს გამოიტანოს “გილოცავ” თუ ვერ გამოიტანოს “თქვენ დამარცხდით”
# თამაშის გამორთვა “exit”
print("\n------------------------- 9 ----------------------------")
print("თამაში hangman სიტყვის გამოცნობა")
# 1.
from faker import Faker
fake = Faker('ka_GE') # Georgian locale

# 2.
#startGame = True
ranWord = fake.last_name()
hint = "#"*len(ranWord)
steps = 0
maxSteps = 10

## Check Hint
def checkHint(sym):  
      global hint 
      newText = ""
      if sym in ranWord:      
       for idx,i in enumerate(ranWord):
           if i == sym:
               newText += sym
           else:
               newText += hint[idx]  
      hint = newText         

## Check Answer ##
def checkAnsw(sym):   
   global steps
   global hint   
   message = ""
   if len(sym) > 1 and sym == ranWord:
      steps += 1
      message = "გილოცავ"
      hint = ranWord
   elif len(sym) == 1 and not checkGeo(sym):
       message = "შეიყვანეთ მხოლოდ ქართული სიმბოლოები"  
   elif len(sym) == 1 and sym in ranWord:
      steps += 1
      checkHint(sym)
      lenSym = ranWord.count(sym)
      message = f"შენ გამოიცანი {lenSym} სიმბოლო"
   else:
      steps += 1
      message = "ასეთი სიმბოლო(ებ)ი არ მოიძებნა"
   return message  

# 1. 
print(f"თამაში hangman გვარის გამოცნობა, მხოლოდ ქართული სიმბოლოები, exit - თამაშის დასასრული")

while 1:
# 2. Input 
  startGameInput = input("start თამაშის დაწყება, exit თამაშის გამორთვა ")
  if startGameInput == "start":  
# 3. Create ranWord,Hint,steps,maxSteps      
     break
  ## Exit
  elif startGameInput == "exit":  
     print(f"თამაშის დასასრული")   
     break
  else:
     print(f"შეიყვანეთ სწორი მონაცემები!") 

# 4.
while steps < maxSteps:
   
    # hint
    print(hint)
    print(f"მცდელობების რაოდენობა {steps} სულ {maxSteps}")
    inputAnsw = input("ჩაწერეთ ქართული სიმბოლო(ებ)ი: ")
    ## Exit
    if inputAnsw == "exit":  
      print(f"თამაშის დასასრული")   
      break
    msg = checkAnsw(inputAnsw)
    print(f"{msg}") 

if steps == 10:
        print(f"თქვენ დამარცხდით")
# #10 შექმენი პატარა თამაში სადაც მომხმარებელს აქვს ორი არჩევანი “მარჯვენა” ან “მარცხენა”
# პროგრამამ შემთხვევითობის პრინციპით უნდა გაანაწილოს რომელია სწორი “მარჯვენა” თუ
# “მარცხენა”, თუ მომხმარებელი 5 ცდიდან ყველა სწორ მიმართულებას აირჩევს გამოიტანე
# “გამარჯვება” სხვა შემთხვევაში “შენ დამარცხდი”, თამაშის გამორთვა “exit”
print("\n------------------------- 10 ----------------------------")
print("თამაში სადაც მომხმარებელს აქვს ორი არჩევანი “მარჯვენა” ან “მარცხენა”")
import random

my_list = ["left","right"]
attempts = 5 
way = random.choices(my_list, k=attempts)
hint = "#"*attempts
myAttempts = 0
correct = 0
while myAttempts < 5:  
   print(hint)
   inputSym = input(f"აირჩიეთ l - მარცხენა, r -მარჯვენა, exit - თამაშის გამორთვა ")
   if inputSym == "l":       
        if way[myAttempts] == "left":
            correct += 1            
            myAttempts += 1
            hint = "+"*correct+hint[myAttempts:]
        else:
            print("შენ დამარცხდი") 
            print(f"{way}")
            print(hint)  
            break
   elif  inputSym == "r": 
        if way[myAttempts] == "right":
             correct += 1             
             myAttempts += 1
             hint = "+"*correct+hint[myAttempts:]
        else:
            print("შენ დამარცხდი")
            print(f"{way}")
            print(hint)  
            break   
   elif(inputSym == "exit"):
        exit()          
   else:
        print(f"აირჩიე მხოლოდ დასაშვები სიმბოლოები!") 

if myAttempts == 5:
        print(f"გილოცავ,გამარჯვება!")  
        print(hint)  
        print(way)       