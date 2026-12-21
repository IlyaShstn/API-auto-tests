# HH-auto-tests
## Postman Collection

В папке [`postman/`](./postman) лежит коллекция запросов для ручного и исследовательского тестирования публичного API `api.hh.ru`:
- Запросы сгруппированы по папкам (`Dictionaries`, `Suggests`, `Negative` , `Security`, `Methods`, `Localization`).
- В названии каждого запроса указан ID тест-кейса (`TC-*`), а в описании (Docs) — тип проверки и ожидаемый результат.

### Как импортировать
1. Открыть Postman → **Import**.
2. Выбрать файл `postman/hh-api.postman_collection.json`.
3. Убедиться, что в переменной `baseUrl` указано `https://api.hh.ru`.
