from models.shipment import Shipment

shipment1 = Shipment(
    "SHP001",
    "Mombasa Port",
    "Nairobi",
    "Electronics",
    "In Transit"
)

shipment1.display_info()


print(shipment1.shipment_id)
print(shipment1.origin)
print(shipment1.destination)
print(shipment1.cargo_description)
print(shipment1.status)


shipment1.shipment_id = "SHP002"
shipment1.origin = "Kisumu"
shipment1.destination = "Nakuru"
shipment1.cargo_description = "Furniture"
shipment1.status = "Delivered"

shipment1.display_info()

