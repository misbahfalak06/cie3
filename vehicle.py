def vehicle_details(veh_no,owner_name,vehicle_type,yom):
    result=(
        f"vehicle number:{veh_no}\n"
        f"vehicle owner name:{owner_name}\n"
        f"vehicle type:{vehicle_type}\n"
        f"year of manifacture:{yom}\n"
    )
    return result
if __name__=="__main__":
    veh_no="101"
    owner_name="john"
    vehicle_type="car"
    yom="2021"
    print(vehicle_details(veh_no,owner_name,vehicle_type,yom))
