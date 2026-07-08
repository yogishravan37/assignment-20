import threading

def Small(s):
    count = 0

    for ch in s:
        if ch.islower():
            count += 1

    print("Thread ID:", threading.get_ident())
    print("Thread Name:", threading.current_thread().name)
    print("Lowercase letters =", count)
    print()


def Capital(s):
    count = 0

    for ch in s:
        if ch.isupper():
            count += 1

    print("Thread ID:", threading.get_ident())
    print("Thread Name:", threading.current_thread().name)
    print("Uppercase letters =", count)
    print()


def Digits(s):
    count = 0

    for ch in s:
        if ch.isdigit():
            count += 1

    print("Thread ID:", threading.get_ident())
    print("Thread Name:", threading.current_thread().name)
    print("Digits =", count)
    print()


string = input("Enter a string: ")

t1 = threading.Thread(target=Small, args=(string,), name="Small")
t2 = threading.Thread(target=Capital, args=(string,), name="Capital")
t3 = threading.Thread(target=Digits, args=(string,), name="Digits")

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()