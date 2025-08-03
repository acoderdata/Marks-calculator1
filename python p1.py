# taking students name and marks in subject 
name= input("enter your name")
m = int( input("enter maths marks"))
c = int(input("enter che marks"))
p = int(input ("enter physics marks"))
#calculation of marks
total = int(m+c+p)
percentage = float (total/300)
p2 = float(percentage*100)
 # percentage and total marks
print("your total marks is",total)
print ("your percentage is",p2)
    
# decision of pass/fail
if p2 >= 33.4:
    print("you have pass the exam ❤️")
else:
        print("better luck next time😢")
       # descision of grades
if p2>=90:
 print("your grade is A😘")
elif p2>=80:
     print("your grade is B🥰")
elif p2>=60:
    print("your grade is C😍") 
else:
    print("your grade is D😵‍💫")
    

            