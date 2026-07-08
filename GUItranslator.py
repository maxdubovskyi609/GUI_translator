from customtkinter import *
from deep_translator import GoogleTranslator
from languages import LANGUAGES

class App(CTk):
    def __init__(self):
        super().__init__()
        self.title('Перекладач')
        self.geometry('600x620')
        self.resizable(False, False)
        self.iconbitmap('images/image.ico')
        set_appearance_mode("light")
        
        self.language = LANGUAGES
        self.create_title_label()
        self.create_language_selector()
        self.create_input_section()
        self.create_translate_button()
        self.create_output_section()
        
    def create_title_label(self):
        title_label = CTkLabel(self, text='Перекласти на: ', font=("Segoe UI", 15, "bold"))
        title_label.grid(row=0, column=0, padx=10, pady=5, sticky='w')
        
    def create_language_selector(self):
        language_list = list(self.language.values())
        self.language_dropdown = CTkOptionMenu(master=self, values=language_list, width=150)
        self.language_dropdown.grid(row=1, column=0, padx=10, sticky='w')
        
    def create_input_section(self):
        input_label = CTkLabel(self, text='Введіть текст:', font=('Arial', 13, 'bold')) 
        input_label.grid(row=2, column=0, sticky='w', padx=15, pady=5)
        self.input_textbox = CTkTextbox(self, width=580, height=200)
        self.input_textbox.grid(row=3, column=0, padx=10)
        
    def create_translate_button(self):
        translate_btn = CTkButton(self, text='Перекласти', width=350, height=40, command=self.perform_translation)
        translate_btn.grid(row=4, column=0, pady=15)
        
    def create_output_section(self):
        output_label = CTkLabel(self, text=f'Переклад:', font=('Arial', 13, 'bold'))
        output_label.grid(row=5, column=0, sticky='w', padx=15)
        self.copy_output_btn = CTkButton(self, text='Копіювати переклад', width=100, height=20, state='disabled', command=self.copy_translation)
        self.copy_output_btn.grid(row=5, column=0, sticky='e', padx=15)
        self.output_textbox = CTkTextbox(self, width=580, height=200, state=DISABLED)
        self.output_textbox.grid(row=6, column=0, padx=10, pady=5)
        
    def get_language_code(self):
        selected_language = self.language_dropdown.get()
        for code, name in self.language.items():
            if name == selected_language:
                return code
        
    def perform_translation(self):
        source_text = self.input_textbox.get('1.0', 'end-1c')
        self.translated_result = GoogleTranslator(source='auto', target=self.get_language_code()).translate(source_text)
        self.output_textbox.configure(state='normal')
        self.output_textbox.delete('1.0', 'end')
        self.output_textbox.insert('1.0', self.translated_result)
        self.output_textbox.configure(state='disabled')
        self.copy_output_btn.configure(state='normal')
    
    def copy_translation(self):
        self.clipboard_clear()
        self.clipboard_append(self.translated_result)
        self.update()
        
        
           
if __name__ == '__main__':
    app = App()
    app.mainloop()