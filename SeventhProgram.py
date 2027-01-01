# f = open("demo.txt" , "r")
# data = f.read()
# data = f.read(10)
# line1 = f.readline()
# line2 = f.readline()
# print(line1)
# print(line2)
# print(data)
# f = open("demo.txt" , "a")
# f.write("\nhola amigo kaise ho thike?")
# f.close()

# f = open("demo.txt" , "r")
# print(f.read())
# f.close()

# f = open("demo.txt" , "w+")
# print(f.read())
# f.write("bairan")
# f = open("demo.txt" , "r")
# print(f.read())
# f.close()

# with open ("demo.txt" , "r") as f:
#     data = f.read()
#     print(data)

# with open ("demo.txt", "w") as f:
#     f.write("Yogankshaaa")


# import os

# os.remove("sample.txt")


def check_for_word():
    word = "xlearning"

    with open("demo.txt", "r") as f:
        data = f.read()

    if (word in data):
        print("Found")
    else:
        print("not found")


def check_for_word():
    word = "learning"
    data = True
    line_no = 1

    with open("demo.txt", "r") as f:
        while data: 
            data = f.readline()

            if word in data:
                print(line_no)
                return

            line_no += 1

    return -1

check_for_word()