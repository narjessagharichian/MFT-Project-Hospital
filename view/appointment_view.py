from tkinter import *

from view.component.table import Table
from view.component.label_and_entry import LabelAndEntry
from controller.appointment_controller import *
import tkinter.messagebox as msg


class AppointmentView:

    def save_click(self):
        data = save_appointment(self.patient.variable.get(), self.doctor.variable.get(),
                           self.appointment_date.variable.get(), self.status.variable.get())
        if data[0]:
            msg.showinfo("Save", f"Appointment Saved\n{data}")
            self.reset_form()
        else:
            msg.showerror("Save Error", f"Error\n{data[1]}")

    def edit_click(self):
        data = edit_appointment(self.id.variable.get(), self.patient.variable.get(), self.doctor.variable.get(),
                           self.appointment_date.variable.get(), self.status.variable.get())
        if data is not None:
            msg.showinfo("Edit", f"Appointment Edited\n{data}")
            self.reset_form()
        else:
            msg.showerror("Edit Error", f"Error\n{data}")

    def remove_click(self):
        data = remove_appointment_by_id(self.id.variable.get(), self.patient.variable.get(), self.doctor.variable.get(),
                           self.appointment_date.variable.get(), self.status.variable.get())
        if data is not None:
            msg.showinfo("Remove", f"Appointment Removed\n{data}")
            self.reset_form()
        else:
            msg.showerror("Remove Error", f"Error\n{data}")

    def select_table(self, selected_appointment):
        self.id.variable.set(selected_appointment[0])
        self.patient.variable.set(selected_appointment[1])
        self.doctor.variable.set(selected_appointment[2])
        self.appointment_date.variable.set(selected_appointment[3])
        self.status.variable.set(selected_appointment[4])

    def reset_form(self):
        self.id.variable.set(0)
        self.patient.variable.set("")
        self.doctor.variable.set("")
        self.appointment_date.variable.set("")
        self.status.variable.set("")
        appointment_list = find_all_appointments()
        self.table.refresh_table(appointment_list)

    def __init__(self, title, geometry):
        self.win = Tk()
        self.win.geometry(geometry)
        self.win.title(title)
        Label(self.win, text="Medical Appointments", font=("Arial", 20)).place(x=20, y=10)
        self.id = LabelAndEntry(self.win, "ID", 20, 80, data_type="int")
        self.patient = LabelAndEntry(self.win, "Patient", 20, 110, data_type="str")
        self.doctor = LabelAndEntry(self.win, "Doctor", 20, 140, data_type="str")
        self.appointment_date = LabelAndEntry(self.win, "Appointment date", 20, 170, data_type="str")
        self.status = LabelAndEntry(self.win, "Status", 20, 200, data_type="str")

        self.table = Table(self.win, ["ID", "Patient Name", "Doctor Name", "Appointment date", "Status"],
                           [20, 80, 80, 120, 90], 300, 50, self.select_table)

        Button(self.win, text="New", width=7, command=self.reset_form).place(x=20, y=310)
        Button(self.win, text="Save", width=7, command=self.save_click).place(x=20, y=280)
        Button(self.win, text="Edit", width=7, command=self.edit_click).place(x=90, y=280)
        Button(self.win, text="Remove", width=7, command=self.remove_click).place(x=160, y=280)

        self.win.mainloop()


#ui = AppointmentView("Medical Appointment View", "680x370")
