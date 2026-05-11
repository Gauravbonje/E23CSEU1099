from fastapi import FastAPI

from vehicle_scheduling.scheduler import optimize_tasks

from vehicle_scheduling.api_client import (
    fetch_depots,
    fetch_vehicles
)

from logging_middleware.logger import Log


app = FastAPI()


@app.get("/")
def home():

    Log(
        "backend",
        "info",
        "route",
        "Root endpoint accessed"
    )

    return {
        "message": "Vehicle Scheduling API Running"
    }


@app.get("/data")
def get_data():

    depots = fetch_depots()

    vehicles = fetch_vehicles()

    Log(
        "backend",
        "info",
        "controller",
        "Fetched scheduling data"
    )

    return {
        "success": True,
        "total_depots": len(depots["depots"]),
        "total_tasks": len(vehicles["vehicles"]),
        "depots": depots["depots"],
        "vehicles": vehicles["vehicles"]
    }


@app.get("/optimize")
def optimize_schedule():

    depots = fetch_depots()["depots"]

    vehicles = fetch_vehicles()["vehicles"]

    total_hours = sum(
        depot["MechanicHours"]
        for depot in depots
    )

    result = optimize_tasks(
        vehicles,
        total_hours
    )

    Log(
        "backend",
        "info",
        "service",
        "Optimization completed successfully"
    )

    return {
        "success": True,
        "availableMechanicHours": total_hours,
        "maximumImpact": result["maximumImpact"],
        "selectedTaskCount": len(result["selectedTasks"]),
        "selectedTasks": result["selectedTasks"]
    }