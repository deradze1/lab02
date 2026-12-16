import sqlite3

db = sqlite3.connect(':memory:')
db.executescript("""
PRAGMA foreign_keys=ON;
CREATE TABLE Employees(Id INTEGER PRIMARY KEY, Name TEXT NOT NULL);
CREATE TABLE Tickets(Id INTEGER PRIMARY KEY, Title TEXT NOT NULL,
 Status TEXT NOT NULL, EmployeeId INTEGER NOT NULL REFERENCES Employees(Id)
 ON DELETE CASCADE);
""")
with db:
    db.execute("INSERT INTO Employees VALUES(1,?)", ("Иван Петров",))
    db.execute("INSERT INTO Tickets VALUES(1,?,?,1)", ("Не печатает принтер","Новая"))
row = db.execute("SELECT Title, Status FROM Tickets WHERE EmployeeId=?", (1,)).fetchone()
assert row == ("Не печатает принтер", "Новая")
print(*row, sep=": ")
db.execute("UPDATE Tickets SET Status=? WHERE Id=1", ("В работе",))
status = db.execute("SELECT Status FROM Tickets WHERE Id=1").fetchone()[0]
assert status == "В работе"
print(status)
db.execute("DELETE FROM Tickets WHERE Id=1")
assert not db.execute("SELECT * FROM Tickets").fetchall()
assert db.execute("SELECT COUNT(*) FROM Employees").fetchone()[0] == 1
print("Заявок: 0. Сотрудников: 1.")
