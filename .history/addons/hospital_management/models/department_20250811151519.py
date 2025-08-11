# hospital_management/models/department.py
from odoo import models, fields

class HospitalDepartment(models.Model):
    _name = "hospital.department"
    _description = "Hospital Department"

    name = fields.Char(required=True)
    code = fields.Char()
    note = fields.Text()
    doctor_ids = fields.One2many("hospital.doctor", "department_id", string="Doctors")
