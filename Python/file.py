with open("file.txt","r+") as fp:
    print(fp.read())
    fp.seek(0)
    print(fp.readline())
    fp.seek(0)
    print(fp.readlines())
    fp.write("\nHi this is the new line")
    fp.seek(0)
    print(fp.readlines())
