# DETR Object Detection & Counting

[English](#english) | [فارسی](#fa)

<a id="english"></a>
## English

Pretrained DETR with ResNet-50 detects objects; OpenCV draws boxes and Counter counts labels. Still-image detection, not tracking.

This is a refactored educational prototype using pretrained models; no model training or production deployment is claimed.

### Installation (each repository separately)
Use 64-bit Python 3.11 (recommended baseline, not a tested compatibility guarantee), Git optionally, and internet access. Download this repository using **Code → Download ZIP**, extract it, then open a terminal in the folder containing `requirements.txt`. Do not run from inside the ZIP.

Windows PowerShell:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
If activation is blocked, use `.\.venv\Scripts\python.exe` instead of `python` in every command, without changing execution policy.

Linux / macOS:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
On Debian/Ubuntu install the matching Python venv package if needed. Check `python --version` and `python -m pip --version` if imports fail. Dependencies are compatibility ranges, not an experimentally validated lockfile.

### Model prerequisites
Internet and free disk space for the first Hugging Face model download. CPU inference works in principle; GPU is optional. Install matching PyTorch/torchvision builds from https://pytorch.org/get-started/locally/ if the default installation fails.

### Run
```bash
python app.py
```
Open the local URL printed by Gradio (usually http://127.0.0.1:7860). Keep the terminal running; Ctrl+C stops it. If the port is occupied, stop the other instance or use the URL actually printed. This is a local prototype, not a deployed public service.

### Test and troubleshooting
Upload `examples/bus.jpg`, set threshold to 0.9, then Submit. The original notebook recorded 3 cars, 1 bus and 1 person; the updated run may differ. Lower threshold to show more candidate detections. Check output image and JSON counts. For missing model/timm errors check internet and dependencies; for torch/torchvision operator errors install matching builds; for `libGL.so.1` on Linux use the headless OpenCV package in requirements (avoid installing both OpenCV variants). No detection can be a valid result at a high threshold. No mAP benchmark has been performed.

### Repository layout
- `app.py` — application entry point and pipeline
- `requirements.txt` — Python dependencies
- `README.md` — bilingual setup and usage
- `docs/` — demo instructions and real screenshots after testing
- `tests/` — offline structural checks
- `.gitignore` — excludes credentials and local environments


### Demo and validation
After a successful run save a real screenshot or recording as `docs/detection-result.png`. See [demo guide](docs/README.md). No fabricated result is supplied. Run `python -m unittest discover -s tests -v` for offline structure checks; these do not validate model inference. Full dependency installation and end-to-end execution remain unverified.

### References and attribution
Model: https://huggingface.co/facebook/detr-resnet-50. Refactored from the original course exercise; add course author/source and verify rights before public release. No blanket license is asserted for third-party assets.

---
<a id="fa"></a>
## فارسی

مدل آماده DETR با ResNet-50 اشیاء را تشخیص می‌دهد؛ OpenCV کادر رسم می‌کند و Counter تعداد کلاس‌ها را می‌شمارد. این پروژه ردیابی ویدئویی نیست.

نمونه اولیه بازآرایی‌شده آموزشی با مدل آماده است؛ آموزش مدل توسط توسعه‌دهنده یا استقرار تولیدی ادعا نمی‌شود.

### نصب و راه‌اندازی مستقل
پایتون ۳٫۱۱ نسخه ۶۴ بیتی پیشنهاد می‌شود (سازگاری کامل هنوز تست نشده). از گزینه Code → Download ZIP در گیت‌هاب فایل را بگیرید، استخراج کنید و ترمینال را در پوشه حاوی `requirements.txt` باز کنید. اینترنت لازم است.

ویندوز (PowerShell):
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
اگر فعال‌سازی مسدود شد، به جای `python` در تمام دستورات از `.\.venv\Scripts\python.exe` استفاده کنید؛ نیازی به تغییر سیاست امنیتی نیست.

لینوکس و مک:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
در اوبونتو در صورت نیاز بسته venv متناسب با نسخه پایتون را نصب کنید. برای خطای Import مسیر `python -m pip --version` را بررسی کنید. نسخه وابستگی‌ها بازه پیشنهادی هستند و قفل آزمایش‌شده محسوب نمی‌شوند.

### پیش‌نیاز مدل
برای دانلود اولیه مدل Hugging Face اینترنت و فضای دیسک لازم است. GPU اختیاری است. اگر نصب torch و torchvision ناسازگار بود نسخه‌های هماهنگ را طبق https://pytorch.org/get-started/locally/ نصب کنید.

### اجرا
```bash
python app.py
```
آدرس محلی چاپ‌شده در ترمینال (معمولاً http://127.0.0.1:7860) را در مرورگر باز کنید. ترمینال باید فعال بماند؛ Ctrl+C برنامه را متوقف می‌کند. اگر پورت اشغال است نمونه قبلی را ببندید یا آدرس چاپ‌شده را باز کنید. این نسخه سرویس عمومی مستقرشده نیست.

### تست و رفع خطا
عکس `examples/bus.jpg` را وارد و آستانه را ۰٫۹ تنظیم کنید. خروجی ثبت‌شده اولیه سه خودرو، یک اتوبوس و یک انسان بود؛ نتیجه نسخه جدید ممکن است متفاوت باشد. با کاهش آستانه تعداد تشخیص‌های احتمالی بیشتر می‌شود. تصویر و JSON را بررسی کنید. برای خطای دانلود یا timm اینترنت و وابستگی‌ها، برای ناسازگاری torch/torchvision نسخه‌های هماهنگ و برای خطای libGL بسته headless را بررسی کنید (دو نسخه OpenCV را همزمان نصب نکنید). خروجی خالی در آستانه بالا الزاماً خطا نیست. mAP ارزیابی نشده است.

### ساختار فایل‌ها
- `app.py`: نقطه شروع و منطق برنامه
- `requirements.txt`: وابستگی‌های پایتون
- `README.md`: راهنمای دوزبانه
- `docs/`: راهنمای دمو و محل خروجی واقعی
- `tests/`: تست ساختاری آفلاین
- `.gitignore`: جلوگیری از انتشار توکن و محیط مجازی


### دمو و وضعیت اعتبارسنجی
پس از اجرای موفق فایل `docs/detection-result.png` را ذخیره کنید. [راهنمای تهیه دمو](docs/README.md). هیچ خروجی ساختگی درج نشده است. برای تست ساختاری `python -m unittest discover -s tests -v` را اجرا کنید؛ این تست صحت عملکرد مدل را ثابت نمی‌کند. نصب کامل وابستگی‌ها و اجرای انتهابه‌انتها هنوز تأیید نشده‌اند.

### منابع و حقوق انتشار
مدل: https://huggingface.co/facebook/detr-resnet-50. پروژه از تمرین آموزشی بازآرایی شده است؛ پیش از انتشار نام منبع آموزشی و مجوز استفاده از کد و تصاویر را بررسی و درج کنید.
