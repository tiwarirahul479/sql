from __future__ import annotations


def extract_purity_code(product) -> str | bool:
    if not product:
        return False

    values = []
    if hasattr(product, "product_template_attribute_value_ids"):
        values = product.product_template_attribute_value_ids.mapped("name")
    elif hasattr(product, "attribute_value_ids"):
        values = product.attribute_value_ids.mapped("name")

    for value in values:
        cleaned = (value or "").strip()
        upper = cleaned.upper()
        if upper.endswith("K") and upper[:-1].isdigit():
            return upper
    return False


def purity_to_rate_field(purity_code: str) -> str | None:
    if not purity_code:
        return None
    code = purity_code.upper()
    if code == "24K":
        return "rate_24k"
    if code == "22K":
        return "rate_22k"
    if code == "18K":
        return "rate_18k"
    return None
