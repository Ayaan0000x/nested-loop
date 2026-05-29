# take input from user that when a student has a medical condition or not .

# if yes u r eligible to sit in exam . if no take attendence from user
#if attendance < 75 u r eligible to sit in exam else not eligible 


condition1= input("do you have a medical condition ?")

if (condition1.lower()== 'yes' ) :
    print("you are eligible")

else :
    A=int(input("what is you attendance"))
    if (A>=75) :
        print("you are eligible to sit")
    else :
        print("you are not eligible to sit in exam ")


