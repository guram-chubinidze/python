# 1. შეინახეთ ცვლადებში ცვლადების ტიპები მათი მნიშვნელობების ნაცვლად
# var1 = 1
# var2 = -1
# var3 = True
# print(var1, var2, var3)
from datetime import date


var1 = 1
var2 = -1
var3 = True
print("\n------------------------- 1 ----------------------------")
print(type(var1), type(var2), type(var3))

# 2. შეცვალეთ ცვლადების ტიპები (type casting-ის მეშვეობით)
# var4 =False # გადაიყვანეთ Float -ში
# var5 =3 # გადაიყვანეთ Float -ში
# var6 = {"key":"value", "key1":"value", "key3":"value"} # გადაიყვანეთ list -ში
# print(var4, var5, var6)

var4 = False
var5 = 3
var6 = {"key": "value", "key1": "value", "key3": "value"}
print("\n------------------------- 2 ----------------------------")
print(type(float(var4)), type(float(var5)), type(list(var6)))
# 3. შექმენით შესაფერისი ტიპის ცვლადები მონაცემებისთვის.
# group:
# name: Python2023
# count: 35
# male: 22
# female: 13
# students: Student1, Student2, Student3, Student4, Student5
# ages: 24,33,15,45,42
group = {
    "name": "Python2023",
    "count": 35,
    "male": 22,
    "female": 13,
    "students": ("Student1", "Student2", "Student3", "Student4", "Student5"),
    "ages": [24, 33, 15, 45, 42]
}
print("\n------------------------- 3 ----------------------------")
print(group)    
# 4. დააფორმატეთ სტრიქონი და გამოითვალეთ თქვენი ასაკი
# birth_year = 1970 # ჩაწერეთ წელი
# name = ‘სახელი’ # ჩაწერეთ სახელი
# surname = ‘გვარი’ # ჩაწერე გვარი
# current_year = ‘2025’
# # უნდა მიიღოთ შემდეგი წინადადება - მე ‘სახელი’ ‘გვარი’ დავიბადე ‘ამ წელს’ შესაბამისად ვარ
# ‘ამდენი წლის’
birth_year = 1984
name = 'გურამ' 
surname = 'ჩუბინიძე'
current_year = date.today().year
my_years = current_year - birth_year
print("\n------------------------- 4 ----------------------------")
print(f"მე {name} {surname} დავიბადე {birth_year} წელს შესაბამისად ვარ {my_years} წლის")

# 5. გამოითვალეთ მომხრეთა და მოწინააღმდეგეთა პროცენტი და აჩვენეთ ორივე.
# (შეეცადეთ დაამრგვალოთ პროცენტები მეასედებამდე)
# მაგალითი:
# YES: 1234 = 34.80%
# NO: 2312 = 65.20%
# Yes = 119
# No = 82
Yes = 119
No = 82
total = Yes + No
yes_percent = (Yes / total) * 100
no_percent = (No / total) * 100
print("\n------------------------- 5 ----------------------------")
print(f"YES: {Yes} = {yes_percent:.2f}%")
print(f"NO: {No} = {no_percent:.2f}%")

# 6. გადაიყვანეთ 3670 წამი საათებად და წუთებად
# seconds = 3670
# დაბეჭდეთ: "X საათი Y წუთი Z წამი"
seconds = 3670
hours = seconds // 3600
minutes = (seconds % 3600) // 60
seconds = seconds % 60
print(f"{hours} საათი {minutes} წუთი {seconds} წამი")
# 7. გამოიტანეთ სტრიქონის პირველი და ბოლო ასო
# text = "Python"
text = "Python"
print("\n------------------------- 7 ----------------------------")
print(f"პირველი ასო: {text[0]}, ბოლო ასო: {text[-1]}")
# 8. გამოითვალეთ სასწავლო საგნის შეფასების პროცენტული წილი
# math = 45
# total = 60
# დაბეჭდეთ: "პროცენტი: XX%"
print("\n------------------------- 8 ----------------------------")
math = 45
total = 60
percentage = (math / total) * 100
print(f"პროცენტი: {percentage:.2f}%")
# 9. გამოითვალეთ ასაკი მომავალ წელს
# birth_year = 2000
# current_year = 2025
# დაბეჭდეთ ფორმატში:
# “მომავალ წელს შენ იქნები XX წლის”
print("\n------------------------- 9 ----------------------------")
birth_year = 1984
current_year = date.today().year
age_next_year = (current_year - birth_year) + 1
print(f"მომავალ წელს შენ იქნები {age_next_year} წლის")
# 10. 350 წუთი რამდენი საათია და რამდენი წუთი დარჩება გამოიტანეთ
# minutes = 350
# მაგალითი: “X საათი და XX წუთი”
print("\n------------------------- 10 ----------------------------")
minutes = 350
hours = minutes // 60
remaining_minutes = minutes % 60
print(f"{hours} საათი და {remaining_minutes} წუთი")