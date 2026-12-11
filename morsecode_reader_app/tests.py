from django.contrib.auth.hashers import make_password
from django.test import Client, TestCase

from . import models


class Phase5SecurityTests(TestCase):
    def setUp(self):
        self.user = models.Register.objects.create(
            fullname="Test User",
            email="user@example.com",
            password=make_password("StrongPass123!"),
            confirm_password="",
        )

    def test_csrf_enforced_on_api_blink(self):
        csrf_client = Client(enforce_csrf_checks=True)
        session = csrf_client.session
        session["user_email"] = self.user.email
        session.save()

        # Request without CSRF token must be rejected with 403
        res = csrf_client.post(
            "/api/blink/",
            data='{"duration": 250}',
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 403)

    def test_api_blink_rejects_get(self):
        session = self.client.session
        session["user_email"] = self.user.email
        session.save()

        res = self.client.get("/api/blink/")
        self.assertIn(res.status_code, (400, 405))

    def test_admin_endpoints_require_admin_session(self):
        # Unauthenticated
        for url in [
            "/userlist/",
            f"/deleteuser/{self.user.id}/",
            "/guardian_list/",
        ]:
            res = self.client.get(url)
            self.assertEqual(res.status_code, 302)
            self.assertIn("/admin_login/", res.url)

        # Authenticated as normal user (not admin)
        session = self.client.session
        session["user_email"] = self.user.email
        session.save()
        res = self.client.get("/userlist/")
        self.assertEqual(res.status_code, 302)
        self.assertIn("/admin_login/", res.url)


import datetime
from unittest.mock import patch
from django.core import mail
from django.test import override_settings
from django.utils import timezone


class Phase6OTPSecurityTests(TestCase):
    def setUp(self):
        self.user = models.Register.objects.create(
            fullname="OTP User",
            email="otpuser@example.com",
            password=make_password("OldPass123!"),
            confirm_password="",
        )

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_otp_flow_hashed_single_use_and_reset(self):
        # Step 1: submit email
        res = self.client.post("/user-forgot-password/", {"email": self.user.email})
        self.assertEqual(res.status_code, 200)

        # Step 2: send OTP
        with patch("morsecode_reader_app.views.secrets.randbelow", return_value=42):
            res = self.client.post("/user-forgot-password/", {"send_otp": "1"})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("000042", mail.outbox[0].body)

        otp_obj = models.PasswordResetOTP.objects.get(user=self.user, is_used=False)
        self.assertNotEqual(otp_obj.otp, "000042")  # Stored hashed

        # Step 3: wrong OTP 5 times locks it
        for _ in range(5):
            self.client.post("/user-forgot-password/", {"otp": "999999"})
        otp_obj.refresh_from_db()
        self.assertTrue(otp_obj.is_used)
        self.assertEqual(otp_obj.attempts, 5)

        # Step 4 without verified OTP must be blocked
        res = self.client.post("/user-forgot-password/", {
            "password": "NewStrongPassword123!",
            "confirm_password": "NewStrongPassword123!",
        })
        self.user.refresh_from_db()
        self.assertFalse(
            self.user.password == make_password("NewStrongPassword123!")
        )

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_expired_otp_rejected_and_email_failure_handled(self):
        self.client.post("/user-forgot-password/", {"email": self.user.email})

        # Email failure should not advance to step 3
        with patch("morsecode_reader_app.views.send_mail", side_effect=RuntimeError("SMTP down")):
            res = self.client.post("/user-forgot-password/", {"send_otp": "1"})
        self.assertEqual(res.status_code, 200)
        self.assertFalse(self.client.session.get("reset_step") == 3)

        # Send valid OTP and expire it
        with patch("morsecode_reader_app.views.secrets.randbelow", return_value=123456):
            self.client.post("/user-forgot-password/", {"send_otp": "1"})
        otp_obj = models.PasswordResetOTP.objects.filter(user=self.user, is_used=False).latest("created_at")
        models.PasswordResetOTP.objects.filter(id=otp_obj.id).update(
            created_at=timezone.now() - datetime.timedelta(minutes=6)
        )
        self.client.post("/user-forgot-password/", {"otp": "123456"})
        self.assertFalse(self.client.session.get("otp_verified"))


import io
import tempfile
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image


