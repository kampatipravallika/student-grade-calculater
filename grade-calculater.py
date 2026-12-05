a = int(input("enter the number of subjects"))
total = 0
marks = []
for i in range(a):
  b = int(input("enter your marks"))
  marks.append(b)
  total += b
for i in marks:  
  if i >= 35:
    status = 'pass'
  else :
    status = 'fail'
    break
average = total/a
if 90<=average<=100:
  grade = 'A'
elif 80<=average<=89:
  grade = 'B'
elif 70<=average<=79:
  grade = 'C'
elif 60<=average<=69:
  grade = 'D'
else:
  grade = 'F'
print("Average: ",average)
print("Grade: ",grade)
print("Status: ",status)


  
