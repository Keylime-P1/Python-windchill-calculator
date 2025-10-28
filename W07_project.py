

temp=float(input("What is the temperature? "))
degrees=input("Would you like Fahrenheit or Celcius (F/C)? ").lower().strip()

def wind_chill(a,b):
    chill_temp=35.74+0.6215*a-35.75*(b**0.16)+0.4275*a*(b**0.16)
    return chill_temp

for i in range(5,61,5):
    wind=wind_chill(temp,i)
    if degrees=="c":
        print(f"At {temp}C, and wind speed {i} mph, the windchill is: {(wind-32)*(5/9):.2f}C")
    else:
        print(f"At {temp}F, and wind speed {i} mph, the windchill is : {wind:.2f}F")