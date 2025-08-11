# hospital_management/models/prescription.py
from odoo import models, fields

class HospitalPrescription(models.Model):
    _name = "hospital.prescription"
    _description = "Prescription"

    name = fields.Char(required=True, default="New")
    appointment_id = fields.Many2one('hospital.appointment', string="Appointment")
    patient_id = fields.Many2one('hospital.patient', string="Patient")
    doctor_id = fields.Many2one('hospital.doctor', string="Doctor")
    notes = fields.Text()
    medicine_lines = fields.One2many('hospital.prescription.line', 'prescription_id', string="Medicines")
