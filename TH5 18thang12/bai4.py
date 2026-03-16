# Bài 4 — Tính chi phí vận chuyển dựa trên loại phương tiện

class Vehicle:
    def delivery_cost(self, distance_km):
        pass    
class Bike(Vehicle):
    def delivery_cost(self, distance_km):
        phi_mo_cua = 5
        don_gia = 1
        return phi_mo_cua + don_gia * distance_km
class Motorbike(Vehicle):
    def delivery_cost(self, distance_km):
        phi_mo_cua = 10
        don_gia = 2
        return phi_mo_cua + don_gia * distance_km
class Car(Vehicle):
    def delivery_cost(self, distance_km):
        phi_mo_cua = 15
        don_gia = 3
        return phi_mo_cua + don_gia * distance_km
def print_quote(vehicle, distance):
    cost = vehicle.delivery_cost(distance)
    print(f"Chi phí vận chuyển cho {vehicle.__class__.__name__} trong {distance} km là: {cost} đơn vị.")
vehicles = [Bike(), Motorbike(), Car()] 
distance = 10
for v in vehicles:
    print_quote(v, distance)
        

        