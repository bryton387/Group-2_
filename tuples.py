# Group 2 - Tuples
# GPS Coordinates for Nairobi, Kenya
# Creating a tuple to store the latitude and longitude

coordinates = (-1.2921, 36.8219)

# Accessing latitude
print("Latitude:", coordinates[0])

# Accessing longitude
print("Longitude:", coordinates[1])

# Number of values stored
print("Number of values:", len(coordinates))

# Attempting to modify a value (this will cause an error)
coordinates[0] = -1.3000  # This will raise a TypeError since tuples are immutable


# Displaying the number of values in the tuple
print("Number of values in the tuple:", len(coordinates))
Count=  