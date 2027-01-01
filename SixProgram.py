# def calc_avg(a, b, c=1):
#     sum = a+b+c
#     avg = sum/3
#     print(avg)
#     return(avg)

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# # c = int(input("Enter third number: "))
# calc_avg(a,b,)
# # YAHA C KA DEAFULT VALUE SET 1 HAI WE CAN SET C VALUE 

# print("I am ", end=" ")
# print("Hardik Agarwal")

cities = ["KOL", "rajasthan", "Delhi", "Mumbai"]
heroes = ["Ironman", "Batman", "Thor", "Hulk"]

def print_len(lists):
    print(len(lists))

# print_len(cities)
# print_len(heroes)

def print_lists(lists):
    for item in lists:
        print (item ,end =" " )
    
print_lists(heroes)
print()

def cal_fact(n):
    fact = 1 
    for i in range (1, n+1):
        fact *=i 
        print(fact)
    
cal_fact(int(input("Enter no: ")))

def converter(usd_val):
    inr_val = usd_val * 91
    print(usd_val, "USD=", inr_val, "INR")

converter(5)