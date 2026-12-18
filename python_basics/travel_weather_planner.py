distance_mi = 20
is_raining = False
has_bike = True
has_car = True
has_ride_share_app = True
if not distance_mi:
    print("False")
elif distance_mi <= 1:
    if is_raining == False:
        print("True")
    else:
        print("False")
elif distance_mi > 1 and distance_mi <= 6:
    if has_bike == True and is_raining == False:
        print("True")
    else:
        print("False")
else:
    if has_car == True or has_ride_share_app == True:
        print("True")
    else:
        print("False")
