"""Parent and student portal logins see only their own records.

The Student role can read customers, invoices, students and payments so the portal can
show them. Without these hooks that role reads every family's records. Staff are not affected.
"""

import frappe


# roles that can read these records for the portal
PORTAL_ROLES = {"Student", "Student Applicant", "Guardian"}


def _portal_user(user=None):
	user = user or frappe.session.user
	if frappe.db.get_value("User", user, "user_type") != "Website User":
		return None
	return user if PORTAL_ROLES & set(frappe.get_roles(user)) else None


def _own_customers(user):
	customers = frappe.get_all("Student", filters={"user_id": user}, pluck="customer")
	customers += frappe.get_all("Student Applicant", filters={"student_user": user}, pluck="customer")
	return {name for name in customers if name}


def _own_students(user):
	students = set(frappe.get_all("Student", filters={"user_id": user}, pluck="name"))
	if customers := _own_customers(user):
		students.update(
			frappe.get_all("Student", filters={"customer": ["in", list(customers)]}, pluck="name")
		)
	return students


def _only(column, values):
	if not values:
		return "1=0"
	return f"{column} in ({', '.join(frappe.db.escape(value) for value in sorted(values))})"


def customer_query(user=None):
	user = _portal_user(user)
	return _only("`tabCustomer`.name", _own_customers(user)) if user else ""


def sales_invoice_query(user=None):
	user = _portal_user(user)
	return _only("`tabSales Invoice`.customer", _own_customers(user)) if user else ""


def student_query(user=None):
	user = _portal_user(user)
	return _only("`tabStudent`.name", _own_students(user)) if user else ""


def payment_entry_query(user=None):
	user = _portal_user(user)
	if not user:
		return ""
	return f"`tabPayment Entry`.party_type = 'Customer' and {_only('`tabPayment Entry`.party', _own_customers(user))}"


def has_permission(doc, ptype=None, user=None, debug=False):
	"""Deny another family's record; None leaves the normal role permissions to decide."""
	user = _portal_user(user)
	if not user:
		return None
	if doc.doctype == "Customer":
		own = doc.name in _own_customers(user)
	elif doc.doctype == "Sales Invoice":
		own = doc.customer in _own_customers(user)
	elif doc.doctype == "Student":
		own = doc.name in _own_students(user)
	else:
		own = doc.party_type == "Customer" and doc.party in _own_customers(user)
	return None if own else False
