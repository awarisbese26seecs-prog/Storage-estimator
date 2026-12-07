# Taking inputs of number of files from the user.
#------------Task1-----------------
# Python takes input from the user as a string, so we need to convert it to an integer using int() function.
numberoffiles=int(input("Enter the number of files:"))
averagesizemb=float(input("Enter the average file size in mb:"))
# Calculating tatal mbs and gb's and giving results
total_mb=numberoffiles*averagesizemb
total_gb=total_mb/1024
print("------------Task1-----------------")
print("Total size of mb",total_mb)
print("Total size in gb",round(total_gb,2))#round of gb to 2 decimal places.

# ------------Task2-----------------
student_name=("Ali Waris")
file_count=20
average_size_mb=50.0
back_up_required=True
print("------------Task2-----------------")
print(student_name)
print(file_count)
print(average_size_mb)
print(back_up_required)
# Used to check the data types of the variables
print(type(student_name),type(file_count),type(average_size_mb),type(back_up_required))
#---------- Task3-----------------
#Taking inputs of name, number of files and average file size from the user.
print("------------Task3-----------------")
name=input("Enter your name:")
print("Welcome",name)
file_count=int(input("Enter the number of files:"))
average_size_mb=float(input("Enter the average file size in MB:"))
#Calculating total storage in MB and giving results
total_mb=file_count*average_size_mb
print("Total storage in MB:",total_mb)
total_gb=total_mb/1024
print("Total storage in GB:",total_gb)

#---------- Task4-----------------
#Taking inputs from the user
print("------------Task4-----------------")
student_name=input("Enter your name:")
number_of_files=int(input("Enter the number of files:"))
while number_of_files <= 0:
    print("Number of files must be greater than zero.")
    number_of_files = int(input("Number of files: "))
 
available_gb = float(input("Available storage (GB): "))
while available_gb <= 0:
    print("Available storage must be positive.")
    available_gb = float(input("Available storage (GB): "))

average_size_mb=float(input("Enter the average file size in MB:"))
speed_mbps=float(input("Transfer speed(Mbps):"))
while speed_mbps <= 0:
    print("Transfer speed must be positive.")
    speed_mbps = float(input("Transfer speed (Mbps): "))
total_mb = 0
for file_number in range(1, number_of_files + 1):
    file_mb = float(input("Size of file " + str(file_number) + " (MB): "))
    while file_mb <= 0:
        print("File size must be positive.")
        file_mb = float(input("Re-enter file size (MB): "))
    total_mb = total_mb + file_mb

total_gb=total_mb/1024

transfer_seconds=total_mb*8/speed_mbps
if total_gb <= available_gb:
    print("Storage result: FITS")
    print("Remaining GB:", round(available_gb - total_gb, 2))
else:
    print("Storage result: DOES NOT FIT")
    print("Shortfall GB:", round(total_gb - available_gb, 2))
 
if transfer_seconds < 60:
    print("Transfer category: short")
elif transfer_seconds <= 600:
    print("Transfer category: moderate")
else:
    print("Transfer category: long")