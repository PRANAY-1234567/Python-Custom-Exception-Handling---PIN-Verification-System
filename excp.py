class SecurityException(Exception):
    pass

try:
    count = 0

    while count < 3:
        pin = int(input("Enter PIN : "))

        if pin != 1234:
            count += 1
        else:
            break

    if count == 3:
        raise SecurityException("Invalid PIN")

    print("Welcome")

except SecurityException as e:
    print("Error :", e)

