from model.da.da import DataAccess
from model.entity.patient import Patient


patient = Patient("Arshia", "Fadaie", "21", "male",981442567 ,"2025-1-20")
patient_da = DataAccess(Patient)
patient_da.save(patient)
patient.show_patient_info()
