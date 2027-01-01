#String
# str1 = "This is a damn string. \nholyy shittt." 
# print(str1)
# str2 = "Hola amigo \t kaise ho thik ho?"
# print(str2)
# print(str1 + str2)

str1 = "Kemon"
len1 = len(str1)
print(len1)
str2 = "acho"
len2 = len(str2)
print(len2)
final_str = str1 + " " + str2 
print(final_str)
print(len(final_str))
print(str1[3])
print(str1[1:4])
print(final_str[6:])
# length ka backward counting bhi karsakte hai jaise -5 -4 -3 -2 -1 

str3 = "i from class 12 , and i am studyingg pythonn from computer"
str3 = (str3.capitalize())
print(str3.endswith("ter"))
print(str3.endswith("hem"))
print(str3.capitalize())
print(str3)
print(str3.replace("n" , "z"))
print(str3.replace("pythonn" ,"html" ))
print(str3.find ("a"))
print(str3.find("q"))
print(str3.find("from"))
print(str3.count("find"))
print(str3.count("a"))
print(str3.count("q"))

# Conditional statements

# light = "pink"

# if(light == "red"):
#     print("stop")
# elif(light == "green"):
#     print("go")
# elif(light == "yellow"):
#     print("wait")    
# else:
#     print("light is brokenn")

# age = 1
# if(age >= 18):
#     print("canvote")
# else:
#     print("Sorry")

marks = int(input("Enter student marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
else:
    grade = "FAIL"
print("Grade:", grade)

age = int(input("Enter ur age: "))

if age >= 18:
    if age >= 80:
        print("cannotdrive")
    else:
        print("candrive")
else:
    print("Cannot drive")

    
