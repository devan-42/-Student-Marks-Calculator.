
m = int(input("Enter Mathematics marks: "))
p = int(input("Enter Python marks: "))
c = int(input("Enter Chemistry marks: "))

total = m + p + c
avg = total / 3

if avg >= 80:
    grade = "A"
elif avg >= 60:
    grade = "B"
else:
    grade = "C"

print("Total marks:", total)
print("Average marks:", avg)
print("Grade:", grade)
