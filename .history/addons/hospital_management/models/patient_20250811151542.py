# hospital_management/models/patient.py
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class HospitalPatient(models.Model):
    _name = "hospital.patient"
    _description = "Patient"

    name = fields.Char(required=True)
    patient_ref = fields.Char(string="Patient Reference", copy=False)
    birth_date = fields.Date()
    gender = fields.Selection([('male','Male'),('female','Female'),('other','Other')], default='male')
    phone = fields.Char()
    email = fields.Char()
    address = fields.Text()
    appointment_ids = fields.One2many('hospital.appointment', 'patient_id', string="Appointments")
    age = fields.Integer(compute='_compute_age', store=True)

    @api.depends('birth_date')
    def _compute_age(self):
        for rec in self:
            if rec.birth_date:
                today = fields.Date.context_today(rec)
                rec.age = (fields.Date.from_string(today).year - fields.Date.from_string(rec.birth_date).year)
            else:
                rec.age = 0

    @api.model
    def create(self, vals):
        # simple auto-ref
        vals['patient_ref'] = vals.get('patient_ref') or self.env['ir.sequence'].next_by_code('hospital.patient') or '/'
        return super(HospitalPatient, self).create(vals)
