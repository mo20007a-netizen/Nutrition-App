import sys

def get_valid_float(prompt):
    """دالة للتأكد من أن المدخل رقمي وصحيح لتجنب ثغرات الإدخال الخاطئ"""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("⚠️ خطأ: يرجى إدخال رقم أكبر من الصفر.")
                continue
            return value
        except ValueError:
            print("⚠️ خطأ في الإدخال: يرجى إدخال أرقام فقط (مثال: 70.5).")

def calculate_nutrition():
    print("--- 🍎 مرحبًا بك في برنامج مساعد التغذية الذكي 🍎 ---")
    
    # 1. جمع البيانات مع معالجة الأخطاء
    weight = get_valid_float("📦 أدخل وزنك بالكيلوجرام: ")
    height = get_valid_float("📏 أدخل طولك بالسنتيمتر: ")
    age = get_valid_float("🎂 أدخل عمرك بالسنوات: ")
    
    print("\nالجنس:")
    print("1. ذكر")
    print("2. أنثى")
    gender_choice = input("👤 اختر (1 أو 2): ")

    # 2. حساب مؤشر كتلة الجسم (BMI)
    # المعادلة: الوزن / (الطول بالمتر)^2
    height_in_meters = height / 100
    bmi = weight / (height_in_meters ** 2)

    # 3. حساب معدل الأيض الأساسي (BMR) - معادلة Mifflin-St Jeor
    if gender_choice == '1':
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

    # 4. عرض النتائج
    print("\n" + "="*30)
    print(f"📊 نتائج تحليلك الغذائي:")
    print(f"✅ مؤشر كتلة الجسم (BMI): {bmi:.2f}")
    
    # تقييم الـ BMI
    if bmi < 18.5:
        print("💡 التقييم: نحافة")
    elif 18.5 <= bmi < 25:
        print("💡 التقييم: وزن مثالي")
    elif 25 <= bmi < 30:
        print("💡 التقييم: زيادة في الوزن")
    else:
        print("💡 التقييم: سمنة")

    print(f"🔥 احتياج جسمك الأساسي (BMR): {bmr:.2f} سعرة حرارية")
    print("="*30)

    # 5. توزيع الماكروز (بشكل تقريبي للصحة العامة)
    print("\n🥩 توزيع العناصر الغذائية المقترح (للمحافظة على الوزن):")
    protein = (bmr * 0.30) / 4  # 30% بروتين
    carbs = (bmr * 0.40) / 4    # 40% كربوهيدرات
    fats = (bmr * 0.30) / 9     # 30% دهون
    
    print(f"- البروتين: {protein:.1f} جرام")
    print(f"- الكربوهيدرات: {carbs:.1f} جرام")
    print(f"- الدهون: {fats:.1f} جرام")
    print("="*30)

if __name__ == "__main__":
    try:
        calculate_nutrition()
    except KeyboardInterrupt:
        print("\n\n👋 تم إغلاق البرنامج. وداعاً!")
        sys.exit()

