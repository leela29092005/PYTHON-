employee = (101, "Leelavathi", "Computer science")

print("Employee Details:")
for i in employee:
    print(i)

print("\nEmployee Name:", employee[1])
print("Department:", employee[2])

if "Computer Science" in employee:
    print("\nDepartment exists")
else:
    print("\nDepartment not found")

print("\nCount:", employee.count("Computer Science"))

try:
    employee[0] = 102
except TypeError:
    print("\nTuple elements cannot be modified")
