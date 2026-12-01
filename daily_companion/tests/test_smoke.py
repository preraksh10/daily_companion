import frappe
from frappe.tests import IntegrationTestCase


class TestAppSmoke(IntegrationTestCase):
	"""Phase 0 smoke tests: the app is installed and its key hooks are wired."""

	def test_app_is_installed(self):
		self.assertIn("daily_companion", frappe.get_installed_apps())

	def test_requires_only_frappe(self):
		self.assertEqual(frappe.get_hooks("required_apps", app_name="daily_companion"), ["frappe"])

	def test_type_annotation_hooks_enabled(self):
		self.assertTrue(frappe.get_hooks("export_python_type_annotations", app_name="daily_companion"))
		self.assertTrue(frappe.get_hooks("require_type_annotated_api_methods", app_name="daily_companion"))

	def test_module_registered(self):
		self.assertTrue(frappe.db.exists("Module Def", "Daily Companion"))
		self.assertEqual(frappe.db.get_value("Module Def", "Daily Companion", "app_name"), "daily_companion")
