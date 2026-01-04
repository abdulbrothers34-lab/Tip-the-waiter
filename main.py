#Let's create a function total_calc() that helps us calculate and print out the total amount paid at a restaurant.
#  Given a bill amount. the percentage of the bill amount you decide to pay us a tip (tip_perc ), 
# this function calculates the total amount you should pay.

def total_calc(bill,tip):
    print(bill+(tip/bill)*100)
total_calc(100,10)