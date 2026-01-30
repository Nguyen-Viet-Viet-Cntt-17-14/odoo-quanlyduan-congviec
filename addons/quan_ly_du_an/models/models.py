from odoo import models, fields, api

# --- MODEL QUẢN LÝ DỰ ÁN ---
class DuAn(models.Model):
    _name = 'quanly.duan'        # Tên định danh trong DB (dùng dấu chấm)
    _description = 'Quản lý Dự án'

    name = fields.Char(string="Tên dự án", required=True)
    description = fields.Text(string="Mô tả dự án")
    start_date = fields.Date(string="Ngày bắt đầu")
    
    # Liên kết: 1 Dự án chứa nhiều Công việc
    # 'quanly.congviec': Tên model con
    # 'duan_id': Tên field liên kết nằm ở bảng con
    congviec_ids = fields.One2many('quanly.congviec', 'duan_id', string="Danh sách công việc")


# --- MODEL QUẢN LÝ CÔNG VIỆC ---
class CongViec(models.Model):
    _name = 'quanly.congviec'    # Tên định danh trong DB
    _description = 'Quản lý Công việc'

    name = fields.Char(string="Tên công việc", required=True)
    deadline = fields.Date(string="Hạn chót")
    trang_thai = fields.Selection([
        ('moi', 'Mới'),
        ('dang_lam', 'Đang làm'),
        ('hoan_thanh', 'Hoàn thành')
    ], string="Trạng thái", default='moi')

    # Liên kết: 1 Công việc thuộc về 1 Dự án
    # 'quanly.duan': Tên model cha
    duan_id = fields.Many2one('quanly.duan', string="Thuộc Dự án", required=True)