"""
here we will try to understand the problem we can get if we have to operate on list 

"""
prices=[100,270,600]
discount=7
disc_prices=[]
for price in prices:
    discounted_price=price-(price*discount/100)
    disc_prices.append(discounted_price)

print(disc_prices )
"""
here as we can see we have applied a discount of 7 % in all the price items , for loop can be used for smaller 
quantity but when it comes to large quantity it gets very slow , here our next solution.py helps
"""