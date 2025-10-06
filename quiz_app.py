import tkinter as tk
from tkinter import messagebox
questions=[
    'What is 5+5?',
    'What is 6+6?',
    'What color is the sky?',
    'What color is the sun?',
    'What color is grass?'
]
options=[
    ['10','11','12','13'],
    ['10','15','12','16'],
    ['Purple','Blue','Green','Pink'],
    ['Orange','Brown','Blue','Yellow'],
    ['Green','Pink','Black','White']
]
answers=[0,2,1,3,0]
question_index=0
score=0
def load_question():
    option_var.set(-1)
    label.config(text=questions[question_index])
    for i in range(4):
        option_buttons[i].config(text=options[question_index][i])

def next_question():
    global question_index,score
    selected=option_var.get()
    if selected==-1:
        messagebox.showwarning('warning','Please select an option')
        return 
    if selected==answers[question_index]:
        score+=1
    question_index+=1
    if question_index<len(questions):
        load_question()
    else:
        messagebox.showinfo('Quiz completed',f'Your score:{score}/{len(questions)}')
        root.destroy()
root=tk.Tk()
root.title('Quiz App')
root.geometry('500x500')

label=tk.Label(root,text='',font=('arial',14),wraplength=450,justify='left')
label.pack(pady=20)
option_var=tk.IntVar()
option_var.set(-1)

option_buttons=[]
for i in range(4):
    btn=tk.Radiobutton(root,text='',variable=option_var, value=i, font=('arial',12))
    btn.pack(anchor='w', padx=50)
    option_buttons.append(btn)
next_button=tk.Button(root,text='Next',bg='light blue',command=next_question)
next_button.pack(pady=20)
load_question()
root.mainloop()