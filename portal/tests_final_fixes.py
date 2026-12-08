"""Regression tests for the December 2026 final-delivery fixes.

Run: python manage.py test portal.tests_final_fixes --noinput
Only the temporary test database is used; no production records are touched.
"""
import json
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase

from portal.models import CatalogCountry, CatalogService, ServiceOffering


def _find_dicts_with(data, key):
    """Walk any JSON structure and return every dict that has `key`."""
    found = []
    if isinstance(data, dict):
        if key in data:
            found.append(data)
        for value in data.values():
            found.extend(_find_dicts_with(value, key))
    elif isinstance(data, list):
        for value in data:
            found.extend(_find_dicts_with(value, key))
    return found


class FinalDeliveryFixesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        # Username different from the email: the case that failed before the fix.
        cls.client_user = User.objects.create_user(
            username="final-fix-client",
            email="final-fix-client@example.test",
            password="SafeTestAccount9!",
        )
        cls.country, _ = CatalogCountry.objects.get_or_create(
            code="MX", defaults={"name_en": "Mexico", "name_es": "México", "name_fr": "Mexique"}
        )
        cls.service = CatalogService.objects.create(
            slug="final-fix-license",
            title_en="Business license",
            title_es="Licencia de funcionamiento",
            title_fr="Licence d'exploitation",
        )
        cls.offering = ServiceOffering.objects.create(
            country=cls.country,
            service=cls.service,
            currency="MXN",
            is_published=True,
            price_type="starting",
            price=Decimal("4500"),
        )

    def test_sign_in_with_email_when_username_is_different(self):
        """A client can sign in with the email even if the username is not the email."""
        res = self.client.post(
            "/login/",
            {"username": "final-fix-client@example.test", "password": "SafeTestAccount9!"},
        )
        self.assertEqual(res.status_code, 302)
        self.assertTrue(res["Location"].endswith("/dashboard/"))

    def test_wrong_password_is_rejected(self):
        """The email sign-in must still reject a wrong password."""
        res = self.client.post(
            "/login/",
            {"username": "final-fix-client@example.test", "password": "WrongPassword1!"},
        )
        self.assertEqual(res.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_catalog_api_returns_starting_price(self):
        """The catalog API sends the price so the page can show 'From MXN 4,500'."""
        res = self.client.get("/services/api/catalog/", {"country": "MX"})
        self.assertEqual(res.status_code, 200)
        items = _find_dicts_with(json.loads(res.content), "price_type")
        starting = [i for i in items if i.get("price_type") == "starting"]
        self.assertTrue(starting, "no offering with a starting price in the API response")
        self.assertTrue(str(starting[0].get("price", "")).startswith("4500"))

    def test_login_page_loads_xray_files(self):
        """The sign-in page includes the X-Ray tour script and stylesheet."""
        res = self.client.get("/login/")
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "galiel-xray.js")
        self.assertContains(res, "galiel-xray.css")
