try:
    s = input("Enter a string: ")
    f = open("file.txt","w")
    f.write(s)
    f.close()

    f = open("file.txt","r")
    data = f.read()
    print("Contents of the file:")
    print(data)

except FileNotFoundError:
    print("file not found")
except IOError:
    print("file handling error")
finally:
    print("Program executed")