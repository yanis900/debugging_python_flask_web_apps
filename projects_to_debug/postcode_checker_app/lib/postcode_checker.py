import re

class PostcodeChecker():
    def check(self, postcode):
        if postcode is None:
            return False
        return re.match(
            r"^[a-z]{2}[a-z\d]{2}?\s*\d[a-z]{2}$",
            postcode,
            re.IGNORECASE) is not None
