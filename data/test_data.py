# Позитивные запросы для подсказок
VALID_SKILL_QUERIES = ["Python", "SQL", "JavaScript"]

# Граничные и специальные строки
EMPTY_OR_WHITESPACE_QUERIES = ["", "   "]
LONG_QUERY_WITH_EMOJI = "a" * 2000 + "🔥🚀"

# Проверки безопасности (SQLi, XSS)
SECURITY_PAYLOADS = [
    "' OR 1=1 --",
    "'; DROP TABLE users; --",
    "<script>alert('xss')</script>",
    "../../../etc/passwd",
]

# Локализации
LOCALES = ["RU", "EN"]
INVALID_LOCALE = "XX"
