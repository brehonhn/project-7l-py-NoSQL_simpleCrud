# main.py
from pymongo import MongoClient
from bson.objectid import ObjectId

# اتصال به MongoDB (در اینجا فرض شده MongoDB لوکال نصب است)
client = MongoClient("mongodb://localhost:27017/")

# انتخاب دیتابیس و کالکشن
db = client["example_db"]
collection = db["users"]

# ---------- CREATE ----------
def create_user(name, age, email):
    user = {"name": name, "age": age, "email": email}
    result = collection.insert_one(user)
    print(f"✅ User inserted with ID: {result.inserted_id}")

# ---------- READ ----------
def read_all_users():
    users = collection.find()
    print("\n--- All Users ---")
    for user in users:
        print(user)

def find_user_by_email(email):
    user = collection.find_one({"email": email})
    if user:
        print(f"🔍 Found user: {user}")
    else:
        print("❌ User not found.")

# ---------- UPDATE ----------
def update_user_email(old_email, new_email):
    result = collection.update_one(
        {"email": old_email},
        {"$set": {"email": new_email}}
    )
    if result.matched_count > 0:
        print(f"✏️ Email updated from {old_email} to {new_email}")
    else:
        print("❌ No user found with that email.")

# ---------- DELETE ----------
def delete_user_by_email(email):
    result = collection.delete_one({"email": email})
    if result.deleted_count > 0:
        print(f"🗑️ User with email {email} deleted.")
    else:
        print("❌ No user found to delete.")

# ---------- تست عملیات CRUD ----------
if __name__ == "__main__":
    # ایجاد کاربر
    create_user("Ali Rezaei", 28, "ali@example.com")
    create_user("Sara Mohammadi", 32, "sara@example.com")

    # خواندن همه کاربران
    read_all_users()

    # جستجوی کاربر با ایمیل
    find_user_by_email("ali@example.com")

    # بروزرسانی ایمیل
    update_user_email("ali@example.com", "ali.new@example.com")

    # حذف کاربر
    delete_user_by_email("sara@example.com")

    # لیست نهایی
    read_all_users()

    # بستن اتصال (اختیاری ولی توصیه‌شده در محیط تولید)
    client.close()