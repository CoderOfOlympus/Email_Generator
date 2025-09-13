import tkinter as tk
from tkinter import ttk,messagebox
import random 
def generate_email(name,recipient,purpose,tone,details):
    greetings = {
        "Formal":[f"Dear {recipient},",f"Respected {recipient},"],
        "Casual":[f"Hi {recipient},",f"Hello {recipient},"],
        "Friendly":[f"Hey {recipient},",f"Hi {recipient},"]

    }

    closings = {
        "Formal":["Sincerely,","Best Regards,","Respectfully,"],
        "Casual":["Thanks","Best Wishes,"],
        "Friendly":["See you soon,","Take care"]
    }

    body_templates = {
        "meeting":[
            f"I hope this message finds you well. I am writing to request a meeting regarding {details}. Please let me know your availibility.",
            f"I would like to schedule a discussion about {details}. Kindly share a suitable time for you."
        ],
        "job":[
            f"I am reaching out to express my interests in {details}. I believe my skills and background make me a strong fit.",
            f"I am writing to apply for {details}. Please find my resume attached for your review. "
        ],
        "info":[
            f"I would like to get more information about {details}. Please share the neccessary details at your convinience.",
            f"I am reaching out to inquire regarding {details}. Any help will be greatly appreciated."
        ],
        "thanks":[
            f"Thank you very much for your support with {details}. It means a lot to me.",
            f"I really appreciate your assistance regarding {details}. Your help is invaluable."
        ]
    }

    greeting = random.choice(greetings.get(tone,greetings["Formal"]))
    body = random.choice(body_templates.get(purpose,["I am writing regarding "+ details]))
    closing = random.choice(closings.get(tone,closings["Formal"]))

    email = f"""{greeting}

{body}

{closing}
{name}"""
    
    return email
def generate_button_clicked():
    name = entry_name.get()
    recipient = entry_recipient.get()
    purpose = combo_purpose.get().lower()
    tone = combo_tone.get().capitalize()
    details = entry_details.get("1.0",tk.END).strip()
    if not name or not recipient or not purpose or not tone or not details:
        messagebox.showwarning("Input error","Please fill all fields.")
        return 
    email_text = generate_email(name,recipient,purpose,tone,details)
    text_output.delete("1.0",tk.END)
    text_output.insert(tk.END, email_text)

root = tk.Tk()
root.title("Email Writer Project")
root.geometry("600x600")
root.resizable(False,False)

tk.Label(root,text="Your name: ").pack(anchor = "w",padx = 10, pady=5)
entry_name = tk.Entry(root,width = 50)
entry_name.pack(padx = 10)

tk.Label(root,text = "Recipient's Name: ").pack(anchor = "w",padx = 10,pady = 5)
entry_recipient = tk.Entry(root,width = 50)
entry_recipient.pack(padx = 10)

tk.Label(root,text = "Enter your purpose: ").pack(anchor = "w",padx = 10,pady = 5)
combo_purpose = ttk.Combobox(root,values = ["meeting","job","info","thanks"],state = "readonly",width = 47)
combo_purpose.pack(padx = 10)

tk.Label(root,text = "Enter the tone of the email: ").pack(anchor = "w",padx = 10,pady = 5)
combo_tone = ttk.Combobox(root,values = ["Formal","Casual","Friendly"],state = "readonly",width = 47)
combo_tone.pack(padx = 10)

tk.Label(root,text = "Enter the details: ").pack(anchor = "w",padx = 10,pady = 5)
entry_details = tk.Text(root,height = 4,width = 50)
entry_details.pack(padx = 10)

btn_generate = tk.Button(root,text = "Generate Email",command = generate_button_clicked,bg = "white")
btn_generate.pack(padx = 10)

tk.Label(root,text = "Generated email").pack(anchor="w",padx =10,pady = 5)
text_output = tk.Text(root,height = 12, width = 70,wrap ="word")
text_output.pack(padx = 10,pady = 5)
root.mainloop()
