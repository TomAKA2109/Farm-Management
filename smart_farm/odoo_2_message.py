import xmlrpc.client
from odoo_config import URL, DB, USER, PASSWORD

def connect_odoo():
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(URL))
    uid = common.authenticate(DB, USER, PASSWORD, {})
    return uid

def send_message(uid, subject, content):
    models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(URL))
    
    partner_id = models.execute_kw(DB, uid, PASSWORD, 'res.users', 'read', [uid], {'fields': ['partner_id']})[0]['partner_id'][0]
    
    # Kịch bản: Tự động gửi một tin nhắn cảnh báo/nhắc nhở nội bộ
    msg_id = models.execute_kw(DB, uid, PASSWORD, 'mail.message', 'create', [{
        'subject': subject,
        'body': content,
        'model': 'res.partner',
        'res_id': partner_id,
        'message_type': 'comment'
    }])
    
    print(f"✅ Đã gửi tin nhắn thành công: '{subject}'")

if __name__ == '__main__':
    uid = connect_odoo()
    if uid:
        send_message(uid, "Cảnh báo Lịch Tưới Tiêu", "<b>Hệ thống:</b> Đã đến giờ bật bơm nước khu vực A. Vui lòng kiểm tra!")
    else:
        print("❌ Kết nối thất bại.")
