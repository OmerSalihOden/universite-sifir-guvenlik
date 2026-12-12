
import unittest
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from access_control import check_access


class TestAccessControl(unittest.TestCase):

    def test_student_can_view_own_grades(self):
        result = check_access(
            "ahmet",
            "view_own_grades",
            record_owner="ahmet"
        )
        self.assertIn("İZİN VERİLDİ", result)

    def test_student_cannot_view_other_grades(self):
        result = check_access(
            "ahmet",
            "view_own_grades",
            record_owner="mehmet"
        )
        self.assertIn("RED", result)

    def test_student_cannot_view_admin_records(self):
        result = check_access(
            "ahmet",
            "view_admin_records"
        )
        self.assertIn("RED", result)

    def test_instructor_can_manage_grades(self):
        result = check_access(
            "mehmet",
            "manage_assigned_grades"
        )
        self.assertIn("İZİN VERİLDİ", result)

    def test_unknown_user_is_denied(self):
        result = check_access(
            "bilinmeyen",
            "view_own_grades"
        )
        self.assertIn("RED", result)


    def test_mfa_failure_is_denied(self):
        from access_control import users

        users["ahmet"]["mfa"] = False

        try:
            result = check_access(
                "ahmet",
                "view_own_grades",
                record_owner="ahmet"
            )
            self.assertIn("RED", result)
        finally:
            users["ahmet"]["mfa"] = True

    def test_untrusted_device_is_denied(self):
        from access_control import users

        users["ahmet"]["device_trusted"] = False

        try:
            result = check_access(
                "ahmet",
                "view_own_grades",
                record_owner="ahmet"
            )
            self.assertIn("RED", result)
        finally:
            users["ahmet"]["device_trusted"] = True


    def test_student_can_view_course_schedule(self):
        result = check_access("ahmet", "view_course_schedule")
        self.assertIn("İZİN VERİLDİ", result)

    def test_instructor_can_view_assigned_courses(self):
        result = check_access("mehmet", "view_assigned_courses")
        self.assertIn("İZİN VERİLDİ", result)

    def test_staff_can_view_admin_records(self):
        result = check_access("ayse", "view_admin_records")
        self.assertIn("İZİN VERİLDİ", result)

    def test_guest_can_view_public_information(self):
        result = check_access("misafir", "view_public_information")
        self.assertIn("İZİN VERİLDİ", result)

    def test_guest_cannot_view_admin_records(self):
        result = check_access("misafir", "view_admin_records")
        self.assertIn("RED", result)

if __name__ == "__main__":
    unittest.main()
