import tkinter as tk
from tkinter import scrolledtext
from openai import OpenAI
from kontrol import news

# OpenAI istemcisi
client = OpenAI(api_key="")

def ozetle():
    haber = text_input.get("1.0", tk.END).strip()
    if not haber:
        result_output.config(state=tk.NORMAL)
        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, "Lütfen metin giriniz!")
        result_output.config(state=tk.DISABLED)
        return

    prompt = """
Aşağıdaki uzun metinde sırasıyla içerik ve özeti olma koşuluyla 5 farklı haber var.
Buradaki yapıyı algıla senin görevin bu dilde çok kısa bir haber özeti çıkarmak:
"""
    try:
        response = client.chat.completions.create(
            model="gpt-4.1",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": f"""'''{haber}'''"""}
            ]
        )
        output = response.choices[0].message.content
        result_output.config(state=tk.NORMAL)
        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, output)
        result_output.config(state=tk.DISABLED)
    except Exception as e:
        result_output.config(state=tk.NORMAL)
        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, f"Hata oluştu: {e}")
        result_output.config(state=tk.DISABLED)

# Tkinter penceresi
root = tk.Tk()
root.title("Haber Özeti Oluşturucu")

# Pencereyi tam ekran yap
root.state('zoomed')  # Windows için tam ekran boyutu
# MacOS veya Linux için aşağıdakini de kullanabilirsin:
# root.attributes('-fullscreen', True)

# Metin giriş alanı
tk.Label(root, text="Haber Metni:").pack(padx=10, pady=5)
text_input = scrolledtext.ScrolledText(root, width=200, height=20, wrap=tk.WORD)  # wrap ile kelime kaydır
text_input.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)  # fill ve expand ile tam ekran alanı kapla

# Varsayılan olarak news[0]['content'] ekle
if news and len(news) > 0 and news[0]['content']:
    text_input.insert(tk.END, news[0]['content'])

# Özetle butonu
tk.Button(root, text="Özetle", command=ozetle).pack(pady=10)

# Sonuç alanı
tk.Label(root, text="Özet:").pack(padx=10, pady=5)
result_output = scrolledtext.ScrolledText(root, width=200, height=15, wrap=tk.WORD, state=tk.DISABLED)
result_output.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

root.mainloop()
