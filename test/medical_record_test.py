from model.entity.medical_record import MedicalRecord
from model.entity.patient import Patient
from controller.medical_record_controller import save_record
patient = Patient("Arshia", "Fadaie", "21", "male", 981442567, "2025-01-01")
patient.id = 2
print(patient)

medical_record = MedicalRecord(patient, "Brain", "Surgery", "2025-01-03")

save_record(2, "Brain1", "Surgery", "2025-01-02")