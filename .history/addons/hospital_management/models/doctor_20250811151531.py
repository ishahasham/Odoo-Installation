# hospital_management/models/doctor.py
from odoo import models, fields, api

class HospitalDoctor(models.Model):
    _name = "hospital.doctor"
    _description = "Doctor"

    name = fields.Char(required=True)
    user_id = fields.Many2one('res.users', string="Related User")
    department_id = fields.Many2one('hospital.department', string="Department")
    specialty = fields.Char()
    phone = fields.Char()
    email = fields.Char()
    appointment_ids = fields.One2many('hospital.appointment', 'doctor_id', string="Appointments")

    @api.model
    def name_search(self, name, args=None, operator='ilike', limit=100):
        # optional: search by name or specialty
        args = args or []
        domain = args + ['|', ('name', operator, name), ('specialty', operator, name)]
        return super(HospitalDoctor, self).name_search(name, domain, operator=operator, limit=limit)
