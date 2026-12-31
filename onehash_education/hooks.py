app_name = "onehash_education"
app_title = "OneHash Education"
app_publisher = "OneHash"
app_description = "Education module for OneHash ERP"
app_email = "engineering@onehash.ai"
app_license = "mit"

# Apps
# ------------------

required_apps = ["https://github.com/sanskar-onehash/crm_geo_addons"]

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "onehash_education",
# 		"logo": "/assets/onehash_education/logo.png",
# 		"title": "OneHash Education",
# 		"route": "/onehash_education",
# 		"has_permission": "onehash_education.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/onehash_education/css/onehash_education.css"
# app_include_js = "/assets/onehash_education/js/onehash_education.js"

# include js, css files in header of web template
# web_include_css = "/assets/onehash_education/css/onehash_education.css"
web_include_js = "onehash_education-web.bundle.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "onehash_education/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "onehash_education/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Routes
# ----------

website_route_rules = [
    {"from_route": "/student-portal/<path:app_path>", "to_route": "student-portal"},
]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "onehash_education.utils.jinja_methods",
# 	"filters": "onehash_education.utils.jinja_filters"
# }

# Installation
# ------------

before_install = "onehash_education.install.before_install"
after_install = "onehash_education.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "onehash_education.uninstall.before_uninstall"
# after_uninstall = "onehash_education.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "onehash_education.utils.before_app_install"
# after_app_install = "onehash_education.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "onehash_education.utils.before_app_uninstall"
# after_app_uninstall = "onehash_education.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "onehash_education.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

permission_query_conditions = {
	"Customer": "onehash_education.portal_permissions.customer_query",
	"Sales Invoice": "onehash_education.portal_permissions.sales_invoice_query",
	"Student": "onehash_education.portal_permissions.student_query",
	"Payment Entry": "onehash_education.portal_permissions.payment_entry_query",
}

has_permission = {
	"Customer": "onehash_education.portal_permissions.has_permission",
	"Sales Invoice": "onehash_education.portal_permissions.has_permission",
	"Student": "onehash_education.portal_permissions.has_permission",
	"Payment Entry": "onehash_education.portal_permissions.has_permission",
}

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

scheduler_events = {
    # 	"all": [
    # 		"onehash_education.tasks.all"
    # 	],
    # 	"hourly": [
    # 		"onehash_education.tasks.hourly"
    # 	],
    # 	"daily": [
    # 		"onehash_education.tasks.daily"
    # 	],
    "daily_long": [
        "onehash_education.onehash_education.doctype.enrollment.enrollment.update_enrollment_status"
    ],
    # 	"weekly": [
    # 		"onehash_education.tasks.weekly"
    # 	],
    # 	"monthly": [
    # 		"onehash_education.tasks.monthly"
    # 	],
}

# Testing
# -------

# before_tests = "onehash_education.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "onehash_education.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "onehash_education.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["onehash_education.utils.before_request"]
# after_request = ["onehash_education.utils.after_request"]

# Job Events
# ----------
# before_job = ["onehash_education.utils.before_job"]
# after_job = ["onehash_education.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"onehash_education.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }
