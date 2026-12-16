# Коллективная разработка приложений. Практикум № 2

Запуск из корня проекта с .NET SDK 8 и Python 3.10+. Первый запуск Desk требует доступа к NuGet.

1. `dotnet run --project Interfaces` — фигуры, устройства, оплата и журнал work.log.
2. `dotnet run --project Desk` — EF Core, SQLite в памяти и проверки CRUD. Для повторного использования Repository.cs можно перенести в библиотеку с зависимостью Microsoft.EntityFrameworkCore.Sqlite.
3. `python Desk/check.py` — отдельная проверка схемы SQLite без EF Core.
4. `python Users/test_api.py` — восемь HTTP-запросов к временной БД.
5. `python Users/server.py` — локальный сервер http://127.0.0.1:8080 с users.db в текущем каталоге. Остановка Ctrl+C.

POST /user и PUT /user/1 принимают application/json. Пример для тестовых данных

```json
{"Login":"example_user","PassHash":"2a97516c354b68848cdbd8f54a226a0a55b21ed138e207ad6c5cbb9c00aa5aea"}
```

GET /user/1 и DELETE /user/1 работают без тела. Только учебные данные. Сервис не выполняет аутентификацию.
Файлы result.txt содержат локальные результаты. В Desk это вывод check.py. Для проверки EF Core запустите проект .NET или просмотрите журнал Actions после загрузки.
В корне репозитория должны находиться Interfaces, Desk, Users и .github. Для запуска workflow сохраняйте структуру каталогов.
