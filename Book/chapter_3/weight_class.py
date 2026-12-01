name = "Bo"; weight = float(input("Enter the weight of your dachshund in kilos: "))
weight_lbs = weight * 2.2
if weight_lbs < 12:
    conversion = "Kaninchen"
elif weight_lbs > 12 and weight_lbs <16:
    conversion = "Miniature"
elif weight_lbs > 16 and weight_lbs <32:
    conversion = "Standard"
print(f"with a weight of {weight} Kgs, {weight_lbs:.1f} lbs, daschund {name} is classified as a: {conversion}")