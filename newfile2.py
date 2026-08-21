# import matplotlib.pyplot as plt
# score=[20,40,30,60,30,25,70,85]
# hour=[1,2,3,4,5,6,7,8]
# plt.title("score chart")
# plt.plot(hour,score)
# plt.xlabel("hour")
# plt.ylabel("score")
# plt.show() 

# store=["bags","shirts","trousers","shoes","ball","books","chicken","fish","glasses","hats","cream","earpods","plates","pots","chargers","air-freshner","perfume","belts","chains","fuel"]
# price=[10000,8000,12000,20000,15000,5000,6000,9000,20000,7000,4000,8000,6500,11000,8000,3000,15000,4000,10000,20000]

# plt.title("Store Prices")
# plt.plot(store,price)
# plt.xlabel(store)
# plt.ylabel(price)
# plt.show()
# import json
# file= open("data.json","w")
# file.close()
# Jendol= {
#     "clothing" : ["shirt","trousers","tie"],
#     "fruit" : ["orange","melon","peach"],
#     "soap" : ["joy","dettol"],
#     "staff" : ["cashier","security officer"],
#     "devices" : ["phones","laptop"]
# }
# json.dumps= (Jendol)
# result=(json.dumps)
# print(result)
# file= open("add.txt","w")
# file.write("json.dumps") 
# file.close()



















numbers= list(range(1,501))
for number in numbers:
    if number% 2==1:
        print(number)
        print(number*2)
    if not number% 2==1:
        print(number)
for n in numbers:
    if n >= 5:
        print(n)