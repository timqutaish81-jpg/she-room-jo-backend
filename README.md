# SHE ROOM JO Backend 🛒

منصة أتمتة ذكية لإدارة البيانات والعمليات مع تكامل مباشر مع Airtable و Zapier

## الميزات الرئيسية ✨

- ✅ **FastAPI Server** - خادم ويب عالي الأداء وجاهز للإنتاج
- 📨 **Webhook Handler** - استقبال البيانات من Facebook وقنوات أخرى
- 🧹 **Text Cleaning** - تنظيف وتصحيح النصوص تلقائياً
- 🔄 **Data Validation** - التحقق الصارم من البيانات باستخدام Pydantic
- 🚀 **Zapier Integration** - ترحيل البيانات للأتمتة المركزية
- 📊 **Airtable Sync** - تحديث جداول Airtable تلقائياً
- 💰 **Profit Calculation** - حساب الأرباح (Net_Profit) ديناميكياً

## البنية الهيكلية 🏗️

```
she-room-jo-backend/
├── main.py                 # نقطة الدخول الرئيسية
├── requirements.txt        # المكتبات المطلوبة
├── .env.example           # مثال على ملف المتغيرات
├── app/
│   ├── routers/
│   │   ├── health.py      # فحوصات الصحة
│   │   ├── webhook.py     # معالج الـ Webhooks
│   │   └── airtable.py    # تكامل Airtable
│   └── __init__.py
└── README.md
```

## التثبيت والإعداد 🚀

### 1. استنساخ المشروع
```bash
git clone https://github.com/timqutaish81-jpg/she-room-jo-backend.git
cd she-room-jo-backend
```

### 2. تثبيت المكتبات
```bash
pip install -r requirements.txt
```

### 3. إعداد المتغيرات
```bash
cp .env.example .env
# ثم عدّل ملف .env ببيانات مشروعك
```

### 4. تشغيل الخادم
```bash
python main.py
```

سيكون الخادم متاحاً على: `http://localhost:8000`

## المسارات الرئيسية 🛣️

### Health Check
```
GET /api/v1/health/
```

### Webhook - استقبال البيانات من Facebook
```
POST /api/v1/webhooks/facebook
```

**مثال على الطلب:**
```json
{
  "sender_id": "user_123",
  "message": "مرحبا، أريد شراء منتج",
  "platform": "facebook",
  "metadata": {}
}
```

### احصائيات الأرباح
```
GET /api/v1/airtable/profit-summary
```

### الأسعار
```
GET /api/v1/airtable/prices
```

## عملية الأتمتة 🤖

### الخطوة 1️⃣: استقبال البيانات
- Facebook Webhook → تطبيقك

### الخطوة 2️⃣: تنظيف والتحقق
- تنظيف النصوص
- التحقق من صحة البيانات (Validation)

### الخطوة 3️⃣: الترحيل إلى Zapier
- إرسال البيانات المصححة إلى Zapier Webhook

### الخطوة 4️⃣: تحديث Airtable
- Zapier يحدث جداول Airtable تلقائياً
- حساب الأرباح (Net_Profit) ديناميكياً

```
Facebook → Webhook → Validation → Zapier → Airtable 📊
```

## متغيرات البيئة 🔐

اضبط ملف `.env` بالقيم التالية:

```env
# Zapier Webhook URL (من إعدادات Zapier)
ZAPIER_WEBHOOK_URL=https://hooks.zapier.com/hooks/catch/XXXXX/XXXXX/

# Airtable Configuration
AIRTABLE_API_KEY=your_api_key
AIRTABLE_BASE_ID=your_base_id
AIRTABLE_TABLE_NAME=your_table_name

# Server
ENVIRONMENT=production
DEBUG=False
```

## توثيق API 📖

بعد تشغيل الخادم، توثيق كامل للـ API متاح على:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## الترخيص 📄

هذا المشروع مرخص تحت MIT License

## الدعم والتواصل 💬

للمساعدة والاستفسارات:
- GitHub Issues: https://github.com/timqutaish81-jpg/she-room-jo-backend/issues
- البريد الإلكتروني: support@sheroom.jo

---

**تم التطوير بواسطة**: GitHub Copilot  
**آخر تحديث**: 29 مايو 2026  
**الإصدار**: 1.0.0
