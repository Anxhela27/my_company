from odoo import models, fields, api
from odoo.exceptions import ValidationError


class CompanyKitchen(models.Model):
    _name = 'company.role'
    _description = 'Rolet ne Kuzhine'

    role_code=fields.Char(string='Role Code',required=True)
    roli = fields.Selection([
        ('kuzhinier', 'Kuzhinier'),
        ('sanitare', 'Punonjese Sherbimi (Sanitare)'),
        ('asistente', 'Asistente Administrative'),
        ('menaxher', 'Menaxher i BNJ')
    ], string="Roli", required=True)
    name = fields.Char(string="Emri i detyrës", required=True)
    pershkrimi = fields.Text(string="Pershkrimi")
    punonjes_id=fields.One2many('company.punonjes','role_id',string="Punonjes")
    task_ids = fields.One2many('company.task', 'role_id', string="Detyrat")
    task_count = fields.Integer(string="Nr. Detyrave", compute='_compute_task_count', store=True)

    @api.model
    def create_checklist_for_staff(self, staff_id):
        """Funksion për të gjeneruar detyrat automatike për një punonjës sipas rolit të tij"""
        staff = self.env['company.punonjes'].browse(staff_id)
        if not staff:
            raise ValidationError("Punonjësi nuk ekziston!")
        templates = self.search([('roli', '=', staff.role_id.roli)])
        days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday']
        for task in templates:
            for day in days:
                self.env['company.checklist'].create({
                    'name': task.name,
                    'employee_id': staff.id,
                    'day_of_week': day,
                })

    @api.depends('task_ids')
    def _compute_task_count(self):
        for rec in self:
            rec.task_count = len(rec.task_ids or [])

    def name_get(self):
        result = []
        for rec in self:
            display = f"{rec.role_code or ''} - {rec.roli or rec.name}"
            result.append((rec.id, display))
        return result
