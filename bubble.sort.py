def bubbleSort(array):
    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

numeros = [34, 7, 23, 32, 5, 62, 78, 1, 55, 19, 41, 3, 90, 12, 8]

bubbleSort(numeros)

print("Ordenado:", numeros)
