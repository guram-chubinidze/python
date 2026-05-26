# #1 გაქვთ ონლაინ მაღაზია, როდესაც მომხმარებელი შემოდის პროგრამის გაშვებისას უნდა
# გამოუჩნდეს მენიუ მაგალითად: “გამარჯობა” თქვენ იმყოფებით მაღაზია SpaceX-ში, პროდუქტები:
# რაკეტა - 15000$, ხომალდი - 25000$, ჩაფხუტი - 5000$ და ა.შ. მომხმარებელს უნდა ჰკითხოთ
# რომელი ნივთები უნდა და დაუთვალოთ რა დაუჯდება ჯამურად, თუ დაგეთანხმებათ უნდა მიჰყიდოთ
# ნივთები თუ უარს იტყვის შეთავაზებაზე უნდა დაასრულოთ მუშაობა.

## My Products
from datetime import date
import random


print("\n------------------------- 1 ----------------------------")
products = [
    {"name": "ალუბალი", "price": 9.45,"weight": 0.5},
    {"name": "ალუჩა", "price": 20, "weight": 0.09},       
    {"name": "ბალი", "price": 24, "weight": 0.2},
    {"name": "მოცვი", "price": 13.90, "weight": 0.125}, 
    {"name": "ფორთოხალი", "price": 7.9, "weight": 1.0}]

## Calculate Weight ##
def calculate_weight(choice,kg):   
    total = {"weight":kg,"count":1}
    productWeight = products[choice - 1]["weight"]
    total["count"] = kg // productWeight
    rest = kg % productWeight

    if rest > 0:
     total["count"] +=1

    total["weight"] = total["count"]*productWeight 
    return total

## Calculate Total Price ##
def calculate_total(choice, countProduct):   
    total = 0
    product = products[choice - 1]
    total += product["price"] * countProduct
    return total

## Write Menu Items ##
def writeMenuItems():
    i = 0
    for product in products:
        i+=1
        print(f"{i}) = {product['name']} - {product['weight']} კგ - {product['price']} GEL")

## Confirmation
def confirmBuy(ans):
   if ans == "Yes" or ans == "yes" or ans == "y" or ans =="Y" or ans == "1":
       print(f"მადლობა შეძენისთვის!")
       #exit()
   else:
      print("Buy!")
      #exit()  

## 1. Start Program
print(f"გამარჯობა, თქვენ იმყოფებით მაღაზია SpaceX-ში")
## 2. Show Menu 
print(f"პროდუქტები:")
## 3. Write Menu Items
writeMenuItems()
## 4. Chooce Product
print(f"რომელი ნივთი გინდათ? (მაგ: 1,2)")
## 5. Input Product Code
choice = int(input())
## 6. Chooce Weight
print(f"აირჩიეთ რაოდენობა კგ:")
## 7. Input Product Weight
kg = int(input())
## 8. Calculate Weight
productData = calculate_weight(choice,kg)
count = int(productData["count"])
weight = float(productData["weight"])
productName = products[choice-1]['name']
## 9. Calculate Price
total = calculate_total(choice,count)
## 10. Show Choices
print(f"თქვენ აირჩიეთ {productName}, {count} შეფუთვა, {weight:.2f} კგ, ჯამი: {total:.2f} GEL")
## 11. confirm
print("გსურთ ყიდვა? (yes/no)")
## 12. Input Confirm
confirmBuy(input())


#
# #2 While loop და FOR LOOP-ის გამოყენებით დაწერეთ ციკლი, რომელიც დაბეჭდავისას, გვერდით
# დაუწერს რიცხვს ლუწია თუ კენტი 20-მდე. (დაწერეთ ორივე ვარიანტი)
print("\n------------------------- 2.1 ----------------------------")
def detectOddEven(num):
   return  "ლუწი" if num % 2 == 0 else "კენტი"

i = 0
while i < 20:
  
   if i == 0: 
      i+=1    
      continue  
   oe = detectOddEven(i)
   print(f"{i} - {oe}")
   i+=1
print("\n------------------------- 2.2 ----------------------------")
for i in range(1,20):
   oe = detectOddEven(i)
   print(f"{i} - {oe}")
# #3 გამოითვალეთ თითოეული სტუდენტის საშუალო არითმეტიკული ქულა და დააბრუნეთ მისთვის
# შესაფერისი ნიშანი:
# Students = {
# “Ana”: [89,66,12,75,11],
# “Giorgi”: [67,72,90,91,55],
# “Levant”: [49,36,88,98,34],
# “Veronika”: [99,88,32,65,99],
# “Nika”: [77,81,41,73,99]
# }
# Print(students)
print("\n------------------------- 3 ----------------------------")
Students = {
"Ana": [89,66,12,75,11],
"Giorgi": [67,72,90,91,55],
"Levant": [49,36,88,98,34],
"Veronika": [99,88,32,65,99],
"Nika": [77,81,41,73,99]
}
## Average Points ##
def averagePoints(points):
   count = len(points)
   sun = sum(points)
   return sun/count

