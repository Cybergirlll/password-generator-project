import tkinter as tk
from tkinter import messagebox
import secrets
import string
import hashlib

# إعدادات
USER_DETAILS_FILEPATH = "users.txt"
PUNCTUATIONS = "@#$%&"
DEFAULT_PASSWORD_LENGTH = 12


# توليد كلمة مرور عشوائية
def generate_password(length=DEFAULT_PASSWORD_LENGTH):
    characters = string.ascii_letters + string.digits + PUNCTUATIONS
    return ''.join(secrets.choice(characters) for _ in range(length))


# تشفير كلمة المرور
def hash_password(pwd):
    pwd_bytes = pwd.encode('utf-8')
    return hashlib.sha256(pwd_bytes).hexdigest()


# حفظ بيانات المستخدم
def save_user(username, hashed_pwd):
    with open(USER_DETAILS_FILEPATH, "a") as f:
        f.write(f"{username} {hashed_pwd}\n")


# تسجيل مستخدم جديد
def register_user():
    username = username_entry.get()
    length = length_entry.get()

    # التحقق من الإدخالات
    if not username:
        messagebox.showerror("خطأ", "يرجى إدخال اسم المستخدم!")
        return
    try:
        length = int(length)
        if length < 8 or length > 16:
            raise ValueError
    except ValueError:
        messagebox.showwarning("تحذير",
                               f"طول كلمة المرور يجب أن يكون بين 8 و 16. سيتم إنشاء كلمة مرور بطول افتراضي ({DEFAULT_PASSWORD_LENGTH}).")
        length = DEFAULT_PASSWORD_LENGTH

    password = generate_password(length)
    hashed_password = hash_password(password)
    save_user(username, hashed_password)

    messagebox.showinfo("تم التسجيل", f"تم إنشاء المستخدم بنجاح.\nكلمة المرور هي: {password}")
    username_entry.delete(0, tk.END)
    length_entry.delete(0, tk.END)


# إنشاء واجهة المستخدم
root = tk.Tk()
root.title("تسجيل المستخدم")

# الحقول
tk.Label(root, text="اسم المستخدم:").grid(row=0, column=0, padx=10, pady=10)
username_entry = tk.Entry(root, width=30)
username_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="طول كلمة المرور (8-16):").grid(row=1, column=0, padx=10, pady=10)
length_entry = tk.Entry(root, width=30)
length_entry.grid(row=1, column=1, padx=10, pady=10)

# الأزرار
register_button = tk.Button(root, text="تسجيل", command=register_user)
register_button.grid(row=2, column=0, columnspan=2, pady=10)

# تشغيل التطبيق
root.mainloop()
