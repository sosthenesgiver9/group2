#to convert minutes to day
minute=int(input("enter minutes"))
year=minute//237600
remain=minute%237600
days=remain//1440
print(minute,"minutes is approximately",year , "years and",days, "days")

