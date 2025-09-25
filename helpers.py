def extract_price(price_text):
    """Извлекает числовое значение из строки с ценой"""
    import re
    # Ищем все числа в тексте и берем первое
    numbers = re.findall(r'\d+', price_text)
    return numbers[0] if numbers else None