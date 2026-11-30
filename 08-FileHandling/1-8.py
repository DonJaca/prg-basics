def f(name):
    with open(name,'r') as file:
        content = file.read()
    return content

file = f('pets.txt')
split_fiile = file.split()
print(split_fiile)


print(len(split_fiile))