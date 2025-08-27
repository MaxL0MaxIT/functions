a, b, c = map(int, input("abc>").split())
name = input("name>")

def math(a, b, c):
    return a+b*c

def end(name):
    print(f"Good bye, {name}!")

result = math(a, b, c)
print(result)

end(name)