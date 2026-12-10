try:
    f = open("file.txt","r")
    data = f.read()
    print("Contents:",data)
    words = data.split()
    print("Total words in the file:",len(words))
except FileNotFoundError:
    print("file not found")
except IOError:
    print("file handling error")
finally:
    print("Program executed")