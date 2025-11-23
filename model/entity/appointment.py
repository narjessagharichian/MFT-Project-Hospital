from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship

from model.entity.base import Base


class Appointment(Base):
    __tablename__ = 'appointments'

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey('patients.id'))
    doctor_id = Column(Integer, ForeignKey('doctors.id'))
    appointment_date = Column(Date)
    status = Column(String(30))

    patient = relationship("Patient")
    doctor = relationship("Doctor")

    def __init__(self, patient, doctor, appointment_date, status):
        self.id = None
        self.patient = patient
        self.doctor = doctor
        self.appointment_date = appointment_date
        self.status = status
