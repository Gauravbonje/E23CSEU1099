from pydantic import BaseModel


class Depot(BaseModel):
    id: int
    name: str
    location: str
    mechanicHours: int


class VehicleTask(BaseModel):
    vehicleId: str
    taskId: str
    duration: int
    impactScore: int