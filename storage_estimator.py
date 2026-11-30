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
print("Total size in gb",total_gb)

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

#---------- Task4-----------------
#Taking inputs from the user
print("------------Task4-----------------")
student_name=input("Enter your name:")
file_count=int(input("Enter the number of files:"))
average_size_mb=float(input("Enter the average file size in MB:"))
upload_speed_mbps=float(input("Enter upload speed in Mbps:"))

#Calculating the total storage in MB, GB, and ideal transfer time in seconds and minutes
total_mb=file_count*average_size_mb
total_gb=total_mb/1024
total_megabits=total_mb*8
transfer_seconds=total_megabits/upload_speed_mbps
transfer_minutes=transfer_seconds/60

#printing the results
print("Student Name:",student_name)
print("Total storage (MB):",total_mb)
print("Approx. total storage (GB):",total_gb)
print("Ideal transfer time (seconds):",transfer_seconds)
print("Ideal transfer time (minutes):",transfer_minutes)

#---------- Task5-----------------
#----------corrected code---------
#-----------A--------------------
print("------------Task5-----------------")
print("--------------PartA--------------------")
name=input("Enter your name:")#added the circular bracket to fix syntax error
print("Hello",name)
#-----------B--------------------
print("--------------PartB--------------------")
age=int(input("Enter your age:"))#added int so that input return integer not string.
next_age=age+1
print(next_age)
#-----------C--------------------
print("--------------PartC--------------------")
total_mb=2048
total_gb=total_mb/1024 #total gb =total mb / 1024 instead of *
print(total_gb)

