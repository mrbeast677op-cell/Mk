import re
import requests
import time

WEBHOOK_URL = "https://discord.com/api/webhooks/1553695909576048681/WBIxwqhb0rbgQyAnTGsrDNjEQRRUEqFMAgq4iOPpHfjKW6LONT9-__cj_kz9RRKTCbR4"

def extract_code(line):
    # استخراج الكود مع الحفاظ على الحروف الكبيرة والصغيرة كما هي في الملف
    match = re.search(r'(?:promos\.discord\.gg/|discord\.gift/|promotions/)([a-zA-Z0-9]+)', line)
    return match.group(1) if match else None

def send_to_webhook(code):
    # بناء الرابط المباشر الصحيح بالحروف الأصلية المأخوذة من ملفك
    full_url = f"https://promos.discord.gg/{code}"
    
    # تنسيق الرسالة بالشكل المطلوب تماماً مع كلمة Nitro Promo ورابط الصورة الصحيح
    embed = {
        "title": "Nitro Promo ",
        "description": f"||{full_url}||",
        "color": 12462314,
        "image": {
            "url": "https://cdn.discordapp.com/attachments/1553694803181436979/1553726622589395005/IMG_20260927_111724_239.png?ex=6aba4c2d&is=6ab8faad&hm=fa062b22fea351eb467729f99c177cb609ccd6b1dd85f56b55651c7034f494b2&"
        }
    }

    payload = {
        "embeds": [embed]
    }

    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
    except Exception:
        pass

def check_nitro(code):
    # الرابط الأصلي والـ Headers الخاصة بك حرفياً وبدون تغيير أي حرف لضمان الفحص
    api_url = f"https://discord.com/api/v10/entitlements/gift-codes/{code}?with_application=true&with_subscription_plan=true"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    try:
        res = requests.get(api_url, headers=headers, timeout=5)
        if res.status_code == 200:
            data = res.json()
            if data.get("uses", 0) >= data.get("max_uses", 1) or data.get("redeemed") is True:
                return "REDEEMED"
            return "WORKING"
        elif res.status_code == 404:
            return "EXPIRED/INVALID"
        elif res.status_code == 429:
            return "RATE_LIMITED"
    except Exception:
        pass

    return "FAILED"

with open("links.txt", "r") as f:
    lines = f.readlines()

print("=== بدء الفحص المباشر المستقر والمصحح بالكامل ===\n")

for line in lines:
    line = line.strip()
    if not line:
        continue
    
    code = extract_code(line)
    if code:
        status = check_nitro(code)
        print(f"[{status}] -> https://promos.discord.gg/{code}")
        
        if status == "WORKING":
            # تمرير الكود الأصلي بحروفه الصحيحة مباشرة إلى الوف هوك
            send_to_webhook(code)
        elif status == "RATE_LIMITED":
            print("(!) حظر مؤقت من ديسكورد، انتظار 15 ثانية...")
            time.sleep(15)
            
        time.sleep(3.5)  # تأخيرك القديم الآمن المستقر
