person = {
    "name": "Marek",
    "surname": "Banach",
    "age": 25,
    "hobby": ["swimming","excursions"],
    "married": True,
    "phone":{"landline":"123444321","mobile":"777888999"}
}
print(person['name'])
print(person['hobby'])
print(person)
person["name"]='Nowak'
person['married'] = False
person['gander']='Male'
person["hobby"].append('bicycle')
person["phone"]['workphone']='313131444'
for item in person.items():
    print(item)