import csv #Imports the csv library 

with open('c:/Users/jessi/OneDrive/Documents/University/Year 1/CMP111/Project/Project Submission/Plaintext_Database.csv') as readfile: #Opens the database file as a readfile 
    line = readfile.readline().rstrip('\n') #Reads the first line of the file
    print('{:<15}  {:<15}  {:<15} {:<15} \n'.format(*line.split(',')))#Prints the read line with spacing and splits the line at the comma
    

    while line: #While there is a line
      line = readfile.readline().rstrip('\n') #Reads the next line of the file 
      if line: #If line isn't empty 
       items = line.split(',') #Splits each line at the comma
       print('{:<15}  {:<15}  {:<15} {:<15}'.format(*items))#Prints items with spacing