## Show Students Average Points ##
def showStudentsAverage(students):
   newStudents = {}
   for student in students:
      newStudents[student] = f"{averagePoints(students[student]):.2f}"
   return newStudents

result = showStudentsAverage(Students)
print(result) 
      
# #4 დაწერეთ ციკლი, რომელიც მოითხოვს მომხმარებლისგან ასაკის შეყვანას, თუ შეყვანილი
# მონაცემი არ იქნება რიცხვური ტიპის, მაშინ ციკლი დატრიალდეს და თავიდან კითხოს, სხვაგვარად
# დაუანგარიშოს დაბადების თარიღი.
print("\n------------------------- 4 ----------------------------")
inputAge = input("შეიყვანეთ თქვენი ასაკი: ")
isAdult = None
v1 = None
v2 = None
customerAge = None
todayDate = date.today().year

while not inputAge.isnumeric():
   print("გთხოვთ შეიყვანოთ კორექტული ტიპის მონაცემი")   
   if isAdult is None:
      checkAdult =input("პროგრამის გასაგრძელებლად დაადასტურეთ რომ ხართ სრულწლოვანი: (y/n)")
      if checkAdult.lower() == "y":
         v1 = input("რომელ წელს გახდით სრულწლოვანი?")
         isAdult = True
      elif checkAdult.lower() == "n":
         v2 = input("რომელ წელს გახდებით სრულწლოვანი?")
         isAdult = False
      else:
         isAdult = None
         print("გთხოვთ შეიყვანოთ კორექტული ტიპის მონაცემი")         
   if v1 is not None:
         if v1.isnumeric():
          customerAge = todayDate - (int(v1)-18)
          print(f"გილოცავთ თქვენ ხართ {customerAge} წლის!")
          break
         else: 
            isAdult = None
   elif v2 is not None:
         if v2.isnumeric():
          customerAge = todayDate - (int(v2)-18)
          print(f"თქვენ ხართ არასრულწლოვანი, თქვენ {customerAge} წლის გახდებით!")
          break
         else:
            isAdult = None
    
   inputAge = input("შეიყვანეთ თქვენი ასაკი: ")
  
# #5 While ციკლის მეშვეობით დაითვალეთ მოცემული მასივის:
# mylist = range(100)
# *მეორე ხარისხი
# *მესამე ხარისხი
print("\n------------------------- 5 ----------------------------")
mylist = range(100)

## Sum mylist values (square/cube)
def myrange(myNumber,po):
   e = 0
   f = 0
   count = 0
   while e in myNumber:   
      f = e
      f **= po
      count += f
      e+=1
   return count  
 
res2 = myrange(mylist,2)
res3 = myrange(mylist,3)

print(f"mylist მეორე ხარისხის რიცხვთა ჯამი არის {res2}, მესამე ხარისხის რიცხვტა ჯამი არის {res3}")

# #6 FOR ციკლის/ციკლების გამოყენებით შექმენი გამრავლების ტაბულა და ტერმინალში გამოიტანე
# მსგავსი ფორმატით:
# 1 2 3 4 5 6 7 8 9 10
# 2 4 6 8 10 12 14 16 18 20
# 3 6 9 12 15 18 21 24 27 30
# 4 8 12 16 20 24 28 32 36 40
# 5 10 15 20 25 30 35 40 45 50
# 6 12 18 24 30 36 42 48 54 60
# 7 14 21 28 35 42 49 56 63 70
# 8 16 24 32 40 48 56 64 72 80
# 9 18 27 36 45 54 63 72 81 90
# 10 20 30 40 50 60 70 80 90 100
print("\n------------------------- 6 ----------------------------")
frStr = ""
for i in range(1,11):
    frStr = ""    
    for e in range(1,11):
        e = e*i
        space = " "
        if len(str(e)) < 2:
           space = "  "
        else:
            space = " "   
        frStr += str(e)+space
    print(frStr)
# #7 გააანალიზე კოდის ფრაგმენტი და შემდეგ გაასწორე შეცდომები, ასევე დაწერე ახსნა:
# numbers = ["1", "2", "3", "4"]
# total = 0

# for n in numbers:
# total += n
# print("Total:", total)
print("\n------------------------- 7 ----------------------------")
numbers = ["1", "2", "3", "4"]
total = 0

for n in numbers:
 total += int(n) # აქ სტრინგი მოდიოდა
print("Total:", total)

