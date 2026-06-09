"""
accounts =(accno, name, bal, atype, cdate)
transactions = (accno, ttype, amt, dt)
users =(uname, pass, role)



1- Create Account
2- View all Acoount 
3- Search Account
4- Delete Account
5- Deposit Money
6- Withdraw Money
7- Transfer Money
8- View All Transaction
9- Login
0-Exit
------------------------------------------------------------------
"""
# REQUIRED LIBRARY
import pickle
from datetime import datetime
import os

# A METHOD TO CREATE TO CREATE AN ACCOUNT

def generate_accno():
    accno=100
    file=open("accounts.bin","rb")
    try:
       
        while True:
            
            accno=pickle.load(file)
            pickle.load(file)
            pickle.load(file)
            pickle.load(file)
            pickle.load(file)
            
    except:
        pass
        
    file.close()
    return accno+1
    

def createAccount():
    file=open("accounts.bin","ab")
    accno=generate_accno()
    print("Generated Account No: ",accno)
    name=input("Enter Name: ")
    bal=float(input("Enter Initial Balance: "))
    atype=input("Enter Account Type: ")
    cdate=datetime.now().strftime("%d-%m-%Y")
    pickle.dump(accno,file)
    pickle.dump(name,file)
    pickle.dump(bal,file)
    pickle.dump(atype,file)
    pickle.dump(cdate,file)
    file.close()
    print("\n\tACCOUNT CREATED SUCCESSFULLLY")
    input("\tPRESS ENTER TO CONTINUE...") 
    
    
# A METHOD TO VIEW ALL ACCOUNT    
    
def viewAllAccount():
    file=open("accounts.bin","rb")
    
    try:
        print("ACCNO".ljust(15),"NAME".ljust(15),"BAL".ljust(15),"ATYPE".ljust(15),"CDATE".ljust(15))
        while True:
            for i in range(5):
                data=pickle.load(file)
                print(str(data).ljust(15),end=" ")
            print()
    except:
        pass
    file.close()
    print("\n\tHERE IS YOUR ALL ACCOUNTS")
    input("\tPRESS ENTER TO CONTINUE...") 
    
    
# A METHOD TO GET ACCOUNT NUMBER

def getAccountNo(accno):
    acc=[]
    file=open("accounts.bin","rb")
    try:
        while True:
            data=pickle.load(file)
            
            if data == accno: 
                acc.append(data)
                
                for i in range(4):
                    acc.append(pickle.load(file))
                break
            else:
                for i in range(4):
                    pickle.load(file)
                    
    except:
        pass
    file.close()
    return acc
            

# A METHOD TO SEARCH ACCOUNT

def searchAccount():
    accno=int(input("\n\tEnter Account No : "))
    acc =getAccountNo(accno)
    
    if len(acc)!=0:
        print("\n\tACCOUNT FOUND!")
        print("ACCNO".ljust(15),"NAME".ljust(15),"BAL".ljust(15),"ATYPE".ljust(15),"CDATE".ljust(15))
        
        for data in acc:
            print(str(data).ljust(15),end=" ")    
        print()
            
    else:
        print("\n\tACCOUNT Not Found!")
    input("\tPRESS ENTER TO CONTINUE...")
    
# A METHOD TO DELETE ACCOUNT

def deleteAccount():
    
    
    file1=open("accounts.bin","rb")
    file2=open("temp.bin","wb")
    accno=int(input("Enter Account No "))
    try:
        while True:
            data=pickle.load(file1)
            if data==accno:
                for i in range(4):
                    pickle.load(file1)
            else:
                pickle.dump(data,file2)
    except:
        pass           
            
            
    file1.close()
    file2.close()
    os.remove("accounts.bin")
    os.rename("temp.bin","accounts.bin")
    print("\n\tACCOUNT DELETED SUCCESSFULLY")
    input("\tPRESS ENTER TO CONTINUE...")
    


# A METHOD TO DEPOSIT MONEY

def depositMoney():
    
    accno=int(input("Enter Account No : "))
    amount=float(input("Enter Amount to Deposit : "))
    file=open("accounts.bin","rb")
    file2=open("temp.bin","wb")
    try:
        while True:
            acc = pickle.load(file)
            name = pickle.load(file)
            bal = pickle.load(file)
            atype = pickle.load(file)
            cdate = pickle.load(file)
            
            if acc==accno:
                bal=bal+amount
                print("\n\tAmount Deposite Successfully!")
                
                tfile = open("transactions.bin","ab")
                pickle.dump(accno,tfile)
                pickle.dump("DEPOSIT",tfile)
                pickle.dump(amount,tfile)
                pickle.dump(datetime.now().strftime("%d-%m-%Y"),tfile)
                tfile.close()

            pickle.dump(acc,file2)
            pickle.dump(name,file2)
            pickle.dump(bal,file2)
            pickle.dump(atype,file2)
            pickle.dump(cdate,file2)
            
                
    except:
        pass  
    
    file.close()
    file2.close()

    os.remove("accounts.bin")
    os.rename("temp.bin","accounts.bin")
    
    input("\nPRESS ENTER TO CONTINUE...") 
    
    
# A METHOD TO WITHDRAW MONEY


