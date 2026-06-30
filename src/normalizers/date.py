from dateutil import parser


def normalize_date(date_string):
    """
    Convert date into YYYY-MM format.
    """

    try:
        dt = parser.parse(date_string)
        return dt.strftime("%Y-%m")
    except:
        return date_string