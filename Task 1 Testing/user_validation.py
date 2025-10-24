import re
from datetime import datetime

class UserValidation:

    @staticmethod
    def validateEmail(email):
        if not isinstance(email,str):
            return False
        if email.strip() == "":
            return False
        if not email:
            return False
        
        pattern = re.compile(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')
        return bool(pattern.match(email))
    
    @staticmethod
    def validateUserName(user_name):
        if not isinstance(user_name,str):
            return False
        if user_name.strip() == "":
            return False
        if not user_name:
            return False
        
        pattern = re.compile(r'^[A-Za-z0-9_]{3,20}$')
        return bool(pattern.match(user_name))
    
    @staticmethod
    def validatePhoneNumber(phone):
        if phone is None :
            return False
        if not isinstance(phone , str):
            return False
        if phone == "":
            return False
        if not phone.isdigit():
            return False
        
        pattern = re.compile(r'^(?:01(?:0|1|2|5)\d{8}|20(?:10|11|12|15)\d{8})$')
        return bool(pattern.match(phone))
    
    @staticmethod
    def validateNationalID(national_ID):
        if national_ID is None:
            return False
        if not isinstance(national_ID,str):
            return False
        if national_ID == "":
            return False
        if not national_ID.isdigit() or len(national_ID) != 14:
            return False
        
        century_digit = national_ID[0]
        if century_digit not in ('2', '3'):
            return False

        try:
            yy = int(national_ID[1:3])
            mm = int(national_ID[3:5])
            dd = int(national_ID[5:7])
            gov_code = int(national_ID[7:9])
        except ValueError:
            return False

        
        base_year = 1900 if century_digit == '2' else 2000
        year = base_year + yy

        try:
            datetime(year, mm, dd)
        except ValueError:
            return False

        if not (1 <= gov_code <= 88):
            return False

        return True