#the bill is calculated by checkin the number of unit consumed. 
#if user is consuming <50 units then per unit  cost unit is 2.6 and tax is 25

#if user is consuming 50 to 100 units then per unit  cost unit is 3.25 and tax is 35
#if user is consuming <100 to 200 units then per unit  cost unit is 5.26 and tax is 45

#if user is consuming >200 units then per unit  cost unit is 8.45 and tax is 75


units=int(input("enter the number of units"))


if units<50 :

    bill=(2.6*units +25)
    print(bill)
elif (units<=100) :

    left_units=(units -50)
    bill=(50*2.6)+ (left_units*3.25) +35
    print(bill)

elif (100<=units<=200) : 
    left_units=(units - 100) 

    bill=(50*2.6)+(50*3.25)+(left_units*5.26)+45
    print(bill)

else :
    left_units=(units-200)
    bill=(50*2.6)+(50*3.25)+(100*5.26)+(left_units*8.45)+75

    print(bill)




