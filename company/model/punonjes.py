from datetime import date
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class CompanyEmployee(models.Model):
    _name = 'company.punonjes'
    _description = 'Punonjës'

    punonjes_code = fields.Char('Punonjës Code', required=True)
    emri = fields.Char(string="Emri", required=True)
    mosha = fields.Integer(string="Mosha")
    phone = fields.Char(string="Telefon")
    email = fields.Char(string='Email')
    gjinia = fields.Selection([
        ('femer', 'Femer'),
        ('mashkull', 'Mashkull'),
    ], string="Gjinia")
    data_punesimit = fields.Date(string='Data e Punësimit')
    active = fields.Boolean(string='Aktiv', default=True)
    role_id = fields.Many2one('company.role', string="Roli", required=True)

    # Lidhjet korrekte
    task_ids = fields.One2many('company.task', 'punonjes_id', string="Detyrat e caktuara")
    checklist_ids = fields.One2many('company.checklist', 'employee_id', string="Checklistat ditore")

    def get_today_checklist(self):
        """Kthen checklistën e sotme për punonjësin"""
        return self.env['company.checklist'].search([
            ('employee_id', '=', self.id),
            ('day_of_week', '=', date.today().strftime('%A').lower())
        ])

    def action_generate_checklist(self):
        """Gjeneron checklistat automatike sipas rolit të punonjësit (E Hënë - E Premte)"""
        for staff in self:
            templates = self.env['company.task'].search([('role_id', '=', staff.role_id.id)])
            if not templates:
                raise ValidationError(
                    "Nuk u gjetën detyra për rolin e punonjësit: %s" % staff.role_id.roli
                )
            days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday']
            for t in templates:
                for d in days:
                    exists = self.env['company.checklist'].search([
                        ('employee_id', '=', staff.id),
                        ('task_id', '=', t.id),
                        ('day_of_week', '=', d),
                    ], limit=1)
                    if not exists:
                        self.env['company.checklist'].create({
                            'employee_id': staff.id,
                            'task_id': t.id,
                            'day_of_week': d,
                            'pershkrimi': t.pershkrimi,
                        })
        return True

    def name_get(self):
        result = []
        for record in self:
            display_name = f"{record.emri} ({record.roli.emri})" if record.roli else record.emri
            result.append((record.id, display_name))
        return result
