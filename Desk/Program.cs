using Microsoft.EntityFrameworkCore;

await using var db = new DeskDb();
await db.Database.OpenConnectionAsync();
await db.Database.EnsureCreatedAsync();
var u = new UnitOfWork(db);
var employee = new Employee { Name = "Иван Петров" };
int id = await new TicketService(u).Register(employee, "Не печатает принтер");
db.ChangeTracker.Clear();
var ticket = (await u.Tickets.ByEmployee(employee.Id)).Single();
if (ticket.Id != id || ticket.Status != "Новая") throw new Exception("Create");
Console.WriteLine($"{ticket.Title}: {ticket.Status}");
ticket.Status = "В работе";
await u.Tickets.UpdateAsync(ticket);
await u.CommitAsync();
db.ChangeTracker.Clear();
var saved = await u.Tickets.GetByIdAsync(id);
if (saved?.Status != "В работе") throw new Exception("Update");
Console.WriteLine(saved.Status);
await u.Tickets.DeleteAsync(id);
await u.CommitAsync();
db.ChangeTracker.Clear();
if (u.Tickets.GetAll().Any() || u.Employees.GetAll().Count() != 1)
    throw new Exception("Delete");
Console.WriteLine("Заявок: 0. Сотрудников: 1.");
