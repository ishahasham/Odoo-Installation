# hospital_management/__manifest__.py
{
    "name": "Hospital Management",
    "version": "1.0.0",
    "summary": "Basic Hospital Management: patients, doctors, appointments, prescriptions, billing",
    "description": "Manage patients, doctors, appointments, prescriptions, and billing within Odoo.",
    "author": "Isha Hasham",
    "category": "Hospital",
    "depends": ["base"],
   "data": [
    "security/hospital_security.xml",
    "security/ir.model.access.csv",

    # Load actions before menus
    "views/patient_view.xml",
    "views/doctor_view.xml",
    "views/appointment_view.xml",

    # Menus last
    "views/menu.xml",
],



    "installable": True,
    "application": True,
    'auto_install': False,
    "license": "LGPL-3",
}
