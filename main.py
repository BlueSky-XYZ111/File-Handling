#open the file in read mode 

file = open('demo.txt' , 'r')
print("File in read mode -------- \n")
print(file.read())

file.close()

# open the file in write mode 

file_w = open('demo.txt' , 'w')

#write in the file 

file_w.write("File in write mode -------- \n")
file_w.write("11. Python's file handling works seamlessly across Windows ,linux , macOs , ensuring code portability. ")

file_w.close()

# open the file in append mode 

file_a = open('demo.txt' , 'a')

file_a.write("\n File in append mode.")
file_a.write("Scraped data or API responses are often saved in files for later analysis. " )

file_a.close()

# program to count number of lines in this file 
# opening a file

file1 = open("demo.txt" , "r")
counter = 0 

# reading from file 

content = file1.read()

# splitting content into lines and storing them in a list 

coList = content.split("\n")
print(coList)

"""
Special note : other than 0 and boolean false , all other numbers and strings are considered as TRUE . 

"""

for i in coList :
    if i :
        counter += 1

print(f"The no. of lines : {counter}")

# program to append the contents of file in another file 

# entering the file names

firstfile = input("Enter the 1st file name : ")
secondfile = input("Enter the 2nd file name : ")

# opening both files in read only mode to read initial contents 

f1 = open(firstfile , "r")
f2 = open(secondfile , "r")

# printing the contents of the file before appending
print(f"content of the first file before appending - \n {f1.read()}")
print(f"content of the second file before appending - \n {f2.read()}")

f1.close()
f2.close()

# opening first file in append mode and second file in read mode 

f1 = open(firstfile , "a+")
f2 = open(secondfile , "r")

# appending the contents of the secind file into the first file

f1.write(f2.read())

# relocating the cursor of the files to the beginning 
f1.seek(0)
f2.seek(0)

# reading the contents of the files after appending

print(f"content of the first file after appending - \n {f1.read()}")
print(f"content of the second file after appending - \n {f2.read()}")

# closing the files 
f1.close()
f2.close()

