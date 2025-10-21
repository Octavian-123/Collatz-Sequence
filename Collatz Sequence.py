n = int(input("Please enter a number: "))

nlist = []

nlist.append(n)

while (n != 1):
    if (n % 2) == 0:

        n = n / 2

        nlist.append(n)

    else:
        n = n * 3 + 1

        nlist.append(n)

print(nlist)
