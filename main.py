import json
import random
from pathlib import Path


class Bank():
    database='data.json'
    data=[]

    try:
        if Path(database).exists():
            with open(database) as fs:
                data=json.loads(fs.read())
        else:
            print("file not exists")
    except Exception as err:
        print(err)

    @staticmethod
    def __Update():
        with open(Bank.database,'w') as fs:
            #fs.write(json.dumps(Bank.data))
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __Accountnogen(cls):
       name="SBI"
       year="2026"
       rand=random.randint(100000,999999)
       acc = list(name + year + str(rand))
       random.shuffle(acc)
       return f"{name}{year}{rand}"
       #return "".join(acc)
    
    def CreateAccount(self):
        info={
            "Name": input("Tell Your Name :").upper(),
            "Age" : int(input("Tell Your Age :")),
            "Email": input("Tell Your Email :"),
            "Pin" : input("Tell Your 4 Digit PIN Number :"),
            "Account No": Bank.__Accountnogen(),
            "Balance": 0,
        }
        if info['Age'] < 18  or len(str(info['Pin']))!=4:
            print("Sorry You Can't Create Account")
        else:
            print("Account Has Been Created Successfully...")
            for i in info:
                print(i,":",info[i])
            
            print("Please Note Down Your Account Number")
            
            Bank.data.append(info)
            Bank.__Update()

    def Depositemoney(self):
        accountnumber=str(input("Please Tell Your Account Number :-"))
        userpin=str(input("Tell Your PIN Number :-"))

        userdata=[ i for i in Bank.data if i['Account No']==accountnumber and i['Pin']==userpin]
        if  userdata == False: 
            print("Sorry NO Data Found..")
        else:
            amount=int(input("How Much Do You Want To Deposit?"))
            if  amount > 10000 or amount < 0:
                print("Soory You Can Deposit Between 1 To 10000")
            else:
                userdata[0]['Balance'] +=amount
                Bank.__Update()
                print("Amount Deposit Sucessfully....")
    
    def Withdrawmoney(self):
         accountnumber=str(input("Please Tell Your Account Number :-"))
         userpin=str(input("Tell Your PIN Number :-"))
         userdata=[ i for i in Bank.data if i['Account No']==accountnumber and i['Pin']==userpin]
         if  userdata == False: 
            print("Sorry No Data Found..")
         else:
             amountwh=int(input("How Much Money Do You Want To Withdraw? :-"))
             if userdata[0]['Balance']< amountwh:
                 print("Sorry! You Do Not Have Sufficient Balance")
             else:
                userdata[0]['Balance'] -=amountwh
                Bank.__Update()
                print("Amount Withdrew Sucessfully....")

    def Showdetails(self):
         accountnumber=str(input("Please Tell Your Account Number :-"))
         userpin=str(input("Tell Your PIN Number :-"))
         userdata=[ i for i in Bank.data if i['Account No']==accountnumber and i['Pin']==userpin]
         print("Your Information are\n\n")
         for i in userdata[0]:
             print(i,":",userdata[0][i])

    def Updateuserinfo(self):
       accountnumber=str(input("Please Tell Your Account Number :-"))
       userpin=str(input("Tell Your PIN Number :-"))
       userdata=[ i for i in Bank.data if i['Account No']==accountnumber and i['Pin']==userpin]  

       if userdata==False:
           print("Sorry No Data Found..")

       else:
           print("You Can't Change Age,Account Number,Balance")
           print("Fill the Details For Change Or Leave It Empty If No Change")
           newdata={
               "Name" : input("Enter Your New Name :-"),
               "Email": input("Enter Your New E-mail Id :-"),
               "Pin":   input("Enter Your New PIN :-")
           }

           if newdata["Name"]=="":
               newdata["Name"]=userdata[0]['Name']
           if  newdata["Email"]=="":
               newdata["Email"]=userdata[0]['Email']
           if  newdata["Pin"]=="":
               newdata["Pin"]=userdata[0]['Pin']

           newdata['Age']= userdata[0]['Age']
           newdata['Account No']= userdata[0]['Account No']
           newdata['Balance']= userdata[0]['Balance']

           for i in  newdata:
               if newdata[i]== userdata[0][i]:
                   continue
               else:
                   userdata[0][i]=newdata[i]

           Bank.__Update()
       print("Details Updated Sucessfully...")

    
    def Deleteaccount(self):
         accountnumber=str(input("Please Tell Your Account Number :-"))
         userpin=str(input("Tell Your PIN Number :-"))

         userdata=[ i for i in Bank.data if i['Account No']==accountnumber and i['Pin']==userpin]

         if userdata == False: 
            print("Sorry NO Data Found..")
         else:
             check=input("Press Y For Delete Account ")

         if check=="N" or check=="n":
             print("Bypass")
         else:
             index=Bank.data.index(userdata[0])
             Bank.data.pop(index)
             print("Account Delete SUcessfully...")
             user.__Update()

user=Bank() 
print("Press 1 For Create New Account")
print("Press 2 For Deposititing The Money in The Bank")
print("Press 3 For Withdrawing The Money")
print("Press 4 For Details")
print("Press 5 For Updating The Detils")
print("Press 6 For Deteleing Your Account")

check=int(input("Tell Your Response :-"))

if check==1:
    user.CreateAccount()
if check==2:
    user.Depositemoney()
if check==3:
    user.Withdrawmoney()
if check==4:
    user.Showdetails()
if check==5: 
    user.Updateuserinfo()
if check==6:
    user.Deleteaccount()
if check >6:
    print("Please Enter Valid NUmber...!")