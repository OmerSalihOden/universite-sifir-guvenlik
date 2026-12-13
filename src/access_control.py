
# ÜNİVERSİTE SIFIR GÜVEN 
# Üniversite Ağları İçin Erişim Kontrol Simülasyonu

users = {
    "ahmet": {
        "role": "student",
        "mfa": True,
        "device_trusted": True
    },
    "mehmet": {
        "role": "instructor",
        "mfa": True,
        "device_trusted": True
    },
    "ayse": {
        "role": "staff",
        "mfa": True,
        "device_trusted": True
    },
    "misafir": {
        "role": "guest",
        "mfa": True,
        "device_trusted": True
    }
}

permissions = {
    "student": [
        "view_own_grades",
        "view_course_schedule"
    ],
    "instructor": [
        "view_assigned_courses",
        "manage_assigned_grades"
    ],
    "staff": [
        "view_admin_records"
    ],
    "guest": [
        "view_public_information"
    ]
}


def check_access(username, action, record_owner=None):

    # Kullanıcı kayıtlı mı?
    if username not in users:
        return "RED: Kullanıcı bulunamadı."

    user = users[username]

    # MFA kontrolü
    if not user["mfa"]:
        return "RED: MFA doğrulaması başarısız."

    # Cihaz kontrolü
    if not user["device_trusted"]:
        return "RED: Cihaz güvenilir değil."

    # Rol yetkisi kontrolü
    if action not in permissions[user["role"]]:
        return "RED: Bu işlem için yetkiniz yok."

    # Öğrenci yalnızca kendi notunu görebilir
    if action == "view_own_grades":
        if record_owner != username:
            return "RED: Yalnızca kendi notlarınıza erişebilirsiniz."

    return "İZİN VERİLDİ: Erişim başarılı."


if __name__ == "__main__":
    print("ÜNİVERSİTE SIFIR GÜVEN")

    print("---------------------")

    print(
        "Ahmet kendi notları:",
        check_access("ahmet", "view_own_grades",
                     record_owner="ahmet")
    )

    print(
        "Ahmet başka öğrencinin notları:",
        check_access("ahmet", "view_own_grades",
                     record_owner="mehmet")
    )

    print(
        "Mehmet ders yönetimi:",
        check_access("mehmet", "manage_assigned_grades")
    )

    print(
        "Misafir idari kayıtlar:",
        check_access("misafir", "view_admin_records")
    )