def withdrawMoney():

    accno = int(input("Enter Account No: "))
    amt = float(input("Enter Amount: "))

    f = open("accounts.bin", "rb")
    t = open("temp.bin", "wb")

    try:
        while True:

            acc = pickle.load(f)
            name = pickle.load(f)
            bal = pickle.load(f)
            atype = pickle.load(f)
            cdate = pickle.load(f)

            if acc == accno:

                if bal >= amt:
                    bal = bal - amt
                    print("Updated Balance:", bal)

                    if bal < 1000:
                        print("Warning: Minimum Balance Low")

                    
                    tr = open("transactions.bin", "ab")
                    pickle.dump(accno, tr)
                    pickle.dump("WITHDRAW", tr)
                    pickle.dump(amt, tr)
                    pickle.dump(datetime.now().strftime("%d-%m-%Y"), tr)
                    tr.close()

                else:
                    print("Insufficient Balance")

            
            pickle.dump(acc, t)
            pickle.dump(name, t)
            pickle.dump(bal, t)
            pickle.dump(atype, t)
            pickle.dump(cdate, t)

    except:
        pass

    f.close()
    t.close()

    os.remove("accounts.bin")
    os.rename("temp.bin", "accounts.bin")

    input("\nPress Enter To Continue...")    
    
# A METHOD TO  Transfer Money


def transferMoney():
    senderAccNo=int(input("Enter Sender Account No : "))
    recieverAccNo=int(input("Enter Reciever Account No : "))
    amt=int(input("Enter amount you want send: "))
    file1=open("accounts.bin","rb")
    file2=open("temp.bin","wb")
    try:
        while True:
            acc = pickle.load(file1)
            name = pickle.load(file1)
            bal = pickle.load(file1)
            atype = pickle.load(file1)
            cdate = pickle.load(file1)
            
            if senderAccNo==acc:
                if bal >= amt:
                    bal = bal - amt
                    tr=open("transactions.bin","ab")
                    pickle.dump(acc,tr)
                    pickle.dump("TRANSFER_OUT",tr)
                    pickle.dump(amt,tr)
                    pickle.dump(datetime.now().strftime("%d-%m-%Y"),tr)
                    tr.close()
                    
            if recieverAccNo==acc:
                bal=bal+amt
                tr = open("transactions.bin","ab")
                pickle.dump(acc, tr)
                pickle.dump("TRANSFER_IN", tr)
                pickle.dump(amt, tr)
                pickle.dump(datetime.now().strftime("%d-%m-%Y"), tr)
                tr.close()
               

                    
            pickle.dump(acc, file2)
            pickle.dump(name, file2)
            pickle.dump(bal, file2)
            pickle.dump(atype, file2)
            pickle.dump(cdate, file2)
            
    except:
        pass
    
    file1.close()
    file2.close()
    
    os.remove("accounts.bin")
    os.rename("temp.bin","accounts.bin")
    print("Transfer Completed!")
    input("PRESS ENTER TO CONTINUE...")

# A METHOD TO VIEW ALL TRANSACTION

def viewAllTransaction():
    file=open("transactions.bin","rb")
    
    try:
        print("accno".ljust(15), "ttype".ljust(15), "amt".ljust(15),"dt".ljust(15))
        while True:
            for i in range(4):
                data=pickle.load(file)
                print(str(data).ljust(15),end=" ")
            print()
            
    except:
        pass 
    file.close()       
    input("PRESS ENTER TO CONTINUE...")
import pickle


# A METHOD TO CREATE USER

def createUser():
    uname = input("Enter Username: ")
    pwd = input("Enter Password: ")

    f = open("users.dat", "ab")
    pickle.dump(uname, f)
    pickle.dump(pwd, f)
    f.close()

    print("User Created Successfully")
    input("PRESS ENTER TO CONTINUE...")



# A METHOD TO LOGIN USER

def login():
    uname = input("Enter Username: ")
    pwd = input("Enter Password: ")

    try:
        f = open("users.dat", "rb")

        while True:
            username = pickle.load(f)
            password = pickle.load(f)

            if username == uname and password == pwd:
                print("Login Successful")
                f.close()
                input("PRESS ENTER TO CONTINUE...")
                return True

    except:
        pass

    print("Invalid Login")
    try:
        f.close()
    except:
        pass

    input("PRESS ENTER TO CONTINUE...")
    return False
    
             
# DESHBOARD

while True:
    print("\n\t  Bank Management System")
    print("\t--------------------------")
    print("""    1- Create Account
    2- View All Acoount 
    3- Search Account
    4- Delete Account
    5- Deposit Money
    6- Withdraw Money
    7- Transfer Money
    8- View All Transaction
    9- Create User
    10- Login
    0- Exit""")
    ch=int(input("Enter Your Choice : "))
    
    if ch==0:
        print("\n\tTHANK YOU!")
        break
    elif ch==1:
        createAccount()
   
    elif ch==2:
        viewAllAccount()
    elif ch==3:
        searchAccount()
    elif ch==4:
        deleteAccount()
    elif ch==5:
        depositMoney()
    elif ch==6:
        withdrawMoney()
    elif ch==7:
        transferMoney()
    elif ch==8:
        viewAllTransaction()
    elif ch==9:
        createUser()
    elif ch==10:
        login()
    else:
        print("\n\tInvalid Choice")



