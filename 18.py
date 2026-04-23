# Writing to file
file = open("18.txt", "w")
file.write("Hello World\n")
file.close()

# Appending to file
file = open("18.txt", "a")
file.write("This is appended text\n")
file.close()