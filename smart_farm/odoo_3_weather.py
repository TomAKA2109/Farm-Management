import xmlrpc.client
import requests
from odoo_config import URL, DB, USER, PASSWORD

def connect_odoo():
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(URL))
    return common.authenticate(DB, USER, PASSWORD, {})

def fetch_weather_and_log(uid):
    # Kịch bản: Lấy dữ liệu thời tiết từ API bên thứ 3 và đẩy vào Odoo
    print("Đang lấy dữ liệu thời tiết từ API mở...")
    
    # Dùng Open-Meteo API (không cần API key để demo)
    api_url = "https://api.open-meteo.com/v1/forecast?latitude=10.82&longitude=106.63&current_weather=true"
    response = requests.get(api_url)
    
    if response.status_code == 200:
        data = response.json()['current_weather']
        temp = data['temperature']
        wind = data['windspeed']
        
        print(f"☁️ Thời tiết hiện tại: {temp}°C, Gió: {wind} km/h")
        
        # Ghi log thời tiết vào Odoo
        models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(URL))
        partner_id = models.execute_kw(DB, uid, PASSWORD, 'res.users', 'read', [uid], {'fields': ['partner_id']})[0]['partner_id'][0]
        
        log_content = f"<b>Cập nhật Thời tiết Tự động:</b><br/>Nhiệt độ ngoài trời: {temp}°C<br/>Tốc độ gió: {wind} km/h"
        
        models.execute_kw(DB, uid, PASSWORD, 'mail.message', 'create', [{
            'body': log_content,
            'model': 'res.partner',
            'res_id': partner_id,
            'message_type': 'notification'
        }])
        print("✅ Đã lưu log thời tiết vào hệ thống Odoo.")
    else:
        print("❌ Lỗi khi lấy dữ liệu API thời tiết.")

if __name__ == '__main__':
    uid = connect_odoo()
    if uid:
        fetch_weather_and_log(uid)
    else:
        print("❌ Kết nối Odoo thất bại.")
