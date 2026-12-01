#list = ("list = []")
#tuples = ("tuples = ()")
#dictionaries =("dictionaries = {}")
#print( list, tuples, dictionaries)



library = {
    "Jane Eyre":{
        "Author": [{"name": "Charlotte Bronte", "Birth_year": 1816, "Nationality": "British"}],
        "Page_count": 659,
        "Genres": "fiction, historical",
        "Rating": 4.6,
        "Available": True,
        "Borrowed_by": "none"
},
    "Python Illustrated":{
        "Author": [{"name": "Zia van Putten", "Birth_year": 2004, "Nationality": "Dutch"},{"name": "Maaike van Putten", "Birth_year": 1991, "Nationality": "Dutch"},{"name": "Imke van Putten", "Birth_year": 1997, "Nationality": "Dutch"}],
        "Page_count": 423,
        "Publication_year": 2026,
        "Geners": "Education",
        "Rating": 5,
        "Available": False,
        "Borrowed_by": "Jacob"
    },
    "If Cats Disappeared From The World":{
        "Author": "Genki Kawamura",
        "Page_count": 144,
        "Publication_year": 2012,
        "Geners": "fiction, realism",
        "Rating": 4.2,
        "Available": False,
        "Borrowed_by": "Wiesje"
    }
}

# print(list(library.keys()))

# genes = (library.values())
# if "Romance" in genes:
#   print ("I found it")
# else:
#   print ("No Gay Shit")

# print (library["Jane Eyre"]["Author"][0]["Nationality"])

# print(library["Jane Eyre"])
# print (library["Jane Eyre"]["Author"][0]["Birth_year"])

# print (library["Pyhton Illustrated"]["Author"][1]["Nationality"])

# if library["If Cats Disappeared From The World"]["Available"] == False:
#    print ( "Wiesje is on his way")
#    library["If Cats Disappeared From The World"]["Available"] = True
#    print (library["If Cats Disappeared From The World"]["Available"])

  
  
print(library["Python Illustrated"]["Available"])
print(library["Python Illustrated"]["Borrowed_by"])

print(list(library.keys())[1], "is currently not Availbel and is Borrowed by: ", library["Python Illustrated"]["Borrowed_by"])