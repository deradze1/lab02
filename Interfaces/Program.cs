using System;
using System.IO;
using System.Collections.Generic;

public interface IMovable { void Move(int x, int y); }
public class Point : IMovable {
    public int X { get; private set; }
    public int Y { get; private set; }
    public void Move(int x, int y) { X += x; Y += y; }
}
public interface IDrawable { void Draw(); }
public interface IShape {
    double GetArea();
    double GetPerimeter();
}
public interface I3DShape : IShape { double GetVolume(); }
public class Circle : IDrawable, IShape {
    readonly double r;
    public Circle(double radius) { r = radius; }
    public void Draw() => Console.WriteLine($"Круг r={r}");
    public double GetArea() => Math.PI*r*r;
    public double GetPerimeter() => 2*Math.PI*r;
}
public class Rectangle : IDrawable, IShape {
    readonly double a, b;
    public Rectangle(double x, double y) { a=x; b=y; }
    public void Draw() => Console.WriteLine($"Прямоугольник {a}x{b}");
    public double GetArea() => a*b;
    public double GetPerimeter() => 2*(a+b);
}
public class Cube : I3DShape {
    readonly double a;
    public Cube(double side) { a=side; }
    public double GetArea() => 6*a*a;
    public double GetPerimeter() => 12*a;
    public double GetVolume() => a*a*a;
}

namespace Before {
    public interface IDevice {
        void Print();
        void Scan();
        void Fax();
    }
    public class Printer : IDevice {
        public void Print() => Console.WriteLine("Печать");
        public void Scan() {}
        public void Fax() {}
    }
    public class Scanner : IDevice {
        public void Scan() => Console.WriteLine("Сканирование");
        public void Print() {}
        public void Fax() {}
    }
}
public interface IPrinter { void Print(); }
public interface IScanner { void Scan(); }
public interface IFax { void Fax(); }
public class Printer : IPrinter {
    public void Print() => Console.WriteLine("Печать");
}
public class Scanner : IScanner {
    public void Scan() => Console.WriteLine("Сканирование");
}
public class MultifunctionDevice : IPrinter, IScanner, IFax {
    public void Print() => new Printer().Print();
    public void Scan() => new Scanner().Scan();
    public void Fax() => Console.WriteLine("Факс отправлен");
}

public interface IPayable { void Pay(decimal amount); }
public class CreditCard : IPayable {
    public void Pay(decimal amount) => Console.WriteLine($"Карта: {amount}");
}
public class Cash : IPayable {
    public void Pay(decimal amount) => Console.WriteLine($"Наличные: {amount}");
}
public interface ILogger { void Log(string message); }
public class ConsoleLogger : ILogger {
    public void Log(string message) => Console.WriteLine(message);
}
public class FileLogger : ILogger {
    public void Log(string message) =>
        File.AppendAllText("work.log", message + Environment.NewLine);
}
public class Demo {
    public static void DrawAll(List<IDrawable> shapes) {
        foreach (var shape in shapes) shape.Draw();
    }
    public static void PrintShapeInfo(IShape shape) =>
        Console.WriteLine(FormattableString.Invariant(
            $"S={shape.GetArea():F2} P={shape.GetPerimeter():F2}"));
    public static void ProcessPayment(IPayable method, decimal amount) =>
        method.Pay(amount);
    public static void DoWork(ILogger logger) {
        logger.Log("Начало работы");
        logger.Log("Работа завершена");
    }
    public static void Main() {
        var p = new Point();
        p.Move(3, 5);
        p.Move(-1, 2);
        Console.WriteLine($"Точка ({p.X}, {p.Y})");
        var c = new Circle(3);
        var r = new Rectangle(4, 5);
        DrawAll(new List<IDrawable>{c, r});
        PrintShapeInfo(c);
        PrintShapeInfo(r);
        I3DShape cube = new Cube(2);
        PrintShapeInfo(cube);
        Console.WriteLine($"V={cube.GetVolume()}");
        new Printer().Print();
        new Scanner().Scan();
        var m = new MultifunctionDevice();
        m.Print(); m.Scan(); m.Fax();
        ProcessPayment(new CreditCard(), 250m);
        ProcessPayment(new Cash(), 100m);
        DoWork(new ConsoleLogger());
        DoWork(new FileLogger());
    }
}
