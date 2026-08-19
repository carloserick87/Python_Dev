bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles)

print(bicycles[0].title())

# Example of using Values from a List

message = "My first bicycle was a " + bicycles[0].title() + "."
print(message)

# Exercises

name = ['Juan Carlos', 'Erwing', 'Alexis', 'Daniel', 'Octavio']
print(name[0].title())

_message ="My friend of my neighborhood is " + name[0].title() + "."
print(_message)

_message ="My friend of my neighborhood is " + name[1].title() + "."
print(_message)

_message ="My friend of my neighborhood is " + name[2].title() + "."
print(_message)

_message ="My friend of my neighborhood is " + name[3].title() + "."
print(_message)

_message ="My friend of my neighborhood is " + name[4].title() + "."
print(_message)


# Exercises with transportation

car = ['Ferrari','Lamborghini','Porsche','Bugatti','Maserati']
message_2 =" I would like to own a " + car[2].title() + "."
print(message_2)

# Add new elements to the list

car[0] = 'McLaren'
print(car)

# add new elements to the end of the list
car.append('Aston Martin')
print(car)

# Example

motorcycles = []

motorcycles.append('Honda')
motorcycles.append('Yamaha')
motorcycles.append('Suzuki')
print(motorcycles)

# add a new element to the list in a specific position
motorcycles.insert(0, 'Ducati')
print(motorcycles)

motorcycles.insert(2,'Kawasaki')
print(motorcycles)


# Removing elements from a list

del motorcycles[2]
print(motorcycles)

# Removing an item using the pop() method

popped_motorcycle = motorcycles.pop()
print(motorcycles)
print(popped_motorcycle)

# Example

_motorcycles = ['Honda', 'Yamaha','Ducati']
last_owned = _motorcycles.pop()
print ("The last motorcycle I owned was a " + last_owned.title()+ ".")

# Removing an item by value

houses = ['Mansion','Apartment','House','Villa']
print(houses)

too_expensive = 'Mansion'
houses.remove(too_expensive)
print(houses)
print("\nA " + too_expensive + " is too expensive for me.")