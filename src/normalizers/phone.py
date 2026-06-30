def normalize_phone(phone):
    """
    Normalize Indian phone numbers.
    Example:
        9876543210 -> +919876543210
    """

    if not phone:
        return ""

    # Keep only digits
    digits = "".join(filter(str.isdigit, str(phone)))

    # Add country code if missing
    if len(digits) == 10:
        digits = "91" + digits

    return "+" + digits