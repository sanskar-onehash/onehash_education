// Copyright (c) 2025, OneHash and contributors
// For license information, please see license.txt

frappe.ui.form.on("Student Applicant", {
  academic_year: previewApplicantAge,
  date_of_birth: previewApplicantAge,
  validate(frm) {
    // setFormCompletion(frm);
  },
});

async function previewApplicantAge(frm) {
  const { academic_year, date_of_birth } = frm.doc;
  const { message: result } = await frappe.call({
    method: "onehash_education.onehash_education.doctype.student_applicant.student_applicant.get_age_preview",
    args: { academic_year, date_of_birth },
  });
  if (
    result &&
    academic_year === frm.doc.academic_year &&
    date_of_birth === frm.doc.date_of_birth
  ) {
    await frm.set_value("age_as_on", result.age);
  }
}

function setFormCompletion(frm, fields) {
  let totalFields = 0.0;
  let filledFields = 0.0;

  for (let field of fields) {
    if (frappe.model.layout_fields.includes(field.df.fieldtype)) {
      continue;
    }

    if (
      !field.df.depends_on ||
      frm.layout.evaluate_depends_on_value(field.df.depends_on)
    ) {
      totalFields++;

      if (frm.doc[field.df.fieldname]) {
        filledFields++;
      }
    }
  }

  frm.set_value("form_completion", (filledFields / totalFields) * 100);
}
