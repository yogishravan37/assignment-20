import threading

def EvenList(data):
    total = 0

    for i in data:
        if i % 2 == 0:
            total = total + i

    print("Sum of Even Elements =", total)


def OddList(data):
    total = 0

    for i in data:
        if i % 2 != 0:
            total = total + i

    print("Sum of Odd Elements =", total)


n = int(input("Enter number of elements: "))

data = []

for i in range(n):
    data.append(int(input("Enter element: ")))

t1 = threading.Thread(target=EvenList, args=(data,), name="EvenList")
t2 = threading.Thread(target=OddList, args=(data,), name="OddList")

t1.start()
t2.start()

t1.join()
t2.join()