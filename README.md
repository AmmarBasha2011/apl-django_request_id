Last updated: 2026-12-05

# مكتبة django_request_id للغة APL

مكتبة request_id للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `request_id`.

## التثبيت

```
عمار مكتبة تحميل django_request_id
```

أو من داخل مشروعك:

```apl
استورد request_id
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `request_id`، فلازم تكون متسطبة:

```
pip install django-request-id
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 7، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريكويست_يد_ابس_ريكويست_يد_إعداد` | `request_id.apps.RequestIdConfig` | دالة |
| `ريكويست_يد_تسجيل_ريكويست_يد_صفّي` | `request_id.logging.RequestIdFilter` | دالة |
| `ريكويست_يد_تسجيل_ريكويست_يد_صفّي_صفّي` | `request_id.logging.RequestIdFilter.filter` | دالة |
| `ريكويست_يد_تيمبلاتيتاجس_ريكويست_يد_جلب_ريكويست_يد` | `request_id.templatetags.request_id.get_request_id` | دالة |
| `ريكويست_يد_جلب_كورينت_ريكويست_يد` | `request_id.get_current_request_id` | دالة |
| `ريكويست_يد_جينيرات_ريكويست_يد` | `request_id.generate_request_id` | دالة |
| `ريكويست_يد_وسجي_أضف_ريكويست_يد_هيدير_ميدليوار` | `request_id.wsgi.AddRequestIdHeaderMiddleware` | دالة |
| `ريكويست_يد_ديفاولتس_افتراضي_ريكويست_ID_هيدير_NAME` | `request_id.defaults.DEFAULT_REQUEST_ID_HEADER_NAME` | ثابت |
| `ريكويست_يد_وسجي_أضف_ريكويست_يد_هيدير_ميدليوار_هيدير_NAME` | `request_id.wsgi.AddRequestIdHeaderMiddleware.HEADER_NAME` | ثابت |
| `ريكويست_يد_وسجي_افتراضي_ريكويست_ID_هيدير_NAME` | `request_id.wsgi.DEFAULT_REQUEST_ID_HEADER_NAME` | ثابت |
