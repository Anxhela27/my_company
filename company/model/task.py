from odoo import models, fields, api
from odoo.exceptions import ValidationError


class CompanyTask(models.Model):
    _name = 'company.task'
    _description = 'Detyrat per rolet'

    task_code=fields.Char(string="Kodi taskut",required=True)
    emri = fields.Char(string="Task", required=True)
    pershkrimi = fields.Text(string="Pershkrimi")
    role_id = fields.Many2one('company.role', string="Roli", required=True)
    checklist_ids=fields.One2many('company.checklist','task_id', string="Detyrat e Caktuara",readonly=True)
    punonjes_id=fields.Many2one('company.punonjes',string="Punonjes",required=True)

    def name_get(self):
        result = []
        for record in self:
            display_name = record.emri
            result.append((record.id, display_name))
        return result