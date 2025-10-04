# write file using with()funtions
with open('Codingal.txt', 'w') as file:
    file.write("Hi im Angela! im 11yrs old")
file.close()
#split the file into words
with open('Codingal.txt', 'r') as file:
    data = file.readlines()
    print("Word in this file are .....")
    for line in data:
        print (word)
file.close()