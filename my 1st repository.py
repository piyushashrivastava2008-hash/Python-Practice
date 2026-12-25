print("=== STUDENT MANAGEMENT SYSTEM ===")
name=input("ENTER YOUR NAME: ").strip().capitalize()
subject_number=int(input("ENTER HOW MANY SUBJECTS DO YOU HAVE? "))
dict1={}
for i in range(1,subject_number+1):
    subject_name=input("ENTER VALID SUBJECT NAME: ").capitalize()
    while True:
        marks=int(input("ENTER YOUR MARKS! "))
        if marks>=0 and marks<=100:
            print("VALID INPUT ")
            break
        else:
            print("PLEASE ENTER VALID MARKS! ")
    dict1[subject_name]=marks
for key,value in dict1.items():
    print(key,":",value)
total=0
for i in dict1.values():
    total+=i
print("=== Final Result ===")
print("STUDENT NAME: ",name)
print("YOUR TOTAL MARKS IS: ",total)
per=(total/(subject_number*100))*100
print(per)
result="PASS"
for i in dict1.values():
    if i>=33:
        result="PASS"
    else:
        result="FAIL"
        break
if result=="PASS":
    print("PASS")
else:
    print("FAIL")

if per>=90 and per<=100 and result=="PASS":
    print("GRADE A+")
elif per>=80 and per<=89.99 and result=="PASS":
    print("GRADE A")
elif per>=70 and per<=79.99 and result=="PASS":
    print("GRADE B")
elif per>=60 and per<=69.99 and result=="PASS":
    print("GRADE C")
else:
    print("GRADE D")
