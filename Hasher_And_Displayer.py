import csv #Imports the csv library 
import hashlib #Imports the hash library
import pandas as pd #Imports the pandas library and allows you to use pd to call it 

df = pd.read_csv('c:/Users/jessi/OneDrive/Documents/University/Year 1/CMP111/Project/Project Submission/Plaintext_Database.csv', encoding ='windows-1252')
#Opens the database as a read file and tells it what encoding is being used
 
def is_hashed(password):
   return len(password) == 64 and all(c in '0123456789abcdef' for c in password.lower()) #
#Checks to make sure the password is not hashed if it is 64 characters long and contians only '0123456789abcdef' it has been hashed

df['Password'] = df['Password'].apply(lambda x: x if is_hashed(x) else hashlib.sha256(x.encode('utf-8')).hexdigest()) 
#Sets the password column to the hashed password column if password has not been previously hashed
    
df.to_csv('c:/Users/jessi/OneDrive/Documents/University/Year 1/CMP111/Project/Project Submission/Hashed_No_Salt_Database.csv', index=False)
#Writes the updated passwords to the database, and sets index to false

with open('c:/Users/jessi/OneDrive/Documents/University/Year 1/CMP111/Project/Project Submission/Hashed_No_Salt_Database.csv') as readfile: #Opens the database file as a readfile 
    line = readfile.readline().rstrip('\n') #Reads the first line of the file
    print('{:<15}  {:<15}  {:<15} {:<15} \n'.format(*line.split(',')))#Prints the read line with spacing and splits the line at the comma
    

    while line: #While there is a line
      line = readfile.readline().rstrip('\n') #Reads the next line of the file 
      if line: #If line isn't empty 
       items = line.split(',') #Splits each line at the comma
       print('{:<15}  {:<15}  {:<15} {:<15}'.format(*items))#Prints items with spacing
