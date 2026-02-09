input("Welcome to the Tip Calculator press enter to continue..." )
total_amount= float(input("enter your total Bill price :\n>"))
total_guests = int(input("enter the number of guests :\n>"))
desired_tip_percentage = int(input("enter desired percentage of tips (at most 20% is suggested ) :\n>"))
tip_calc = (total_amount*desired_tip_percentage)/100
tip_sum_amount = total_amount + tip_calc
per_guest = tip_sum_amount/total_guests
per_person_tip =  tip_calc/total_guests
print(f"\nEach person has to pay {per_person_tip} Dollars for the tip totaling {per_guest} Dollars per guest ")