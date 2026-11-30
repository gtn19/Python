import matplotlib.pyplot as plt

def f(x):
    return x ** 2

def calc_x(xmin, xmax, n):
    table = []
    for i in range(n):
        table.append(xmax / n * i)
    return table

def calc_y(list_x):
    image = []
    for x in list_x:
        image.append(f(x))
    return image

plt.plot(calc_x(0, 10, 100), calc_y(calc_x(0, 10, 100)))
plt.grid()
plt.show()