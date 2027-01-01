principle = float(input("Enter the principal amount: "))
rate = float(input("Enter the rate of interest (in percentage): "))
time = float(input("Enter the time (in years): "))

interest = principle * rate * time / 100 
print("The simple interest is: ", interest) 
