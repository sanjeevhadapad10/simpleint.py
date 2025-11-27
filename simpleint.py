import sys

# Check if user provided all 3 values: principal, rate, time
if len(sys.argv) == 4:
    script_name = sys.argv[0]
    principal = float(sys.argv[1])
    rate = float(sys.argv[2])
    time = float(sys.argv[3])
    print("User provided input values:")
else:
    script_name = sys.argv[0]
    principal = 10000      # default principal
    rate = 5               # default interest rate
    time = 1               # default time in years
    print("No input given -- using default values:")

# Calculate Simple Interest
simple_interest = (principal * rate * time) / 100

# Display outputs
print("Script Name:", script_name)
print("Principal Amount:", principal)
print("Rate of Interest:", rate)
print("Time Period (Years):", time)
print("Simple Interest:",simple_interest)