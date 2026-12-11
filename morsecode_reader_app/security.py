import hmac
from functools import wraps

from django.contrib import messages
from django.contrib.auth.hashers import check_password, make_password
from django.core.cache import cache
from django.shortcuts import redirect

from . import models

_HASH_PREFIXES = ("pbkdf2_sha256$", "pbkdf2_sha1$", "argon2$", "bcrypt_sha256$", "bcrypt$", "scrypt$")
_MAX_LOGIN_ATTEMPTS = 5
_LOCKOUT_SECONDS = 300


def is_hashed_password(stored_password: str) -> bool:
    if not stored_password:
        return False
    return stored_password.startswith(_HASH_PREFIXES)


def verify_and_upgrade_password(account, raw_password: str) -> bool:
    """Verify password against Django hash or legacy plain-text, upgrading legacy passwords on success."""
    if not account or not account.password or raw_password is None:
        return False

    if is_hashed_password(account.password):
        return check_password(raw_password, account.password)

    # Legacy plain-text comparison using constant-time compare
    if hmac.compare_digest(account.password, raw_password):
        account.password = make_password(raw_password)
        account.confirm_password = ""
        account.save(update_fields=["password", "confirm_password"])
        return True
    return False


def _client_ip(request) -> str:
    xff = request.META.get("HTTP_X_FORWARDED_FOR")
    if xff:
        return xff.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR", "unknown")


def _rate_key(request, scope: str, identifier: str = "") -> str:
    return f"rl:{scope}:{_client_ip(request)}:{identifier.lower().strip()}"


def is_rate_limited(request, scope: str, identifier: str = "") -> bool:
    key = _rate_key(request, scope, identifier)
    return cache.get(key, 0) >= _MAX_LOGIN_ATTEMPTS


def record_failed_attempt(request, scope: str, identifier: str = "") -> None:
    key = _rate_key(request, scope, identifier)
    attempts = cache.get(key, 0) + 1
    cache.set(key, attempts, _LOCKOUT_SECONDS)


def clear_rate_limit(request, scope: str, identifier: str = "") -> None:
    cache.delete(_rate_key(request, scope, identifier))


def cycle_session(request, key: str, value) -> None:
    """Prevent session fixation by cycling the session key on login."""
    request.session.cycle_key()
    request.session[key] = value


def user_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        email = request.session.get("user_email")
        if not email or not models.Register.objects.filter(email=email).exists():
            request.session.pop("user_email", None)
            return redirect("login")
        return view_func(request, *args, **kwargs)
    return _wrapped


def guardian_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        email = request.session.get("guardian_email")
        if not email or not models.guardian_register.objects.filter(email=email).exists():
            request.session.pop("guardian_email", None)
            return redirect("guardian_login")
        return view_func(request, *args, **kwargs)
    return _wrapped


def admin_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if "admin" not in request.session:
            return redirect("admin_login")
        return view_func(request, *args, **kwargs)
    return _wrapped


import os
import uuid
from django.core.exceptions import ValidationError
from PIL import Image

ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MAX_AVATAR_BYTES = 2 * 1024 * 1024  # 2 MB
MAX_PROOF_BYTES = 5 * 1024 * 1024   # 5 MB


def validate_uploaded_image(uploaded_file, max_size_bytes=MAX_AVATAR_BYTES):
    """Validate image extension, size, and actual content via Pillow, and assign a safe UUID filename."""
    if not uploaded_file:
        return None

    if uploaded_file.size > max_size_bytes:
        max_mb = max_size_bytes // (1024 * 1024)
        raise ValidationError(f"File size exceeds the {max_mb} MB limit.")

    _, ext = os.path.splitext(uploaded_file.name or "")
    ext = ext.lower()
    if ext not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError("Unsupported file type. Allowed types: JPG, JPEG, PNG, WEBP.")

    try:
        img = Image.open(uploaded_file)
        img.verify()
    except Exception:
        raise ValidationError("Invalid or corrupted image file.")
    finally:
        uploaded_file.seek(0)

    uploaded_file.name = f"{uuid.uuid4().hex}{ext}"
    return uploaded_file
