import mysql.connector
import numpy as np
import matplotlib.pyplot as plt
import sys
from typing import List, Tuple
import os

class SinusoidalApp:
    def __init__(self):
        self.connection = None
        self.cursor = None
        # Коэффициенты функции
        self.a = 2.0  # Амплитуда
        self.b = 1.0  # Частота
        self.x_min = -10
        self.x_max = 10
        self.num_points = 1000
        
    def connect_to_database(self):
        """Подключение к базе данных MySQL"""
        try:
            # Конфигурация базы данных
            config = {
                'host': 'localhost',
                'user': 'root',
                'password': '',  # Измените при необходимости
                'database': 'sinusoidal_db',
                'port': 3306
            }
            
            self.connection = mysql.connector.connect(**config)
            self.cursor = self.connection.cursor()
            print("✅ Успешно подключились к базе данных MySQL")
            return True
        except mysql.connector.Error as err:
            print(f"❌ Ошибка подключения к базе данных: {err}")
            return False
    
    def create_table(self):
        """Создание таблицы для данных синусоидальной функции"""
        try:
            create_table_query = """
            CREATE TABLE IF NOT EXISTS sinusoidal_data (
                id INT AUTO_INCREMENT PRIMARY KEY,
                x FLOAT NOT NULL COMMENT 'Координата X',
                y FLOAT NOT NULL COMMENT 'Координата Y'
            )
            """
            self.cursor.execute(create_table_query)
            self.connection.commit()
            print("✅ Таблица 'sinusoidal_data' успешно создана")
        except mysql.connector.Error as err:
            print(f"❌ Ошибка создания таблицы: {err}")
    
    def generate_data(self) -> List[Tuple[float, float]]:
        """Генерация данных синусоидальной функции"""
        print(f"🔄 Генерируем {self.num_points} точек данных...")
        print(f"Функция: y = {self.a} * sin({self.b} * x)")
        print(f"Диапазон X: [{self.x_min}, {self.x_max}]")
        
        # Генерируем значения x
        x_values = np.linspace(self.x_min, self.x_max, self.num_points)
        
        # Вычисляем значения y: y = a * sin(b * x)
        y_values = self.a * np.sin(self.b * x_values)
        
        # Объединяем в список кортежей
        data = list(zip(x_values, y_values))
        
        print(f"✅ Сгенерировано {len(data)} точек данных")
        return data
    
    def store_data(self, data: List[Tuple[float, float]]):
        """Сохранение сгенерированных данных в базе данных"""
        try:
            # Очищаем существующие данные
            self.cursor.execute("DELETE FROM sinusoidal_data")
            
            # Вставляем новые данные
            insert_query = "INSERT INTO sinusoidal_data (x, y) VALUES (%s, %s)"
            self.cursor.executemany(insert_query, data)
            self.connection.commit()
            
            print(f"✅ Сохранено {len(data)} точек данных в базе данных")
        except mysql.connector.Error as err:
            print(f"❌ Ошибка сохранения данных: {err}")
    
    def read_data(self) -> List[Tuple[float, float]]:
        """Чтение данных из базы данных"""
        try:
            self.cursor.execute("SELECT x, y FROM sinusoidal_data ORDER BY x")
            data = self.cursor.fetchall()
            print(f"✅ Получено {len(data)} точек данных из базы данных")
            return data
        except mysql.connector.Error as err:
            print(f"❌ Ошибка чтения данных: {err}")
            return []
    
    def visualize_data(self, data: List[Tuple[float, float]]):
        """Визуализация данных с помощью matplotlib"""
        if not data:
            print("❌ Нет данных для визуализации")
            return
        
        try:
            x_values, y_values = zip(*data)
            
            plt.figure(figsize=(12, 8))
            plt.plot(x_values, y_values, 'b-', linewidth=2, label=f'y = {self.a} * sin({self.b} * x)')
            plt.xlabel('X')
            plt.ylabel('Y')
            plt.title(f'Синусоидальная функция: y = {self.a} * sin({self.b} * x)')
            plt.grid(True, alpha=0.3)
            plt.legend()
            plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
            plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)
            
            # Сохраняем график
            plt.savefig('sinusoidal_plot.png', dpi=300, bbox_inches='tight')
            print("✅ График сохранен как 'sinusoidal_plot.png'")
            
            # Показываем график
            plt.show()
            
        except Exception as err:
            print(f"❌ Ошибка визуализации данных: {err}")
    
    def show_menu(self):
        """Отображение главного меню"""
        print("\n" + "="*50)
        print("📊 МЕНЕДЖЕР ДАННЫХ СИНУСОИДАЛЬНОЙ ФУНКЦИИ")
        print("="*50)
        print("1. Сгенерировать и сохранить данные")
        print("2. Прочитать данные из базы данных")
        print("3. Визуализировать данные")
        print("4. Сгенерировать, сохранить и визуализировать (всё сразу)")
        print("5. Показать параметры функции")
        print("6. Выход")
        print("="*50)
    
    def show_parameters(self):
        """Отображение текущих параметров функции"""
        print(f"\n📋 Текущие параметры:")
        print(f"   Функция: y = {self.a} * sin({self.b} * x)")
        print(f"   Диапазон X: [{self.x_min}, {self.x_max}]")
        print(f"   Количество точек: {self.num_points}")
    
    def run(self):
        """Основной цикл приложения"""
        print("🚀 Запуск приложения синусоидальной функции...")
        
        # Подключаемся к базе данных
        if not self.connect_to_database():
            print("❌ Не удается подключиться к базе данных. Проверьте настройки MySQL.")
            return
        
        # Создаем таблицу
        self.create_table()
        
        while True:
            self.show_menu()
            
            try:
                choice = input("\nВведите ваш выбор (1-6): ").strip()
                
                if choice == '1':
                    data = self.generate_data()
                    self.store_data(data)
                    
                elif choice == '2':
                    data = self.read_data()
                    if data:
                        print(f"\n📊 Первые 10 точек данных:")
                        for i, (x, y) in enumerate(data[:10]):
                            print(f"   Точка {i+1}: x={x:.4f}, y={y:.4f}")
                        if len(data) > 10:
                            print(f"   ... и еще {len(data)-10} точек")
                    
                elif choice == '3':
                    data = self.read_data()
                    self.visualize_data(data)
                    
                elif choice == '4':
                    print("🔄 Генерируем, сохраняем и визуализируем данные...")
                    data = self.generate_data()
                    self.store_data(data)
                    self.visualize_data(data)
                    
                elif choice == '5':
                    self.show_parameters()
                    
                elif choice == '6':
                    print("👋 До свидания!")
                    break
                    
                else:
                    print("❌ Неверный выбор. Введите 1-6.")
                    
            except KeyboardInterrupt:
                print("\n👋 До свидания!")
                break
            except Exception as e:
                print(f"❌ Ошибка: {e}")
        
        # Закрываем соединение с базой данных
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
        print("🔌 Соединение с базой данных закрыто")

def main():
    """Главная точка входа"""
    app = SinusoidalApp()
    app.run()

if __name__ == "__main__":
    main()
