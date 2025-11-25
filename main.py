import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

class CatCafeMenu:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Меню Котокафе")
        self.root.geometry("500x950")
        self.root.configure(bg='#f8f3e9')
        
        self.selected_items = {}
        self.setup_database()
        self.create_widgets()
        
    def setup_database(self):
        self.conn = sqlite3.connect('cat_cafe_orders.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item_name TEXT NOT NULL,
                price TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()
        
    def create_widgets(self):
        main_frame = tk.Frame(self.root, bg='#f8f3e9')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        title = tk.Label(main_frame, text="Меню Котокафе", bg='#f8f3e9', fg='#8b4513', font=('Arial', 18, 'bold'))
        title.pack(pady=(0, 20))
        
        self.create_category(main_frame, "НАПИТКИ", [
            ("Эспрессо", "180₽"),
            ("Капучино", "220₽"),
            ("Латте", "240₽"),
            ("Чай черный/зеленый", "150₽"),
            ("Матча латте", "280₽"),
            ("Какао", "200₽"),
            ("Лимонад ягодный", "250₽")
        ])
        
        self.create_category(main_frame, "ДЕСЕРТЫ", [
            ("Тирамису", "320₽"),
            ("Чизкейк Нью-Йорк", "280₽"),
            ("Макарон ассорти", "180₽"),
            ("Круассан шоколадный", "190₽"),
            ("Медовик", "250₽"),
            ("Панна котта", "220₽")
        ])
        
        self.create_category(main_frame, "ЗАКУСКИ", [
            ("Сэндвич с индейкой", "320₽"),
            ("Брускетта с авокадо", "280₽"),
            ("Сырная тарелка", "450₽"),
            ("Овощные палочки", "180₽"),
            ("Фруктовая тарелка", "350₽")
        ])
        
        button_frame = tk.Frame(main_frame, bg='#f8f3e9')
        button_frame.pack(pady=20)
        
        cart_button = tk.Button(button_frame, text="КОРЗИНА", 
                              bg='#d2691e', fg='white', font=('Arial', 12, 'bold'),
                              width=12, command=self.show_cart)
        cart_button.pack(side='left', padx=10)
        
        order_button = tk.Button(button_frame, text="СДЕЛАТЬ ЗАКАЗ", 
                               bg='#8b4513', fg='white', font=('Arial', 12, 'bold'),
                               width=12, command=self.make_order)
        order_button.pack(side='left', padx=10)
        
    def create_category(self, parent, category_name, items):
        category_frame = tk.Frame(parent, bg='#f8f3e9')
        category_frame.pack(fill='x', pady=10)
        
        category_label = tk.Label(category_frame, text=category_name, bg='#f8f3e9', fg='#d2691e', font=('Arial', 14, 'bold'))
        category_label.pack(anchor='w')
        
        separator = ttk.Separator(category_frame, orient='horizontal')
        separator.pack(fill='x', pady=5)
        
        for item_name, price in items:
            item_frame = tk.Frame(category_frame, bg='#f8f3e9')
            item_frame.pack(fill='x', pady=3)
            
            item_label = tk.Label(item_frame, text=item_name, bg='#f8f3e9', fg='#654321', font=('Arial', 11))
            item_label.pack(side='left')
            
            price_label = tk.Label(item_frame, text=price, bg='#f8f3e9', fg='#8b4513', font=('Arial', 11, 'bold'))
            price_label.pack(side='left', padx=(10, 20))
            
            add_button = tk.Button(item_frame, text="+", 
                                 bg='#d2691e', fg='white', font=('Arial', 9, 'bold'),
                                 width=3, command=lambda n=item_name, p=price: self.add_item(n, p))
            add_button.pack(side='right')
            
            quantity_label = tk.Label(item_frame, text="0", bg='#f8f3e9', fg='#654321', font=('Arial', 10))
            quantity_label.pack(side='right', padx=5)
            
            self.selected_items[item_name] = {'price': price, 'quantity': 0, 'label': quantity_label}
    
    def add_item(self, item_name, price):
        self.selected_items[item_name]['quantity'] += 1
        self.selected_items[item_name]['label'].config(text=str(self.selected_items[item_name]['quantity']))
    
    def show_cart(self):
        cart_window = tk.Toplevel(self.root)
        cart_window.title("Корзина")
        cart_window.geometry("400x500")
        cart_window.configure(bg='#f8f3e9')
        cart_window.resizable(False, False)
        
        title_label = tk.Label(cart_window, text="Ваша корзина", 
                              bg='#f8f3e9', fg='#8b4513', font=('Arial', 16, 'bold'))
        title_label.pack(pady=20)
        
        cart_frame = tk.Frame(cart_window, bg='#f8f3e9')
        cart_frame.pack(fill='both', expand=True, padx=20)
        
        canvas = tk.Canvas(cart_frame, bg='#f8f3e9', highlightthickness=0)
        scrollbar = ttk.Scrollbar(cart_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#f8f3e9')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        total = 0
        has_items = False
        
        for item_name, data in self.selected_items.items():
            if data['quantity'] > 0:
                has_items = True
                item_frame = tk.Frame(scrollable_frame, bg='#f8f3e9')
                item_frame.pack(fill='x', pady=5)
                
                name_label = tk.Label(item_frame, text=item_name, 
                                     bg='#f8f3e9', fg='#654321', font=('Arial', 11))
                name_label.pack(side='left')
                
                quantity_label = tk.Label(item_frame, text=f"x{data['quantity']}", 
                                        bg='#f8f3e9', fg='#8b4513', font=('Arial', 11, 'bold'))
                quantity_label.pack(side='left', padx=10)
                
                price_num = int(data['price'].replace('₽', ''))
                item_total = price_num * data['quantity']
                total += item_total
                
                price_label = tk.Label(item_frame, text=f"{item_total}₽", 
                                      bg='#f8f3e9', fg='#8b4513', font=('Arial', 11, 'bold'))
                price_label.pack(side='right')
        
        if not has_items:
            empty_label = tk.Label(scrollable_frame, text="Корзина пуста", 
                                  bg='#f8f3e9', fg='#654321', font=('Arial', 14))
            empty_label.pack(pady=50)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        total_frame = tk.Frame(cart_window, bg='#f8f3e9')
        total_frame.pack(fill='x', pady=20, padx=20)
        
        total_label = tk.Label(total_frame, text=f"Итого: {total}₽", 
                              bg='#f8f3e9', fg='#8b4513', font=('Arial', 14, 'bold'))
        total_label.pack()
        
        close_button = tk.Button(cart_window, text="Закрыть", 
                               bg='#d2691e', fg='white', font=('Arial', 12),
                               command=cart_window.destroy)
        close_button.pack(pady=10)
    
    def make_order(self):
        ordered_items = []
        total = 0
        
        for item_name, data in self.selected_items.items():
            if data['quantity'] > 0:
                ordered_items.append((item_name, data['price'], data['quantity']))
                price_num = int(data['price'].replace('₽', ''))
                total += price_num * data['quantity']
        
        if not ordered_items:
            messagebox.showwarning("Пустой заказ", "Выберите хотя бы один товар!")
            return
        
        try:
            for item_name, price, quantity in ordered_items:
                self.cursor.execute(
                    "INSERT INTO orders (item_name, price, quantity) VALUES (?, ?, ?)",
                    (item_name, price, quantity)
                )
            self.conn.commit()
            
            order_summary = "\n".join([f"{item[0]} x{item[2]} - {item[1]}" for item in ordered_items])
            messagebox.showinfo("Заказ принят!", 
                              f"Ваш заказ:\n{order_summary}\n\nИтого: {total}₽\n\nЗаказ записан в базу данных!")
            
            self.clear_selection()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка при сохранении заказа: {str(e)}")
    
    def clear_selection(self):
        for item_data in self.selected_items.values():
            item_data['quantity'] = 0
            item_data['label'].config(text="0")
    
    def run(self):
        self.root.mainloop()
    
    def __del__(self):
        if hasattr(self, 'conn'):
            self.conn.close()

if __name__ == "__main__":
    app = CatCafeMenu()
    app.run()