import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')
    print(f"\n✅ تم استلام البيانات: {email} | {password}\n")
    return "<h1>تم تسجيل الدخول بنجاح!</h1>"

if __name__ == '__main__':
    # الاستضافة بتحدد البورت بنفسها
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
