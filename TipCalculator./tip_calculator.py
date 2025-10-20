print("WELCOME TO THE TIP CALCULATOR!")
print("================================")

bill = float(input("What was the total bill?$ "))

print("how much tip would you like to give today?")

tip = int(input("Enter your tip (10, 12, or 15): "))


print(f"your have currently selected {tip}% tip")


input("do you wanna split the bill? ")


number_of_people = int(
    input("To how many people do you wanna split the bill? "))

total_tip = ((tip / 100) * bill) + bill

each_person = total_tip / number_of_people

print(f"Each person should pay: ${each_person:.2f}")


total_bill = round(total_tip, 2)

print(f"Your total is : ${total_bill}")

print("THANK YOU FOR USING THE TIP CALCULATOR")
print("=======================================")
