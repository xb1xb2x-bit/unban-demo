
from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>المنقذ التميمي</title>
<style>
* {box-sizing:border-box}
body {
  margin:0;
  background:#090909;
  color:white;
  font-family:Tahoma,Arial;
  text-align:center;
}
header {padding:35px 15px}
.logo {
  color:#d6ad50;
  font-size:30px;
  font-weight:bold;
}
main {
  max-width:500px;
  margin:35px auto;
  padding:25px;
}
h2 {color:#d6ad50}
p {color:#bbb;line-height:1.9}
input,select,button {
  width:100%;
  padding:14px;
  margin:10px 0;
  border-radius:9px;
  font-size:16px;
}
input,select {
  background:#171717;
  color:white;
  border:1px solid #80652d;
}
button {
  background:#d6ad50;
  border:0;
  color:#111;
  font-weight:bold;
  cursor:pointer;
}
.result {
  border:1px solid #80652d;
  border-radius:12px;
  padding:18px;
  margin-top:20px;
  line-height:1.9;
}
footer {color:#777;padding:25px}
</style>
</head>
<body>
<header>
<div class="logo">المنقذ التميمي</div>
<p>مساعدك لفهم مشكلة حظر حساب سناب شات</p>
</header>

<main>
<h2>فك الباند</h2>
<p>أدخل بيانات المشكلة لمعرفة الخطوات المناسبة لاستعادة حسابك.</p>

<form method="POST">
<input name="username" placeholder="اسم مستخدم سناب شات" required>

<select name="ban" required>
<option value="">اختر نوع الحظر</option>
<option value="temporary">حظر مؤقت</option>
<option value="permanent">حظر دائم</option>
<option value="login">مشكلة تسجيل دخول</option>
<option value="unknown">لا أعرف نوع الحظر</option>
</select>

<button type="submit">ابدأ فحص المشكلة</button>
</form>

{% if result %}
<div class="result">
<h3>نتيجة الفحص</h3>
{{ result }}
</div>
{% endif %}
</main>

<footer>المنقذ التميمي © 2026</footer>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        ban = request.form.get("ban", "")

        if not username:
            result = "يرجى إدخال اسم المستخدم."
        elif ban == "temporary":
            result = "يبدو أن المشكلة حظر مؤقت. راجع تعليمات سناب الرسمية وانتظر انتهاء مدة الحظر."
        elif ban == "permanent":
            result = "قد يكون الحساب محظوراً نهائياً. تحقق من إمكانية الاستئناف من تطبيق سناب شات."
        elif ban == "login":
            result = "تحقق من اسم المستخدم وكلمة المرور وحاول استخدام خيار استعادة الحساب."
        else:
            result = "راجع رسالة الخطأ التي تظهر لك في سناب شات لتحديد نوع المشكلة."

        result += "<br><br>تنبيه: الموقع لا يستطيع إزالة الحظر تلقائياً ولا يضمن قبول الاستئناف."

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run()
