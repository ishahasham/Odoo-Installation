# hospital_management/models/appointment.py
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class HospitalAppointment(models.Model):
    _name = "hospital.appointment"
    _description = "Appointment"

    name = fields.Char(string="Appointment Ref", required=True, copy=False, default=lambda self: 'New')
    patient_id = fields.Many2one('hospital.patient', string="Patient", required=True)
    doctor_id = fields.Many2one('hospital.doctor', string="Doctor")
    date = fields.Datetime(required=True)
    state = fields.Selection([('draft','Draft'),('confirmed','Confirmed'),('done','Done'),('cancel','Cancelled')], default='draft')
    notes = fields.Text()

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            seq = self.env['ir.sequence'].next_by_code('hospital.appointment') or '/'
            vals['name'] = seq
        return super(HospitalAppointment, self).create(vals)

    def action_confirm(self):
        for rec in self:
            rec.state = 'confirmed'

    def action_done(self):
        for rec in self:
            rec.state = 'done'

    def action_cancel(self):
        for rec in self:
            rec.state = 'cancel'
