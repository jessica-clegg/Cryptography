import csv #Imports the csv library 
import argon2 #Imports the argon2 library
import pandas as pd #Imports the pandas library and allows you to use pd to call it 

df = pd.read_csv('c:/Users/jessi/OneDrive/Documents/University/Year 1/CMP111/Project/Project Submission/Plaintext_Database.csv', encoding ='windows-1252')
#Opens the database as a read file and tells it what encoding is being used
 
def is_hashed(password):
   return password.startswith('$argon2') #Checks to make sure the password is not hashed if it starts with '$argon2' is has been hashed
   
df['Password'] = df['Password'].apply(lambda x: x if is_hashed(x) else argon2.PasswordHasher().hash(x)) 
#Sets the password column to the hashed password column
    
df.to_csv('c:/Users/jessi/OneDrive/Documents/University/Year 1/CMP111/Project/Project Submission/Hashed_Salt_Database.csv', index=False)
#Writes the updated passwords to the database, and sets index to false

with open('c:/Users/jessi/OneDrive/Documents/University/Year 1/CMP111/Project/Project Submission/Hashed_Salt_Database.csv') as readfile: #Opens the database file as a readfile 
    reader = csv.reader(readfile) #Reads the file and sets it to reader
    headers = next(reader) #Sets Headers as next line reader
    print('{:<15}  {:<15}  {:<15} {:<15} \n'.format(*headers))#Prints headers and formats it

    for row in reader: #For every row in readers
        print('{:<15}  {:<15}  {:<15} {:<15}'.format(*row)) #Prints the row and formats it
   
   

