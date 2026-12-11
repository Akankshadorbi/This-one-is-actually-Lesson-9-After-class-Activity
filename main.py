print("====================================")
print("    Welcome to Holiday Planner!     ")
print("====================================")
print()
 
print("Step 1: Pick your holiday type")
print("  1 - Forest Holiday")
print("  2 - Beach Holiday")
print()
 
choice = int(input("Enter 1 or 2: "))
print()
 
if choice == 1:
    print("Step 2: Pick your forest activity")
    print("  1 - Camping")
    print("  2 - Go birdwatching")
    print()
 
    forest_activity = int(input("Enter 1 or 2: "))
    print()
 
    if forest_activity == 1:
        print("You picked  : Camping")
        print("Best time   : Afternoon")
        print("Remember    : Carry sunscreen and water")
    else:
        print("You picked  : Birdwatching")
        print("Best time   : Morning")
        print("Remember    : Carry a binoculars and field guide")
 
elif choice == 2:
    print("Step 2: Pick your beach activity")
    print("  1 - Swimming")
    print("  2 - Sandcastle Building")
    print()
 
    beach_activity = int(input("Enter 1 or 2: "))
    print()
 
    if beach_activity == 1:
        print("You picked  : Swimming")
        print("Best for    : Cooling off")
        print("Remember    : Bring a towel and sun protection")
    else:
        print("You picked  : Sandcastle Building")
        print("Best for    : Family fun")
        print("Remember    : Carry a bucket and spade")
 
else:
    print("That was not a valid choice.")
    print("Please enter 1 for Forest Holiday or 2 for Beach Holiday.")
 
print()
print("====================================")
print("   Your holiday plan is ready!      ")
print("   Enjoy your trip!                 ")
print("====================================")
