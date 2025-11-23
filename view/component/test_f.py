from datetime import datetime ,date,time,timedelta

from controller.medical_record_controller import find_all_medical_records


appointments = find_all_medical_records()

for appointment in appointments:
    print(appointment)