# -*- coding: utf-8 -*-

import logging

from odoo.tests import common, tagged, Form


_logger = logging.getLogger(__name__)


@tagged("at_install", "contacts_form")
class TestContactForm(common.SingleTransactionCase):
    """Test Workflow of Contact (res.partner) Form"""

    @classmethod
    def setUpClass(cls):
        _logger.info("\nSetting Up Data for Testing Contact Form,\n")

        super().setUpClass()

        # ── Creating Companies ────────────────────────────────────────────
        Partner = cls.env["res.partner"]

        cls.company1 = Partner.create({
            "name": "Envirobuild Technologies Ltd",
            "is_company": True,
            "email": "info@envirobuild.com",
            "phone": "+91-9876543210",
            "website": "https://www.envirobuild.com",
            "vat": "BE0477472701",
            "street": "123 MG Road",
            "street2": "Near Central Park",
            "city": "Hyderabad",
            "zip": "500001",
            "country_id": cls.env.ref("base.in").id,
        })

        cls.company2 = Partner.create({
            "name": "Green Build Pvt Ltd",
            "is_company": True,
            "email": "contact@greenbuild.com",
            "phone": "+91-9123456789",
        })

        # ── Creating Person contacts via Form (simulates UI exactly) ──────
        PersonForm = Form(Partner)
        PersonForm.name = "John Doe"
        PersonForm.is_company = False
        PersonForm.email = "john.doe@envirobuild.com"
        PersonForm.phone = "+91-9000000001"
        PersonForm.parent_id = cls.company1
        cls.person_john = PersonForm.save()

        PersonForm2 = Form(Partner)
        PersonForm2.name = "Jane Smith"
        PersonForm2.is_company = False
        PersonForm2.email = "jane.smith@greenbuild.com"
        PersonForm2.phone = "+91-9000000002"
        PersonForm2.parent_id = cls.company2
        cls.person_jane = PersonForm2.save()

        # ── Creating Tags ─────────────────────────────────────────────────
        Category = cls.env["res.partner.category"]
        cls.tag_b2b = Category.create({"name": "B2B"})
        cls.tag_vip = Category.create({"name": "VIP"})
        cls.tag_consulting = Category.create({"name": "Consulting"})

    # ─────────────────────────────────────────────────────────────────────
    # TC-01 to TC-04  :  Company Contact Fields
    # ─────────────────────────────────────────────────────────────────────

    def test_company_name(self):
        """TC-01: Company name should be saved correctly"""
        self.assertEqual(
            self.company1.name,
            "Envirobuild Technologies Ltd",
            msg="Company name is incorrect."
        )

    def test_company_is_company_flag(self):
        """TC-02: is_company flag should be True for a company"""
        self.assertTrue(
            self.company1.is_company,
            msg="is_company flag should be True for a company contact."
        )

    def test_company_email(self):
        """TC-03: Company email should be saved correctly"""
        self.assertEqual(
            self.company1.email,
            "info@envirobuild.com",
            msg="Company email is incorrect."
        )

    def test_company_phone(self):
        """TC-04: Company phone should be saved correctly"""
        self.assertEqual(
            self.company1.phone,
            "+91-9876543210",
            msg="Company phone is incorrect."
        )

    # ─────────────────────────────────────────────────────────────────────
    # TC-05 to TC-07  :  Company Optional Fields
    # ─────────────────────────────────────────────────────────────────────

    def test_company_website(self):
        """TC-05: Website URL should be saved correctly"""
        self.assertEqual(
            self.company1.website,
            "https://www.envirobuild.com",
            msg="Company website is incorrect."
        )

    def test_company_tax_id(self):
        """TC-06: Tax ID (VAT) should be saved correctly"""
        self.assertEqual(
            self.company1.vat,
            "BE0477472701",
            msg="Company Tax ID (VAT) is incorrect."
        )

    def test_company_has_valid_id(self):
        """TC-07: Company should receive a valid database ID after creation"""
        self.assertGreater(
            self.company1.id,
            0,
            msg="Company should have a valid ID greater than 0."
        )

    # ─────────────────────────────────────────────────────────────────────
    # TC-08 to TC-11  :  Address Fields
    # ─────────────────────────────────────────────────────────────────────

    def test_address_street(self):
        """TC-08: Street field should be saved correctly"""
        self.assertEqual(
            self.company1.street,
            "123 MG Road",
            msg="Street address is incorrect."
        )

    def test_address_street2(self):
        """TC-09: Street2 field should be saved correctly"""
        self.assertEqual(
            self.company1.street2,
            "Near Central Park",
            msg="Street2 address is incorrect."
        )

    def test_address_city_and_zip(self):
        """TC-10: City and ZIP should be saved correctly"""
        self.assertEqual(self.company1.city, "Hyderabad", msg="City is incorrect.")
        self.assertEqual(self.company1.zip,  "500001",    msg="ZIP code is incorrect.")

    def test_address_country(self):
        """TC-11: Country should be set to India (IN)"""
        self.assertEqual(
            self.company1.country_id.code,
            "IN",
            msg="Country code should be IN (India)."
        )

    # ─────────────────────────────────────────────────────────────────────
    # TC-12 to TC-15  :  Person Contact Fields
    # ─────────────────────────────────────────────────────────────────────

    def test_person_name(self):
        """TC-12: Person name should be saved correctly"""
        self.assertEqual(
            self.person_john.name,
            "John Doe",
            msg="Person name is incorrect."
        )

    def test_person_is_company_flag(self):
        """TC-13: is_company flag should be False for a person"""
        self.assertFalse(
            self.person_john.is_company,
            msg="is_company flag should be False for a person contact."
        )

    def test_person_email(self):
        """TC-14: Person email should be saved correctly"""
        self.assertEqual(
            self.person_john.email,
            "john.doe@envirobuild.com",
            msg="Person email is incorrect."
        )

    def test_person_phone(self):
        """TC-15: Person phone should be saved correctly"""
        self.assertEqual(
            self.person_john.phone,
            "+91-9000000001",
            msg="Person phone is incorrect."
        )

    # ─────────────────────────────────────────────────────────────────────
    # TC-16 to TC-18  :  Company <-> Person Relationship
    # ─────────────────────────────────────────────────────────────────────

    def test_person_linked_to_company(self):
        """TC-16: Person should be correctly linked to their parent company"""
        self.assertEqual(
            self.person_john.parent_id.id,
            self.company1.id,
            msg="Person's parent company is incorrect."
        )

    def test_company_has_child_contacts(self):
        """TC-17: Company should list the linked person in child_ids"""
        self.assertIn(
            self.person_john,
            self.company1.child_ids,
            msg="John Doe should appear in company1's child contacts."
        )

    def test_independent_person_has_no_parent(self):
        """TC-18: A person created without a company should have no parent_id"""
        independent = self.env["res.partner"].create({
            "name": "Independent Contact",
            "is_company": False,
        })
        self.assertFalse(
            independent.parent_id,
            msg="Independent person should have no parent company."
        )

    # ─────────────────────────────────────────────────────────────────────
    # TC-19 to TC-21  :  Tags (Categories)
    # ─────────────────────────────────────────────────────────────────────

    def test_add_tags_to_contact(self):
        """TC-19: Multiple tags should be saved on a contact"""
        self.company1.write({
            "category_id": [(6, 0, [self.tag_b2b.id, self.tag_vip.id])]
        })
        tag_names = self.company1.category_id.mapped("name")
        self.assertIn("B2B", tag_names, msg="B2B tag should be present on the contact.")
        self.assertIn("VIP", tag_names, msg="VIP tag should be present on the contact.")

    def test_tag_count_after_adding(self):
        """TC-20: Contact should have exactly 2 tags after assignment"""
        self.company2.write({
            "category_id": [(6, 0, [self.tag_b2b.id, self.tag_consulting.id])]
        })
        self.assertEqual(
            len(self.company2.category_id),
            2,
            msg="Company2 should have exactly 2 tags."
        )

    def test_remove_all_tags(self):
        """TC-21: All tags should be removed when cleared"""
        self.person_jane.write({
            "category_id": [(6, 0, [self.tag_vip.id])]
        })
        self.person_jane.write({"category_id": [(5, 0, 0)]})
        self.assertEqual(
            len(self.person_jane.category_id),
            0,
            msg="All tags should be removed from the contact."
        )

    # ─────────────────────────────────────────────────────────────────────
    # TC-22 to TC-25  :  Edit & Update Fields
    # ─────────────────────────────────────────────────────────────────────

    def test_edit_contact_name(self):
        """TC-22: Contact name should update correctly"""
        self.company2.write({"name": "Green Build Solutions Ltd"})
        self.assertEqual(
            self.company2.name,
            "Green Build Solutions Ltd",
            msg="Updated company name is incorrect."
        )

    def test_edit_contact_email(self):
        """TC-23: Contact email should update correctly"""
        self.person_john.write({"email": "john.updated@envirobuild.com"})
        self.assertEqual(
            self.person_john.email,
            "john.updated@envirobuild.com",
            msg="Updated person email is incorrect."
        )

    def test_edit_contact_phone(self):
        """TC-24: Contact phone should update correctly"""
        self.person_jane.write({"phone": "+91-9999999999"})
        self.assertEqual(
            self.person_jane.phone,
            "+91-9999999999",
            msg="Updated person phone is incorrect."
        )

    def test_edit_contact_address(self):
        """TC-25: Street and city should update correctly"""
        self.company1.write({"street": "456 Jubilee Hills", "city": "Hyderabad"})
        self.assertEqual(self.company1.street, "456 Jubilee Hills", msg="Updated street is incorrect.")
        self.assertEqual(self.company1.city,   "Hyderabad",         msg="Updated city is incorrect.")

    # ─────────────────────────────────────────────────────────────────────
    # TC-26 to TC-27  :  Delete Contact
    # ─────────────────────────────────────────────────────────────────────

    def test_delete_contact(self):
        """TC-26: A contact should be permanently deleted after unlink()"""
        temp = self.env["res.partner"].create({
            "name": "Temp Contact To Delete",
            "is_company": False,
        })
        temp_id = temp.id
        temp.unlink()
        remaining = self.env["res.partner"].search([("id", "=", temp_id)])
        self.assertEqual(
            len(remaining),
            0,
            msg="Contact should not exist in database after deletion."
        )

    def test_deleted_contact_not_in_company_children(self):
        """TC-27: Deleted child contact should not appear in company's child_ids"""
        child = self.env["res.partner"].create({
            "name": "Temp Child Contact",
            "is_company": False,
            "parent_id": self.company1.id,
        })
        child_id = child.id
        child.unlink()
        self.assertNotIn(
            child_id,
            self.company1.child_ids.ids,
            msg="Deleted child contact should not appear under company1."
        )

    # ─────────────────────────────────────────────────────────────────────
    # TC-28  :  Form API validation (same pattern as reference)
    # ─────────────────────────────────────────────────────────────────────

    def test_form_creates_correct_record(self):
        """TC-28: Contact created via Form() API should match all expected field values"""
        self.assertEqual(
            self.person_john.parent_id.name,
            "Envirobuild Technologies Ltd",
            msg="Form-created person's parent company name is incorrect."
        )
        self.assertEqual(
            self.person_john.email,
            "john.doe@envirobuild.com",
            msg="Form-created person's email is incorrect."
        )
        self.assertFalse(
            self.person_john.is_company,
            msg="Form-created person should have is_company = False."
        )
