from customtkinter import*
from PIL import Image          # ВИПРАВЛЕНО: Image з великої літери
import socket                 # ДОДАНО: для підключення до сервера
import threading              # ДОДАНО: щоб слухати сервер у фоні

BLUE = "#9096f0"
CHAT_BG = "#7276ab"
FONT = ("Arial", 14)


SERVER_HOST="6.tcp.eu.ngrok.io"   # ВИПРАВЛЕНО: було nhrok
SERVER_PORT=17522
sock=socket.socket()
def show_text(text):
    my_nick=nick_entry.get().strip() or "Гість"
    for line in text.split("\n"):                       # ВИПРАВЛЕНО: додано двокрапку
        if line.startswith(my_nick + ": "):             # ВИПРАВЛЕНО: було =, треба +
            nick_entry.after(0, show_message, line[len(my_nick)+2:],True)   # ВИПРАВЛЕНО: було ; замість :
        else:
            nick_entry.after(0, show_message, line, False)                  # ВИПРАВЛЕНО: було Line з великої
def listen_server():
    while True:
        data=sock.recv(1024)
        if not data:
            show_text("З'єднання закрито")              # ВИПРАВЛЕНО: було порожньо ""
            break
        show_text(data.decode().strip())
def connect():
    try:
        sock.connect((SERVER_HOST, SERVER_PORT))        # ВИПРАВЛЕНО: було SEVERAL_HOST
    except:
        show_text("Не вдалося підключитись. Перевір адресу і порт!")   # ДОДАНО: щоб було видно, що не вийшло
        return
    nick=nick_entry.get().strip() or "Гість"
    sock.send((nick + "\n").encode())
    nick_entry.configure(state="disabled")
    connect_button.configure(state="disabled")
    threading.Thread(target=listen_server, daemon=True).start()
def send_message(event=None):
    text=message_entry.get().strip()
    if text:
        sock.send((text + "\n").encode())
        message_entry.delete(0,"end")
# ДОДАНО: функція, яка показує повідомлення в chat_box (мої — справа)
def show_message(text, mine):
    chat_box.tag_config("mine", justify="right")
    if mine:
        chat_box.insert("end", text + "\n", "mine")
    else:
        chat_box.insert("end", text + "\n")
    chat_box.see("end")
# ДОДАНО: кнопка 😀 вставляє смайлик у поле повідомлення
def add_smile():
    message_entry.insert("end", "😀")


app=CTk()
app.geometry("480x560")
app.title("Logitalk")
app.configure(fg_color="green")

top_frame=CTkFrame(app, fg_color="transparent")   # ВИПРАВЛЕНО: було transportent
top_frame.pack(fill="x", padx=5, pady=(10, 5))

nick_entry=CTkEntry(top_frame,placeholder_text="Введіть ваше ім'я")
nick_entry.pack(side="left", fill="x", expand=True, padx=5, pady=5)

btn=CTkButton(top_frame, text="Увійти",fg_color="#B6C210", text_color="black" ,width=100, command=connect)   # ДОДАНО: command=connect
btn.pack(side="right", padx=10, pady=(5,10))

chat_box=CTkTextbox(app, wrap="word",fg_color="#16DE27")
chat_box.pack(fill="both", expand=True,padx=10, pady=5)

bottom = CTkFrame(app, corner_radius=0, fg_color="yellow")
bottom.pack(fill="x")

message_entry=CTkEntry(bottom, font=("Arial", 14), height=40, border_width=0, fg_color="yellow",   # ВИПРАВЛЕНО: шрифт у дужках з розміром
                       text_color="black", placeholder_text="Повідомлення")
message_entry.pack(side="left", fill="x", expand=True, padx=8, pady=6)
message_entry.bind("", send_message)      # ДОДАНО: Enter надсилає повідомлення

# ДОДАНО: кнопки «надіслати» не було
send_button=CTkButton(bottom, text="➤", width=40, height=40, fg_color="green", command=send_message)
send_button.pack(side="right", padx=8, pady=6)

# ДОДАНО: кнопка зі смайликом (стоїть зліва від ➤)
smile_button=CTkButton(bottom, text="😀", width=40, height=40, fg_color="green", command=add_smile)
smile_button.pack(side="right", pady=6)

img=CTkImage(light_image=Image.open("illyatalk.png"), size=(100,100))   # ВИПРАВЛЕНО: Image з великої
img_label = CTkLabel(app, image=img, text="")
img_label.pack(pady=10)

connect_button = btn   # ДОДАНО: «місток» — кнопка називається btn, а код уроку шукає connect_button

app.mainloop()   # ВИПРАВЛЕНО: було mainLoop
