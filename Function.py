# def make_coffee():
#     print("Making coffee...")
#     print("Coffee is ready!")

# def python_function():
#     print("This is a Python function.")

# # make_coffee()  # Calling the function to make coffee
# python_function()  # Calling the function to execute Python code


# ## without FUnction
# student1 =  80
# student2 =  90

# total = student1 + student2
# average = total / 2
# print("Total:", total)
# print("Average:", average)

## with Function
# def calculate_total_and_average(student1, student2,student3):
#     total = student1 + student2+student3
#     average = total / 3
#     print("Total:", total)
#     print("Average:", average)

# calculate_total_and_average(80, 90, 85)
# calculate_total_and_average(70, 85, 75)
# calculate_total_and_average(95, 88, 92 )

## Countdown using recursion
def countdown(n):
    if n <= 0:
        print("Countdown finished!")
    else:
        print(n)
        countdown(n - 1)  

countdown(5)  # Start the countdown from 5