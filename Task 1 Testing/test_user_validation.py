import unittest
from user_validation import UserValidation


class testValidateEmail(unittest.TestCase):
    def test_validate_email_valid_format(self):
        email = "joo@google.com"
        result = UserValidation.validateEmail(email)
        self.assertTrue(result)
    def test_validate_email_missing_at_symbol(self):
        email = "joogoogle.com"
        result = UserValidation.validateEmail(email)
        self.assertFalse(result)
    def test_validate_email_missing_domain(self):
        email = "joo@"
        result = UserValidation.validateEmail(email)
        self.assertFalse(result)
    def test_validate_email_invalid_tld(self):
        email = "user@mail.c"
        result = UserValidation.validateEmail(email)
        self.assertFalse(result)
    def test_validate_email_with_subdomain(self):
        email = "joo@google.company.com"
        result = UserValidation.validateEmail(email)
        self.assertTrue(result)
    def test_validate_email_with_valid_special_chars(self):
        email = "joo.mohamed_15@google.com"
        result = UserValidation.validateEmail(email)
        self.assertTrue(result)
    def test_validate_email_uppercase_returns_true(self):
        email = "JOO@GOOGLE.COM"
        result = UserValidation.validateEmail(email)
        self.assertTrue(result)
    def test_validate_email_with_space(self):
        email = "joo mohamed@mail.com"
        result = UserValidation.validateEmail(email)
        self.assertFalse(result)
    def test_validate_email_empty_string(self):
        email = ""
        result = UserValidation.validateEmail(email)
        self.assertFalse(result)
    def test_validate_email_none(self):
        email = None
        result = UserValidation.validateEmail(email)
        self.assertFalse(result)


class testValidateUsername(unittest.TestCase):
    def test_validate_username_valid(self):
        user_name = "joo_mohamed"
        result = UserValidation.validateUserName(user_name)
        self.assertTrue(result)
    def test_validate_username_too_short(self):
        user_name = "jo"
        result = UserValidation.validateUserName(user_name)
        self.assertFalse(result)
    def test_validate_username_too_long(self):
        user_name = "youssefmohamedabdelkaderhassan"
        result = UserValidation.validateUserName(user_name)
        self.assertFalse(result)
    def test_validate_username_with_spaces(self):
        user_name = "joo mohamed"
        result = UserValidation.validateUserName(user_name)
        self.assertFalse(result)
    def test_validate_username_with_symbols(self):
        user_name = "joo@123"
        result = UserValidation.validateUserName(user_name)
        self.assertFalse(result)
    def test_validate_username_with_digits(self):
        user_name = "joo010"
        result = UserValidation.validateUserName(user_name)
        self.assertTrue(result)
    def test_validate_username_empty(self):
        user_name = ""
        result = UserValidation.validateUserName(user_name)
        self.assertFalse(result)
    def test_validate_username_none_returns_false(self):
        user_name = None
        result = UserValidation.validateUserName(user_name)
        self.assertFalse(result)


class testValidatePhoneNumber(unittest.TestCase):

    def test_validate_phone_valid_vodafone(self):
        phone = "01012345678"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertTrue(result)

    def test_validate_phone_valid_orange(self):
        phone = "01234567890"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertTrue(result)

    def test_validate_phone_valid_etisalat(self):
        phone = "01198765432"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertTrue(result)

    def test_validate_phone_valid_we(self):
        phone = "01555555555"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertTrue(result)

    def test_validate_phone_valid_vodafone_with_country_code(self):
        phone = "201012345678"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertTrue(result)

    def test_validate_phone_valid_orange_with_country_code(self):
        phone = "201234567890"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertTrue(result)

    def test_validate_phone_invalid_prefix(self):
        phone = "01812345678"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertFalse(result)

    def test_validate_phone_too_short(self):
        phone = "0101234567"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertFalse(result)

    def test_validate_phone_too_long(self):
        phone = "010123456789"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertFalse(result)

    def test_validate_phone_contains_characters(self):
        phone = "01012abc678"
        result = UserValidation.validatePhoneNumber(phone)
        self.assertFalse(result)

    def test_validate_phone_empty(self):
        phone = ""
        result = UserValidation.validatePhoneNumber(phone)
        self.assertFalse(result)

    def test_validate_phone_none(self):
        phone = None
        result = UserValidation.validatePhoneNumber(phone)
        self.assertFalse(result)


class testValidateNationalID(unittest.TestCase):

    def test_validate_national_id_valid(self):
        nid = "29812251234567"
        result = UserValidation.validateNationalID(nid)
        self.assertTrue(result)

    def test_validate_national_id_too_short(self):
        nid = "2981225123456"
        result = UserValidation.validateNationalID(nid)
        self.assertFalse(result)

    def test_validate_national_id_too_long(self):
        nid = "298122512345678"
        result = UserValidation.validateNationalID(nid)
        self.assertFalse(result)

    def test_validate_national_id_contains_letters(self):
        nid = "2981225AB34567"
        result = UserValidation.validateNationalID(nid)
        self.assertFalse(result)

    def test_validate_national_id_invalid_century_code(self):
        nid = "19812251234567"
        result = UserValidation.validateNationalID(nid)
        self.assertFalse(result)

    def test_validate_national_id_invalid_month(self):
        nid = "29813251234567"
        result = UserValidation.validateNationalID(nid)
        self.assertFalse(result)

    def test_validate_national_id_invalid_day(self):
        nid = "29812323234567"
        result = UserValidation.validateNationalID(nid)
        self.assertFalse(result)

    def test_validate_national_id_invalid_governorate_code(self):
        nid = "29812380034567"
        result = UserValidation.validateNationalID(nid)
        self.assertFalse(result)

    def test_validate_national_id_empty_returns_false(self):
        nid = ""
        result = UserValidation.validateNationalID(nid)
        self.assertFalse(result)

    def test_validate_national_id_none(self):
        nid = None
        result = UserValidation.validateNationalID(nid)
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()