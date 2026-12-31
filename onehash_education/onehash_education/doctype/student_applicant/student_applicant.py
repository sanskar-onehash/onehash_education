# Copyright (c) 2025, OneHash and contributors
# For license information, please see license.txt

import frappe
from dateutil.relativedelta import relativedelta
from frappe import _
from frappe.core.doctype.communication.email import make as make_communication
from frappe.model.document import Document
from frappe.utils import cint, getdate


class StudentApplicant(Document):

    def before_validate(self):
        self.set_missing_values()

        if not self.get("submitted"):
            self.flags.ignore_mandatory = 1

    def validate(self):
        result = calculate_applicant_age(self.get("date_of_birth"), self.get("academic_year"))
        if cint(self.get("submitted")) and result["birth_after_start"]:
            frappe.throw(
                _("Date of birth cannot be after the academic year start date.")
            )
        self.age_as_on = result["age"]

    def before_save(self):
        self.sync_addresses()
        self.clear_name_for_new_child_entries()

    def before_insert(self):
        self.set_missing_values()

    def clear_name_for_new_child_entries(self):
        # Webform saves new child table entries with name like 'row 1'
        # which conflicts on other entries at idx 1
        table_fields = self.meta.get_table_fields()
        for field in table_fields:
            rows = self.get(field.fieldname)
            for row in rows:
                if row.is_new():
                    row.name = None

    def set_missing_values(self):
        title_field = self.meta.get_title_field()
        if self.get(title_field) is None:
            self.update({title_field: ""})

        # Full name
        if self.get("first_name") and (
            not self.get("applicant_name")
            or self.has_value_changed("first_name")
            or self.has_value_changed("last_name")
        ):
            self.update(
                {
                    "applicant_name": f"{self.get('first_name')}{(self.get('last_name') or '') and f' {self.last_name}'}"
                }
            )

    def sync_addresses(self):
        if not self.same_as_permanent:
            return
        if self.correspondence_country != self.permanent_country:
            self.set("permanent_country", self.correspondence_country)
        if self.correspondence_state != self.permanent_state:
            self.set("permanent_state", self.correspondence_state)
        if self.correspondence_city != self.permanent_city:
            self.set("permanent_city", self.correspondence_city)
        if self.correspondence_address_line_1 != self.permanent_address_line_1:
            self.set("permanent_address_line_1", self.correspondence_address_line_1)
        if self.correspondence_address_line_2 != self.permanent_address_line_2:
            self.set("permanent_address_line_2", self.correspondence_address_line_2)
        if self.correspondence_pincode != self.permanent_pincode:
            self.set("permanent_pincode", self.correspondence_pincode)


def calculate_applicant_age(date_of_birth, academic_year):
    academic_year = academic_year or frappe.db.get_single_value(
        "Education Settings", "current_academic_year"
    )
    start_date = (
        frappe.db.get_value("Academic Year", academic_year, "year_start_date")
        if academic_year
        else None
    )
    start_date = getdate(start_date) if start_date else None
    date_of_birth = getdate(date_of_birth) if date_of_birth else None
    result = {"start_date": start_date, "age": "", "birth_after_start": False}
    if not (start_date and date_of_birth):
        return result

    if date_of_birth > start_date:
        result["birth_after_start"] = True
        return result

    age = relativedelta(start_date, date_of_birth)
    result["age"] = f"{age.years} years, {age.months} months, and {age.days} days"
    return result


@frappe.whitelist()
def get_age_preview(date_of_birth: str | None = None, academic_year: str | None = None):
    if academic_year:
        permission = "select" if frappe.only_has_select_perm("Academic Year") else "read"
        frappe.has_permission("Academic Year", permission, doc=academic_year, throw=True)
    return calculate_applicant_age(date_of_birth, academic_year)


@frappe.whitelist()
def send_student_application(
    first_name,
    last_name,
    student_email,
    middle_name=None,
    guardian=None,
    guardian_first_name=None,
    guardian_middle_name=None,
    guardian_last_name=None,
    gender=None,
    birth_date=None,
    phone=None,
    reference_doctype=None,
    reference_doc=None,
    student_applicant=None,
):
    education_settings = frappe.get_doc(
        "Education Settings",
    )
    student_user = frappe.db.exists("User", {"email": student_email})

    if birth_date:
        birth_date = frappe.utils.getdate(birth_date)
    student_user_doc = None

    if student_user:
        student_user_doc = frappe.get_doc("User", student_user)
        student_user_doc.add_roles("Student Applicant")
        student_user_doc = student_user_doc.save(ignore_permissions=True)
    else:
        student_user_doc = frappe.get_doc(
            {
                "doctype": "User",
                "email": student_email,
                "first_name": guardian_first_name or first_name,
                "middle_name": guardian_middle_name or middle_name,
                "last_name": guardian_last_name or last_name,
                "gender": gender,
                "birth_date": birth_date,
                "phone": phone,
                "send_welcome_email": 0,
            }
        )
        student_user_doc.add_roles("Student Applicant")
        student_user_doc = student_user_doc.save(ignore_permissions=True)
        student_user = student_user_doc.name

        student_user_permission = frappe.get_doc(
            {
                "doctype": "User Permission",
                "user": student_user,
                "allow": "User",
                "for_value": student_user,
                "apply_to_all_doctypes": 0,
                "applicable_for": "Student Applicant",
            }
        ).save(ignore_permissions=True)

    # Passing an existing application re-emails it. Without one, a new application is created.
    if student_applicant:
        student_applicant_doc = frappe.get_doc("Student Applicant", student_applicant)
        student_applicant_doc.check_permission("read")
        if student_applicant_doc.docstatus != 0 or student_applicant_doc.student_user != student_user:
            frappe.throw("Only an open application of the same applicant can be sent again.")
    else:
        student_applicant_doc = frappe.get_doc(
            {
                "doctype": "Student Applicant",
                "first_name": first_name,
                "last_name": last_name,
                "gender": gender,
                "date_of_birth": birth_date,
                "student_user": student_user,
                "guardian": guardian,
            }
        ).save()
        frappe.db.set_value(
            "Student Applicant",
            student_applicant_doc.name,
            "owner",
            student_user,
            update_modified=False,
        )

    context = {
        "user": student_user_doc,
        "applicant": student_applicant_doc,
        "guardian_docname": guardian,
    }
    email_template = education_settings.application_email_template
    if not email_template:
        frappe.throw("No Email Template found to send application mail.")

    _send_email(
        email_template, student_email, reference_doctype, reference_doc, context
    )

    return student_applicant_doc.name


def _send_email(
    email_template, recipients, reference_doctype, reference_doc, context={}
):
    email_template = frappe.get_doc("Email Template", email_template)

    context.update(
        {"reference_doctype": reference_doctype, "reference_doc": reference_doc}
    )

    subject = frappe.render_template(email_template.subject, context)
    content = frappe.render_template(
        (
            email_template.response_html
            if email_template.use_html
            else email_template.response
        ),
        context,
    )

    make_communication(
        reference_doctype,
        reference_doc,
        content=content,
        subject=subject,
        recipients=recipients,
        send_email=True,
    )
