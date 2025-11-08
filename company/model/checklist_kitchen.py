from odoo import models, fields, api
from odoo.exceptions import ValidationError


class KitchenChecklist(models.Model):
    _name = 'company.checklist'
    _description = 'Checklistat Ditore për Punonjësit'

    employee_id = fields.Many2one('company.punonjes', string='Punonjësi', required=True)
    task_id = fields.Many2one('company.task', string='Detyra', required=True)
    status = fields.Selection([
        ('pending', 'Në pritje'),
        ('done', 'Përfunduar')
    ], string='Statusi', default='pending')
    pershkrimi = fields.Text(string='Përshkrimi')
    notes = fields.Text(string='Shënime')
    day_of_week = fields.Selection([
        ('monday', 'E Hënë'),
        ('tuesday', 'E Martë'),
        ('wednesday', 'E Mërkurë'),
        ('thursday', 'E Enjte'),
        ('friday', 'E Premte')
    ], string="Dita e javës", required=True)

    is_done = fields.Boolean(string="E kryer", default=False)
    date_checked = fields.Datetime(string="Data e verifikimit", readonly=True)

    @api.onchange('is_done')
    def _onchange_is_done(self):
        """Vendos automatikisht datën kur shënohet si e kryer"""
        if self.is_done:
            self.date_checked = fields.Datetime.now()
            self.status = 'done'
        else:
            self.status = 'pending'

    @api.model
    def bulk_mark_done_for_staff_day(self, staff_id, day):
        """Markon si 'done' të gjitha checklist-et e një punonjësi për një ditë të caktuar"""
        if not staff_id or not day:
            raise ValidationError("Duhet ID e stafit dhe dita.")
        recs = self.search([
            ('employee_id', '=', staff_id),
            ('day_of_week', '=', day)
        ])
        recs.write({'is_done': True, 'date_checked': fields.Datetime.now(), 'status': 'done'})
        return True