# #8 გამოიყენე FOR ციკლი რომელიც მიწვდება data ყველა ელემენტს და დაწერე შემდეგი ლოგიკა, თუ
# ელემენტი არის სტრინგი და შეიცავს მხოლოდ რიცხვს გადააქციე რიცხვად და შეინახე total-ში, თუ
# რიცხვია პირდაპირ შეინახე total-ში, თუ სხვა ტიპის მონაცემთა ტიპია გამოტოვე. ბოლოს დაბეჭდე
# სრული ჯამი.

# data = [“5”, 0, "3", True, "", 2, "x", False]
# total = 0
print("\n------------------------- 8 ----------------------------")
data = ["5", 0, "3", True, "", 2, "x", False]
total = 0

for i in data:
    if isinstance(i,int):
        total += i
    elif  i.isdigit():
        total += int(i)
    # else:
    #     continue     აქ რომელი სჯობს?

print(f"სრული ჯამი = {total}")   
# #9 დაწერეთ FOR LOOP სადაც მიწვდებით მონაცემებს, თუ მნიშვნელობა არის სტრინგი და შეიცავს
# მხოლოდ რიცხვს გამოიყენე კასტინგი და შეინახე, თუ ინთეჯერია შეინახე პირდაპირ, თუ ბულიენია
# გადააქციე და შეინახე (მხოლოდ True) სხვა ყველა ტიპის მონაცემი გამოტოვე.

# transactions = {
# “გიო”: "100",
# “ნიკა”: 50,
# “აკაკი”: "30a",
# “ლევანი”: 0,
# “ანა”: "70",
# “მარი”: True
# }
# total = 0
print("\n------------------------- 9 ----------------------------")
transactions = {
"გიო": "100",
"ნიკა": 50,
"აკაკი": "30a",
"ლევანი": 0,
"ანა": "70",
"მარი": True
}
total = 0
for transaction in transactions:
    val = transactions[transaction]
    if isinstance(val,str):
        if val.isdigit():
            total += int(val)            
    elif isinstance(val,int):
            total += val 
    elif isinstance(val,bool) & val:
            total += int(val)  

print(f"ჯამი არის: {total}")     
# #10 შექმენი პროგრამა (თამაში) სადაც მომხმარებელი შეძლებს გამოიცნოს შენი ჩაწერილი რიცხვი,
# მომხმარებელი წერს ციფრებს და ცდილობს გამოიცნოს შენი რიცხვი, დიაპაზონი 0-დან 51-მდე, თუ
# მომხმარებელმა ჩაწერა ამ დიაპაზონს გარეთ უნდა გამოუტანო შეტყობინება რომ “რიცხვი სცდება
# არეალს”, თუ ჩაწერა “exit” გამორთე თამაში, უნდა დაუთვალო მცდელობების რაოდენობა და
# გამოიტანო შეტყობინება: “გილოცავ გამოიცანი XX რიცხვი, მცდელობა: XX”
print("\n------------------------- 10 ----------------------------")
## 1. თამაშის დაწყება
rNum = random.randint(0, 51) 
atts = 0
tAnsw = False

## Check Input Value ##
def checkInput(inputVal):
    # თამაშის დასასრული
    if inputVal == "exit":
        exit()
    # პასუხი
    intInputVal = int(inputVal)
    if  intInputVal > 51 or intInputVal < 0:
        return False
    return True

## Check Answer
def checkAnswer(ans):
    if int(ans) == rNum:
        return True
    return False

## Help Game
def helpGame(ans):
    if int(ans) < rNum:
        return "სცადე უფრო მაღალი რიცხვი!"
    else:
        return "სცადე უფრო დაბალი რიცხვი!"    

## 2. მისალმება
print(f"გამარჯობა, ითამაშე გამოცნობანა\nთამაშის მიზანია გამოიცნო პროგრამის ჩაფიქრებული რიცხვი")
## 3. გამოიცანი რიცხვი 0 დან 51-მდე
print(f"გამოიცანი რიცხვი 0 დან 51-მდე")
## 4. ჩაწერე რიცხვი
inputVal = input()

while not tAnsw:
 ## 5. Input ის შემოწმება
 if not checkInput(inputVal):
    print(f"რიცხვი სცდება არეალს")
 else:
    ## 6. მცდელობების დამატება
    atts += 1     
 ## 7. პასუხის შემოწმება
 tAnsw = checkAnswer(inputVal)
 if tAnsw:
    print(f"გილოცავ გამოიცანი {rNum} რიცხვი, მცდელობა: {atts}")
    break
 hint = helpGame(inputVal)
 print(f"{hint} მცდელობა {atts}")  
 ## დაბრუნება 6. კითხვა
 inputVal = input()