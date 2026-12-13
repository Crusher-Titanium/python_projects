r = 4 # radius of a circle
results = [] # [0] is circumference, [1] is area
PI = 3.14

results.append(2 * PI * r) # circumference
results.append(PI * (r ** 2)) # area

print(f"Circumference of circle with radius {r} is {results[0]}")
print(f"Area of circle with radius {r} is {results[1]}")
