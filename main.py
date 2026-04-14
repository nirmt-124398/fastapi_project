from fastapi import FastAPI, HTTPException,Path,Query
import json
from models import Patient,PatientUpdate

app = FastAPI()

def load_data():
    with open("patients.json", "r") as f:
        data = json.load(f)
        return data
    
def add_patient(data: dict):
    with open('patients.json', 'w') as f:
        json.dump(data, f, indent=4)
    
@app.get("/")
def helloWorld():
    return {"message":"Patient Management System"}

@app.get("/about")
def about():
    return {"about":"This is a simple Patient Management System developed by Nirmit Rampal ..."}

@app.get("/view")
def get_patients():
    data = load_data()

    return data

@app.get("/patients/{patients_id}")
def get_patient(patients_id : int = Path(..., description="ID of patients in DB", example="1")):
    # load all the data
    data = load_data()
    for patient in data:
        if patient["id"] == patients_id:
            return patient
        
    return {"error":"Patient not found"}

@app.get("/sort")
def sort_parameters(sort_by: str = Query(... , description="Returns query in sorted order"),
                    order: str = Query("asc",description='sort by asc or desc')):
    
    if sort_by not in ["height","weight","bmi"]:
       raise HTTPException(status_code=400,detail="Chose value from only ['height','weight','bmi']")
    
    if order not in ["asc","desc"]:
       raise HTTPException(status_code=400,detail="Chose value from only ['height','weight','bmi']")
    
    data = load_data()
    order_details = True if order == "desc" else False
    sorted_list = sorted(data,key=lambda x: x.get(sort_by,0),reverse=order_details)

    return sorted_list

@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()
    new_id = max([p["id"] for p in data]) + 1 if data else 1
    patient.id = new_id
    data.append(patient.model_dump())
    add_patient(data)
    return {"message":"Patient created successfully","patient":patient}

@app.put("/update/{patients_id}")
def update_patient_info(patients_id: int = Path(...,description="Update Patients information."), patient_update: PatientUpdate = None):  
    data = load_data()

    patient_idx = next((index for (index, p) in enumerate(data) if p["id"] == patients_id), None)
    
    if patient_idx is None:
        raise HTTPException(status_code=404, detail="Patient not found")

    existing_patient = data[patient_idx]
    updated_patient = patient_update.model_dump(exclude_unset=True)
    existing_patient.update(updated_patient)

    data[patient_idx] = existing_patient
    add_patient(data)

    return {"message":"Patient information updated successfully","patient":existing_patient}

@app.delete("/delete/{patients_id}")
def delete_patient(patients_id: int = Path(...,description="Delete patient from database")):
    data = load_data()
    patient_idx = next((index for (index, p) in enumerate(data) if p["id"] == patients_id), None)
    
    if patient_idx is None:
        raise HTTPException(status_code=404, detail="Patient not found")

    deleted_patient = data.pop(patient_idx)
    add_patient(data)

    return {"message":"Patient deleted successfully","patient":deleted_patient}