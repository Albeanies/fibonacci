def say_hello(n):
    if n==0:
        return
    print("hello Albi")

    say_hello(n-1)

say_hello(5)

