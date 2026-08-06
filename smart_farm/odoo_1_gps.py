import xmlrpc.client
import time
from odoo_config import URL, DB, USER, PASSWORD

def connect_odoo():
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(URL))
    uid = common.authenticate(DB, USER, PASSWORD, {})
    if not uid:
        print("❌ Đăng nhập thất bại. Hãy kiểm tra lại odoo_config.py!")
        exit()
    print("✅ Kết nối Odoo thành công!")
    return uid

def update_gps(uid, latitude, longitude):
    models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(URL))
    
    # Kịch bản: Ghi nhận vị trí GPS của điện thoại vào phần ghi chú (Log Note) của tài khoản Admin (Partner)
    # Lấy ID của đối tác (Partner) tương ứng với user đang đăng nhập
    partner_id = models.execute_kw(DB, uid, PASSWORD, 'res.users', 'read', [uid], {'fields': ['partner_id']})[0]['partner_id'][0]
    
    message_body = f"📍 <b>Cập nhật vị trí điện thoại:</b><br/>Vĩ độ: {latitude}<br/>Kinh độ: {longitude}<br/>Thời gian: {time.ctime()}"
    
    # Tạo một tin nhắn (Log Note) vào hồ sơ của Partner
    msg_id = models.execute_kw(DB, uid, PASSWORD, 'mail.message', 'create', [{
        'body': message_body,
        'model': 'res.partner',
        'res_id': partner_id,
        'message_type': 'notification'
    }])
    
    print(f"✅ Đã ghi nhận vị trí GPS lên hệ thống (Message ID: {msg_id})")

if __name__ == '__main__':
    uid = connect_odoo()
    
    # Giả lập dữ liệu GPS lấy từ điện thoại (ví dụ: Tọa độ Hồ Chí Minh)
    lat = 10.762622
    lon = 106.660172
    
    print(f"Đang gửi tọa độ ({lat}, {lon}) lên Odoo...")
    update_gps(uid, lat, lon)
