contacts= {
    "Emily":"545-3315",
    "Mom":"501-5203",
    "Dad":"843-4101" 
}
print ("My contacts:", contacts)
contacts["Brent"]="226-5680"
print ("My contacts:", contacts)
updated = contacts.get("Joe", "Joe is not in my contacts.")
print (updated)
if "Joe" not in contacts:
    contacts["Joe"]="555-5555"
print ("My contacts:", contacts)

contacts.pop("Jim", None )
print ("My contacts:", list(contacts.keys()))
