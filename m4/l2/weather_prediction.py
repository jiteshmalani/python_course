a = (0 , 1 ,1 , 0 , 0 , 0 , 1 , 0 , 1)
rain = 0

sunny = 0

for i in a:
    if i == 1:
        rain = rain+1

    else:
        sunny = sunny + 1

if rain > sunny:
    print("it will rain")

else:
    print("it will not rain")