class Phase7UploadSecurityTests(TestCase):
    def setUp(self):
        self.temp_media = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_media.cleanup)

        self.user = models.Register.objects.create(
            fullname="Upload User",
            email="uploaduser@example.com",
            password=make_password("StrongPass123!"),
            confirm_password="",
        )
        self.guardian = models.guardian_register.objects.create(
            fullname="Guardian One",
            email="g1@example.com",
            password=make_password("StrongPass123!"),
            confirm_password="",
        )
        self.other_guardian = models.guardian_register.objects.create(
            fullname="Guardian Two",
            email="g2@example.com",
            password=make_password("StrongPass123!"),
            confirm_password="",
        )

    def _make_png(self, name="test.png"):
        buf = io.BytesIO()
        Image.new("RGB", (10, 10), color="red").save(buf, format="PNG")
        return SimpleUploadedFile(name, buf.getvalue(), content_type="image/png")

    def test_avatar_upload_validation_and_preservation(self):
        with override_settings(MEDIA_ROOT=self.temp_media.name):
            session = self.client.session
            session["user_email"] = self.user.email
            session.save()

            # Valid PNG succeeds and gets UUID filename
            res = self.client.post("/edit_profile/", {
                "fullname": "Upload User",
                "avatar": self._make_png("../evil.png"),
            })
            self.assertEqual(res.status_code, 302)
            self.user.refresh_from_db()
            self.assertTrue(self.user.image.name.endswith(".png"))
            self.assertNotIn("evil", self.user.image.name)
            saved_name = self.user.image.name

            # Invalid extension / corrupted content rejected without overwriting
            bad_file = SimpleUploadedFile("shell.php", b"<?php echo 1; ?>", content_type="image/png")
            self.client.post("/edit_profile/", {"fullname": "Upload User", "avatar": bad_file})
            self.user.refresh_from_db()
            self.assertEqual(self.user.image.name, saved_name)

    def test_private_proof_access_control(self):
        with override_settings(MEDIA_ROOT=self.temp_media.name):
            req = models.GuardianAccessRequest.objects.create(
                guardian=self.guardian,
                user=self.user,
                proof_image=self._make_png("proof.png"),
            )
            url = f"/guardian-proof/{req.id}/"

            # Direct /media/guardian_proofs/ blocked
            self.assertEqual(self.client.get("/media/guardian_proofs/proof.png").status_code, 403)

            # Unauthenticated -> 403
            self.assertEqual(self.client.get(url).status_code, 403)

            # Normal user -> 403
            session = self.client.session
            session["user_email"] = self.user.email
            session.save()
            self.assertEqual(self.client.get(url).status_code, 403)

            # Unrelated guardian -> 403
            session = self.client.session
            session.clear()
            session["guardian_email"] = self.other_guardian.email
            session.save()
            self.assertEqual(self.client.get(url).status_code, 403)

            # Admin -> 200 with nosniff
            session = self.client.session
            session.clear()
            session["admin"] = "admin"
            session.save()
            res = self.client.get(url)
            self.assertEqual(res.status_code, 200)
            self.assertEqual(res["X-Content-Type-Options"], "nosniff")
            res.close()


import json


class Phase9FeatureRegressionTests(TestCase):
    def setUp(self):
        self.user = models.Register.objects.create(
            fullname="Reg User",
            email="reguser@example.com",
            password=make_password("StrongPass123!"),
            confirm_password="",
            profile_completed=True,
        )
        models.UserSettings.objects.create(user=self.user)
        self.legacy_user = models.Register.objects.create(
            fullname="Legacy User",
            email="legacy@example.com",
            password="LegacyPlainPassword",
            confirm_password="LegacyPlainPassword",
            profile_completed=True,
        )
        self.guardian = models.guardian_register.objects.create(
            fullname="Reg Guardian",
            email="regguardian@example.com",
            password=make_password("StrongPass123!"),
            confirm_password="",
            profile_completed=True,
        )
        models.GuardianAccessRequest.objects.create(
            guardian=self.guardian,
            user=self.user,
            status="approved",
        )

    def test_legacy_password_lazy_upgrade_on_login(self):
        res = self.client.post("/login/", {
            "email": self.legacy_user.email,
            "password": "LegacyPlainPassword",
        })
        self.assertEqual(res.status_code, 302)
        self.legacy_user.refresh_from_db()
        self.assertTrue(self.legacy_user.password.startswith("pbkdf2_"))
        self.assertEqual(self.legacy_user.confirm_password, "")

    def test_user_apis_with_csrf(self):
        csrf_client = Client(enforce_csrf_checks=True)
        # Login
        csrf_client.get("/login/")
        csrf_token = csrf_client.cookies["csrftoken"].value
        res = csrf_client.post(
            "/login/",
            {"email": self.user.email, "password": "StrongPass123!"},
            HTTP_X_CSRFTOKEN=csrf_token,
        )
        self.assertEqual(res.status_code, 302)

        # Refresh token after session cycle
        csrf_client.get("/user_settings/")
        csrf_token = csrf_client.cookies["csrftoken"].value

        # api_blink
        res = csrf_client.post(
            "/api/blink/",
            data=json.dumps({"duration": 250}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=csrf_token,
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json().get("blink"), "SHORT")

        # api_decode_morse
        res = csrf_client.post(
            "/api/decode-morse/",
            data=json.dumps({"morse": ".-"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=csrf_token,
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json().get("letter"), "A")

        # save_game_score
        res = csrf_client.post(
            "/api/save-game-score/",
            data=json.dumps({"score": 5}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=csrf_token,
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json().get("high_score"), 5)

    def test_guardian_and_admin_workflows(self):
        # Guardian login & view user settings
        self.client.post("/guardian_login/", {
            "email": self.guardian.email,
            "password": "StrongPass123!",
        })
        res = self.client.get(f"/guardian/api/get-settings/{self.user.id}/")
        self.assertEqual(res.status_code, 200)

        # Admin login & list/approve guardian
        with override_settings(ADMIN_USERNAME="admin", ADMIN_PASSWORD="AdminPassword123!"):
            res = self.client.post("/admin_login/", {
                "email": "admin",
                "password": "AdminPassword123!",
            })
            self.assertEqual(res.status_code, 302)
            self.assertEqual(self.client.get("/userlist/").status_code, 200)
            self.assertEqual(self.client.get("/guardian_list/").status_code, 200)
            res = self.client.get(f"/approve_guardian/{self.guardian.id}/")
            self.assertEqual(res.status_code, 302)
            self.guardian.refresh_from_db()
            self.assertEqual(self.guardian.status, "approved")
