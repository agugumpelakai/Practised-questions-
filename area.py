def fibonacci(n):
    series = []
    a, b = 0, 1

    for i in range(n):
        series.append(a)
        a, b = b, a + b

    return series

terms = int(input("Enter the number of terms: "))
print(fibonacci(terms))