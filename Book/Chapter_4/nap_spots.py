nap_spots = ["window", "couch", "bed", "hammock", "car", "floor", "treehouse"]
nap_spots.remove("floor")
print (nap_spots)
nap_spots.append("bean bag")
print (nap_spots)
nap_spots.insert(0, "balcony")
print (nap_spots)
number_of_spots = len(nap_spots)
print("The number of spots is:", number_of_spots)
if "blanket" in nap_spots:
    print("Blanket is a nap spot.")
else:
    nap_spots.append("blanket")
    print("Blanket has been added to the nap spots.", nap_spots)
### Order of operations the blow will not work as expected because the list is being modified while trying to slice it. The top_spots variable will not reflect the changes made to nap_spots after it is created. To fix this, we can create a new list for the top spots after modifying nap_spots.
# top_spots = nap_spots[0:3]
# print ("My top 3 spots:", top_spots)

# nap_spots.insert(2, "box")
# print ("new top 3:", top_spots)
nap_spots.insert(2, "box")
top_spots = nap_spots[0:3]
print ("My top 3 spots:", top_spots)
