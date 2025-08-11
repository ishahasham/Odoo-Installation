from odoo import http
from odoo.http import request

class HospitalController(http.Controller):

    @http.route('/hospital/patients', auth='public', website=True)
    def list_patients(self, **kwargs):
        # Fetch all patients from your model
        patients = request.env['hospital.patient'].sudo().search([])
        
        # Render a simple HTML response
        html = "<h1>Hospital Patients</h1><ul>"
        for patient in patients:
            html += f"<li>{patient.name} (Age: {patient.age})</li>"
        html += "</ul>"
        return html
