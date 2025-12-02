from vehicle import vehicle_details
def test_vehicle_details():
    expected_output = (
        "vehicle number:101\n"
        "vehicle owner name:john\n"
        "vehicle type:car\n"
        "year of manifacture:2021\n"
    )
    assert vehicle_details("101","john","car","2021") == expected_output
