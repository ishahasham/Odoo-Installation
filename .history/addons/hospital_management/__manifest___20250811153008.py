# hospital_management/__manifest__.py
{
    "name": "Hospital Management",
    "version": "1.0.0",
    "summary": "Basic Hospital Management: patients, doctors, appointments, prescriptions, billing",
    "description": "Simple hospital management module for Odoo",
    "author": "Isha Hasham",
    "category": "Hospital",
    "depends": ["base"],
    "data": [
        "security/hospital_security.xml",
        "security/ir.model.access.csv",

        # Load action definitions first
        "views/patient_view.xml",
        "views/doctor_view.xml",
        "views/appointment_view.xml",

        # Then load menus
        "views/menu.xml",
    ],
    "installable": True,
    "application": True,
}
