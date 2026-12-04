import math

# Ask the user to enter an angle in degrees
angle_deg = float(input("Enter the angle in degrees: "))

# Convert the angle from degrees to radians
angle_rad = math.radians(angle_deg)

# Calculate trigonometric values using the math module
sin_val = math.sin(angle_rad)
cos_val = math.cos(angle_rad)
tan_val = math.tan(angle_rad)

# Display the results
print(f"Angle in radians: {angle_rad}")
print(f"sin({angle_deg}°) = {sin_val}")
print(f"cos({angle_deg}°) = {cos_val}")
print(f"tan({angle_deg}°) = {tan_val}")
